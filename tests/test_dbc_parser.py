"""Tests for DBC file parser and auto-mapping."""

import json
import os
from pathlib import Path

import pytest

from vss_translate.dbc_parser import DBCParser, DBCSignal, MappingSuggestion


SAMPLE_DBC = Path(__file__).parent / "sample.dbc"


@pytest.fixture
def parser():
    return DBCParser()


@pytest.fixture
def signals(parser):
    return parser.parse(SAMPLE_DBC)


# ── Parsing ──

class TestParsing:
    def test_parse_returns_signals(self, signals):
        assert len(signals) > 0

    def test_parse_signal_count(self, signals):
        # sample.dbc has 41 signals across 9 messages
        assert len(signals) == 41

    def test_signal_names(self, signals):
        names = {s.name for s in signals}
        assert "ESP_VehicleSpeed" in names
        assert "ECM_EngineSpeed" in names
        assert "IC_FuelLevel" in names
        assert "HV_BatterySOC" in names
        assert "TPM_TirePressFL" in names

    def test_signal_can_ids(self, signals):
        speed_sig = next(s for s in signals if s.name == "ESP_VehicleSpeed")
        assert speed_sig.can_id == 512  # 0x200
        assert speed_sig.message_name == "ESP_Status"

    def test_signal_bit_info(self, signals):
        speed_sig = next(s for s in signals if s.name == "ESP_VehicleSpeed")
        assert speed_sig.start_bit == 0
        assert speed_sig.bit_length == 16
        assert speed_sig.byte_order == "little_endian"
        assert speed_sig.is_signed is False

    def test_signal_scaling(self, signals):
        speed_sig = next(s for s in signals if s.name == "ESP_VehicleSpeed")
        assert speed_sig.factor == 0.01
        assert speed_sig.offset == 0

    def test_signal_unit(self, signals):
        speed_sig = next(s for s in signals if s.name == "ESP_VehicleSpeed")
        assert speed_sig.unit == "km/h"

    def test_signal_range(self, signals):
        speed_sig = next(s for s in signals if s.name == "ESP_VehicleSpeed")
        assert speed_sig.min_value == 0
        assert speed_sig.max_value == 655.35

    def test_signed_signal(self, signals):
        steer = next(s for s in signals if s.name == "EPS_SteeringAngle")
        assert steer.is_signed is True

    def test_comments_parsed(self, signals):
        speed_sig = next(s for s in signals if s.name == "ESP_VehicleSpeed")
        assert "Vehicle speed" in speed_sig.comment

    def test_file_not_found(self, parser):
        from vss_translate.exceptions import DBCParseError
        with pytest.raises(DBCParseError):
            parser.parse("nonexistent.dbc")


# ── Auto-mapping suggestions ──

class TestSuggestMappings:
    def test_returns_suggestions(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        assert len(suggestions) > 0

    def test_vehicle_speed_mapped(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        speed_mappings = [s for s in suggestions if s.dbc_signal == "ESP_VehicleSpeed"]
        assert len(speed_mappings) == 1
        assert speed_mappings[0].vss_path == "Vehicle.Speed"
        assert speed_mappings[0].confidence >= 0.85

    def test_engine_speed_mapped(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        rpm_mappings = [s for s in suggestions if s.dbc_signal == "ECM_EngineSpeed"]
        assert len(rpm_mappings) == 1
        assert rpm_mappings[0].vss_path == "Vehicle.Powertrain.CombustionEngine.Speed"

    def test_coolant_temp_mapped(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        ect = [s for s in suggestions if s.dbc_signal == "ECM_CoolantTemp"]
        assert len(ect) == 1
        assert ect[0].vss_path == "Vehicle.Powertrain.CombustionEngine.ECT"

    def test_tire_pressure_mapped(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        tire_fl = [s for s in suggestions if s.dbc_signal == "TPM_TirePressFL"]
        assert len(tire_fl) == 1
        assert "Axle.Row1.Wheel.Left.Tire.Pressure" in tire_fl[0].vss_path

    def test_battery_soc_mapped(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        soc = [s for s in suggestions if s.dbc_signal == "HV_BatterySOC"]
        assert len(soc) == 1
        assert "StateOfCharge" in soc[0].vss_path

    def test_door_mapped(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        door = [s for s in suggestions if s.dbc_signal == "BCM_DoorOpenFL"]
        assert len(door) == 1
        assert "Door.Row1.Left.IsOpen" in door[0].vss_path

    def test_tire_pressure_unit_conversion(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        tire = [s for s in suggestions if s.dbc_signal == "TPM_TirePressFL"][0]
        assert tire.dbc_unit == "bar"
        assert tire.vss_unit == "kPa"
        assert tire.conversion_factor == 100.0

    def test_min_confidence_filter(self, parser, signals):
        all_suggestions = parser.suggest_mappings(signals, min_confidence=0.0)
        high_confidence = parser.suggest_mappings(signals, min_confidence=0.8)
        assert len(high_confidence) <= len(all_suggestions)

    def test_sorted_by_confidence(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        for i in range(len(suggestions) - 1):
            assert suggestions[i].confidence >= suggestions[i + 1].confidence

    def test_steering_angle_mapped(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        steer = [s for s in suggestions if s.dbc_signal == "EPS_SteeringAngle"]
        assert len(steer) == 1
        assert steer[0].vss_path == "Vehicle.Chassis.SteeringWheel.Angle"

    def test_cruise_control_mapped(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        cruise = [s for s in suggestions if s.dbc_signal == "ACC_CruiseActive"]
        assert len(cruise) == 1
        assert "CruiseControl" in cruise[0].vss_path


# ── Register as brand ──

class TestRegisterBrand:
    def test_register(self, parser, signals):
        suggestions = parser.suggest_mappings(signals)
        count = parser.register_as_brand(suggestions, brand="test_car_dbc")
        assert count > 0

    def test_use_after_register(self, parser, signals):
        from vss_translate import SignalTranslator
        suggestions = parser.suggest_mappings(signals)
        parser.register_as_brand(suggestions, brand="test_dbc_vehicle")

        t = SignalTranslator()
        result = t.to_vss("ESP_VehicleSpeed", brand="test_dbc_vehicle")
        assert result.target_signal == "Vehicle.Speed"

    def test_min_confidence_filter(self, parser, signals):
        suggestions = parser.suggest_mappings(signals, min_confidence=0.0)
        high_count = parser.register_as_brand(suggestions, brand="test_high_conf", min_confidence=0.9)
        low_count = parser.register_as_brand(suggestions, brand="test_low_conf", min_confidence=0.3)
        assert high_count <= low_count


# ── Save/Load mapping ──

class TestSaveLoad:
    def test_save_mapping(self, parser, signals, tmp_path):
        suggestions = parser.suggest_mappings(signals)
        outfile = tmp_path / "test_mapping.json"
        parser.save_mapping(suggestions, outfile)

        assert outfile.exists()
        data = json.loads(outfile.read_text())
        assert data["version"] == "1.0"
        assert len(data["mappings"]) == len(suggestions)

    def test_load_mapping(self, parser, signals, tmp_path):
        suggestions = parser.suggest_mappings(signals)
        outfile = tmp_path / "test_mapping.json"
        parser.save_mapping(suggestions, outfile)

        loaded = parser.load_mapping(outfile)
        assert len(loaded) == len(suggestions)
        assert loaded[0].dbc_signal == suggestions[0].dbc_signal
        assert loaded[0].vss_path == suggestions[0].vss_path

    def test_load_and_register(self, parser, signals, tmp_path):
        suggestions = parser.suggest_mappings(signals)
        outfile = tmp_path / "test_mapping.json"
        parser.save_mapping(suggestions, outfile)

        count = parser.load_and_register(outfile, brand="test_loaded_car")
        assert count > 0

        from vss_translate import SignalTranslator
        t = SignalTranslator()
        result = t.to_vss("ESP_VehicleSpeed", brand="test_loaded_car")
        assert result.target_signal == "Vehicle.Speed"

    def test_load_file_not_found(self, parser):
        with pytest.raises(FileNotFoundError):
            parser.load_mapping("nonexistent_mapping.json")
