"""Tests for SignalTranslator — the main public API."""

import pytest
from vss_translate import SignalTranslator, SignalNotFoundError, UnknownBrandError


@pytest.fixture
def t():
    return SignalTranslator()


# ── to_vss ──

class TestToVSS:
    def test_mercedes_speed(self, t):
        result = t.to_vss("MB_ESP_VehicleSpeed", brand="mercedes")
        assert result.target_signal == "Vehicle.Speed"
        assert result.confidence == 1.0

    def test_bmw_rpm(self, t):
        result = t.to_vss("BMW_DME_EngineSpeed", brand="bmw")
        assert result.target_signal == "Vehicle.Powertrain.CombustionEngine.Speed"

    def test_tesla_speed_with_conversion(self, t):
        result = t.to_vss("TESLA_DI_vehicleSpeed", brand="tesla", value=60)
        assert result.target_signal == "Vehicle.Speed"
        assert result.target_value == pytest.approx(96.56, abs=0.1)
        assert result.target_unit == "km/h"
        assert result.source_unit == "mph"

    def test_vw_alias(self, t):
        result = t.to_vss("VW_ESP_VehicleSpeed", brand="vw")
        assert result.target_signal == "Vehicle.Speed"

    def test_mercedes_alias_mb(self, t):
        result = t.to_vss("MB_ESP_VehicleSpeed", brand="mb")
        assert result.target_signal == "Vehicle.Speed"

    def test_unknown_brand_raises(self, t):
        with pytest.raises(UnknownBrandError):
            t.to_vss("SOME_Signal", brand="nonexistent")

    def test_unknown_signal_raises(self, t):
        with pytest.raises(SignalNotFoundError):
            t.to_vss("MB_FAKE_Signal", brand="mercedes")

    def test_case_insensitive(self, t):
        result = t.to_vss("mb_esp_vehiclespeed", brand="Mercedes")
        assert result.target_signal == "Vehicle.Speed"

    def test_tire_pressure_conversion(self, t):
        # Mercedes tire pressure: bar → kPa (factor=100)
        result = t.to_vss("MB_TPM_PressureFL", brand="mercedes", value=2.4)
        assert result.target_value == pytest.approx(240.0)
        assert result.target_unit == "kPa"
        assert result.source_unit == "bar"

    def test_tesla_tire_pressure_psi_to_kpa(self, t):
        result = t.to_vss("TESLA_TPMS_pressFL", brand="tesla", value=35)
        assert result.target_value == pytest.approx(241.3, abs=0.5)

    def test_obd2_coolant_temp(self, t):
        result = t.to_vss("OBD2_PID_05_CoolantTemp", brand="obd2")
        assert result.target_signal == "Vehicle.Powertrain.CombustionEngine.ECT"


# ── from_vss ──

class TestFromVSS:
    def test_speed_to_mercedes(self, t):
        result = t.from_vss("Vehicle.Speed", brand="mercedes")
        assert result.target_signal == "MB_ESP_VehicleSpeed"

    def test_speed_to_bmw(self, t):
        result = t.from_vss("Vehicle.Speed", brand="bmw")
        assert result.target_signal == "BMW_DSC_VehicleSpeed"

    def test_speed_to_tesla(self, t):
        result = t.from_vss("Vehicle.Speed", brand="tesla")
        assert result.target_signal == "TESLA_DI_vehicleSpeed"

    def test_soc_to_hyundai(self, t):
        result = t.from_vss("Vehicle.Powertrain.TractionBattery.StateOfCharge.Current", brand="kia")
        assert result.target_signal == "HKG_BMS_SOC"

    def test_with_value_conversion(self, t):
        # VSS speed (km/h) → Tesla (mph)
        result = t.from_vss("Vehicle.Speed", brand="tesla", value=100)
        assert result.target_value == pytest.approx(62.14, abs=0.1)

    def test_unknown_vss_path(self, t):
        with pytest.raises(SignalNotFoundError):
            t.from_vss("Vehicle.Nonexistent.Signal", brand="mercedes")


# ── cross_brand ──

class TestCrossBrand:
    def test_mercedes_to_bmw_speed(self, t):
        result = t.cross_brand("MB_ESP_VehicleSpeed", "mercedes", "bmw")
        assert result.target_signal == "BMW_DSC_VehicleSpeed"
        assert result.source_brand == "mercedes"
        assert result.target_brand == "bmw"

    def test_tesla_to_vw_soc(self, t):
        result = t.cross_brand("TESLA_BMS_SOC", "tesla", "volkswagen")
        assert result.target_signal == "VW_BMS_BatterySOC"

    def test_with_unit_conversion(self, t):
        # Tesla speed (mph) → Mercedes speed (km/h) — both should end up as km/h
        result = t.cross_brand("TESLA_DI_vehicleSpeed", "tesla", "mercedes", value=60)
        # 60 mph → 96.56 km/h via VSS → 96.56 km/h (Mercedes also uses km/h)
        assert result.target_value == pytest.approx(96.56, abs=0.1)


# ── detect_brand ──

class TestDetectBrand:
    def test_detect_mercedes(self, t):
        result = t.detect_brand(["MB_ESP_VehicleSpeed", "MB_ECM_EngineSpeed"])
        assert result is not None
        assert result.brand == "mercedes"

    def test_detect_tesla(self, t):
        result = t.detect_brand(["TESLA_BMS_SOC", "TESLA_DI_vehicleSpeed"])
        assert result is not None
        assert result.brand == "tesla"

    def test_detect_from_dict(self, t):
        result = t.detect_brand({"BMW_DME_EngineSpeed": 3500, "BMW_DSC_VehicleSpeed": 120})
        assert result is not None
        assert result.brand == "bmw"

    def test_detect_empty(self, t):
        result = t.detect_brand([])
        assert result is None


# ── batch operations ──

class TestBatch:
    def test_batch_to_vss(self, t):
        signals = {
            "MB_ESP_VehicleSpeed": 120.0,
            "MB_ECM_EngineSpeed": 3500.0,
            "MB_FAKE_Signal": None,  # should be skipped
        }
        results = t.batch_to_vss(signals, "mercedes")
        assert "MB_ESP_VehicleSpeed" in results
        assert "MB_ECM_EngineSpeed" in results
        assert "MB_FAKE_Signal" not in results

    def test_batch_from_vss(self, t):
        signals = {
            "Vehicle.Speed": 100.0,
            "Vehicle.Powertrain.CombustionEngine.Speed": 3000.0,
        }
        results = t.batch_from_vss(signals, "mercedes")
        assert len(results) == 2


# ── search ──

class TestSearch:
    def test_search_speed(self, t):
        results = t.search("speed")
        assert len(results) > 0
        # At least one result should contain "Speed" in the signal
        assert any("Speed" in r.target_signal or "Speed" in r.source_signal for r in results)

    def test_search_with_brand(self, t):
        results = t.search("battery", brand="tesla")
        assert len(results) > 0
        assert all(r.source_brand == "tesla" for r in results)

    def test_search_vss(self, t):
        results = t.search_vss("tire pressure")
        assert len(results) > 0


# ── introspection ──

class TestIntrospection:
    def test_list_brands(self, t):
        brands = t.list_brands()
        assert "mercedes" in brands
        assert "bmw" in brands
        assert "tesla" in brands
        assert "volkswagen" in brands
        assert "toyota" in brands
        assert "hyundai" in brands
        assert "obd2" in brands

    def test_list_mappings(self, t):
        mappings = t.list_mappings("mercedes")
        assert len(mappings) > 40  # We defined 50+ mercedes mappings

    def test_coverage(self, t):
        cov = t.coverage("mercedes")
        assert cov["mapped"] > 0
        assert cov["total_vss"] > 0
        assert 0 < cov["coverage_pct"] <= 100

    def test_get_vss_signal(self, t):
        signal = t.get_vss_signal("Vehicle.Speed")
        assert signal is not None
        assert signal.unit == "km/h"
