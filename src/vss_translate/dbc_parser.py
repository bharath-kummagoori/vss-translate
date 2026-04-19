"""DBC file parser — import real CAN databases and map signals to VSS.

Supports two modes:
1. Built-in lightweight parser (zero dependencies)
2. cantools-based parser (install with: pip install vss-translate[can])

Usage::

    from vss_translate.dbc_parser import DBCParser

    parser = DBCParser()

    # Parse a DBC file
    signals = parser.parse("my_vehicle.dbc")

    # Auto-suggest VSS mappings
    suggestions = parser.suggest_mappings(signals)

    # Register as a new brand
    parser.register_as_brand(suggestions, brand="my_car")

    # Save mapping for reuse
    parser.save_mapping(suggestions, "my_car_mapping.json")

    # Load a saved mapping and register it
    parser.load_and_register("my_car_mapping.json", brand="my_car")
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from difflib import SequenceMatcher
from pathlib import Path

from .exceptions import DBCParseError
from .mappings._registry import register_brand
from .models import SignalMapping
from .vss import VSS_SIGNALS


# ──────────────────────────────────────────────────────────
#  Data models for parsed DBC signals
# ──────────────────────────────────────────────────────────

@dataclass
class DBCSignal:
    """A signal parsed from a DBC file."""
    name: str
    message_name: str
    can_id: int
    start_bit: int
    bit_length: int
    byte_order: str = "little_endian"    # "little_endian" or "big_endian"
    is_signed: bool = False
    factor: float = 1.0
    offset: float = 0.0
    min_value: float = 0.0
    max_value: float = 0.0
    unit: str = ""
    sender: str = ""
    receivers: list[str] = field(default_factory=list)
    comment: str = ""


@dataclass
class MappingSuggestion:
    """A suggested mapping from a DBC signal to a VSS path."""
    dbc_signal: str
    dbc_message: str
    can_id: int
    vss_path: str
    confidence: float           # 0.0 to 1.0
    dbc_unit: str = ""
    vss_unit: str = ""
    conversion_factor: float = 1.0
    conversion_offset: float = 0.0
    start_bit: int = 0
    bit_length: int = 0
    match_reason: str = ""      # Why this mapping was suggested


# ──────────────────────────────────────────────────────────
#  Keyword-to-VSS mapping rules for auto-suggestion
# ──────────────────────────────────────────────────────────

_KEYWORD_RULES: list[tuple[list[str], str, float]] = [
    # (keywords_any_must_match, vss_path, base_confidence)

    # Speed & Motion
    (["vehiclespeed", "vehicle_speed", "veh_spd", "fahrzeuggeschw"],
     "Vehicle.Speed", 0.9),
    (["wheelspeed_fl", "wheel_spd_fl", "radgeschw_vl"],
     "Vehicle.Chassis.Axle.Row1.Wheel.Left.Speed", 0.85),
    (["wheelspeed_fr", "wheel_spd_fr", "radgeschw_vr"],
     "Vehicle.Chassis.Axle.Row1.Wheel.Right.Speed", 0.85),
    (["wheelspeed_rl", "wheel_spd_rl", "radgeschw_hl"],
     "Vehicle.Chassis.Axle.Row2.Wheel.Left.Speed", 0.85),
    (["wheelspeed_rr", "wheel_spd_rr", "radgeschw_hr"],
     "Vehicle.Chassis.Axle.Row2.Wheel.Right.Speed", 0.85),
    (["odometer", "odo_", "kilometerstand"],
     "Vehicle.TraveledDistance", 0.85),

    # Engine
    (["enginerpm", "engine_speed", "enginespeed", "eng_spd", "motordrehzahl", "eng_rpm"],
     "Vehicle.Powertrain.CombustionEngine.Speed", 0.9),
    (["coolanttemp", "coolant_temp", "ect_", "kuehlmitteltemp", "enginecoolant"],
     "Vehicle.Powertrain.CombustionEngine.ECT", 0.9),
    (["oiltemp", "oil_temp", "engine_oil_t", "oeltemp", "motoroeltemp"],
     "Vehicle.Powertrain.CombustionEngine.EOT", 0.85),
    (["throttlepos", "throttle_pos", "tps_", "drosselklappe", "accel_pedal_pos"],
     "Vehicle.Powertrain.CombustionEngine.TPS", 0.85),
    (["engineload", "engine_load", "eng_load", "motorlast"],
     "Vehicle.Powertrain.CombustionEngine.EngineLoad", 0.85),
    (["enginetorque", "engine_torque", "eng_trq", "motordrehmoment"],
     "Vehicle.Powertrain.CombustionEngine.Torque", 0.85),
    (["maf_", "massairflow", "mass_air_flow", "luftmassenmesser"],
     "Vehicle.Powertrain.CombustionEngine.MAF", 0.85),
    (["manifoldpress", "map_", "intake_press", "saugrohrdruck"],
     "Vehicle.Powertrain.CombustionEngine.MAP", 0.8),

    # Transmission
    (["currentgear", "current_gear", "gear_pos", "gangposition", "act_gear"],
     "Vehicle.Powertrain.Transmission.CurrentGear", 0.85),
    (["transtemp", "trans_temp", "transmission_temp", "getriebeoel"],
     "Vehicle.Powertrain.Transmission.Temperature", 0.85),

    # Fuel
    (["fuellevel", "fuel_level", "fuel_lvl", "tankfuellstand", "tank_level"],
     "Vehicle.Powertrain.FuelSystem.Level", 0.9),
    (["fuelrange", "fuel_range", "remaining_range", "reichweite"],
     "Vehicle.Powertrain.FuelSystem.Range", 0.85),
    (["fuelconsumption", "fuel_cons", "verbrauch"],
     "Vehicle.Powertrain.FuelSystem.InstantConsumption", 0.8),

    # EV Battery
    (["batterysoc", "battery_soc", "soc_", "hv_soc", "state_of_charge"],
     "Vehicle.Powertrain.TractionBattery.StateOfCharge.Current", 0.9),
    (["batterysoh", "battery_soh", "soh_", "state_of_health"],
     "Vehicle.Powertrain.TractionBattery.StateOfHealth", 0.9),
    (["batteryvolts", "battery_voltage", "hv_voltage", "pack_voltage", "batteriespannung"],
     "Vehicle.Powertrain.TractionBattery.CurrentVoltage", 0.85),
    (["batterycurrent", "battery_current", "hv_current", "pack_current"],
     "Vehicle.Powertrain.TractionBattery.CurrentCurrent", 0.85),
    (["batterytemp", "battery_temp", "pack_temp", "batterietemperatur"],
     "Vehicle.Powertrain.TractionBattery.Temperature.Average", 0.8),
    (["electricrange", "ev_range", "e_range", "elektr_reichweite"],
     "Vehicle.Powertrain.TractionBattery.Range", 0.85),
    (["chargingactive", "charging_status", "is_charging", "ladestatus"],
     "Vehicle.Powertrain.TractionBattery.IsCharging", 0.85),
    (["chargepower", "charge_power", "charge_rate", "ladeleistung"],
     "Vehicle.Powertrain.TractionBattery.Charging.ChargeRate", 0.85),

    # Steering
    (["steeringangle", "steering_angle", "steer_angle", "sas_angle", "lenkwinkel"],
     "Vehicle.Chassis.SteeringWheel.Angle", 0.9),

    # Brakes
    (["brakepedalpos", "brake_pedal", "brakepedal", "bremspedal"],
     "Vehicle.Chassis.Brake.PedalPosition", 0.85),
    (["brakeactive", "brake_active", "is_braking", "bremse_aktiv"],
     "Vehicle.Chassis.Brake.IsDriverBraking", 0.85),
    (["absactive", "abs_active", "abs_engaged"],
     "Vehicle.ADAS.ABS.IsEngaged", 0.85),

    # Accelerator
    (["accelpedalpos", "accel_pedal", "acceleratorpedal", "gaspedal", "fahrpedal"],
     "Vehicle.Chassis.Accelerator.PedalPosition", 0.85),

    # Tire pressure
    (["tirepressfl", "tire_press_fl", "tpms_fl", "reifendruck_vl", "press_fl"],
     "Vehicle.Chassis.Axle.Row1.Wheel.Left.Tire.Pressure", 0.9),
    (["tirepressfr", "tire_press_fr", "tpms_fr", "reifendruck_vr", "press_fr"],
     "Vehicle.Chassis.Axle.Row1.Wheel.Right.Tire.Pressure", 0.9),
    (["tirepressrl", "tire_press_rl", "tpms_rl", "reifendruck_hl", "press_rl"],
     "Vehicle.Chassis.Axle.Row2.Wheel.Left.Tire.Pressure", 0.9),
    (["tirepressrr", "tire_press_rr", "tpms_rr", "reifendruck_hr", "press_rr"],
     "Vehicle.Chassis.Axle.Row2.Wheel.Right.Tire.Pressure", 0.9),

    # Lights
    (["highbeam", "high_beam", "fernlicht"],
     "Vehicle.Body.Lights.IsHighBeamOn", 0.85),
    (["lowbeam", "low_beam", "abblendlicht"],
     "Vehicle.Body.Lights.IsLowBeamOn", 0.85),
    (["turnleft", "turn_left", "indicator_left", "blinker_links"],
     "Vehicle.Body.Lights.IsLeftIndicatorOn", 0.85),
    (["turnright", "turn_right", "indicator_right", "blinker_rechts"],
     "Vehicle.Body.Lights.IsRightIndicatorOn", 0.85),
    (["hazardlight", "hazard_", "warnblinker"],
     "Vehicle.Body.Lights.IsHazardOn", 0.85),

    # Doors
    (["dooropenfl", "door_fl", "door_driver_front", "tuer_vl"],
     "Vehicle.Cabin.Door.Row1.Left.IsOpen", 0.85),
    (["dooropenfr", "door_fr", "door_passenger_front", "tuer_vr"],
     "Vehicle.Cabin.Door.Row1.Right.IsOpen", 0.85),
    (["dooropenrl", "door_rl", "door_driver_rear", "tuer_hl"],
     "Vehicle.Cabin.Door.Row2.Left.IsOpen", 0.85),
    (["dooropenrr", "door_rr", "door_passenger_rear", "tuer_hr"],
     "Vehicle.Cabin.Door.Row2.Right.IsOpen", 0.85),

    # Trunk / Hood
    (["trunkopen", "trunk_open", "boot_open", "kofferraum"],
     "Vehicle.Body.Trunk.Rear.IsOpen", 0.85),
    (["hoodopen", "hood_open", "bonnet_open", "motorhaube"],
     "Vehicle.Body.Hood.IsOpen", 0.85),

    # Seatbelt
    (["driverbelt", "driver_belt", "seatbelt_driver", "gurt_fahrer"],
     "Vehicle.Cabin.Seat.Row1.Pos1.IsBelted", 0.85),
    (["passengerbelt", "passenger_belt", "seatbelt_pass", "gurt_beifahrer"],
     "Vehicle.Cabin.Seat.Row1.Pos2.IsBelted", 0.85),

    # Climate
    (["outsidetemp", "outside_temp", "ambient_temp", "aussentemp", "ext_temp"],
     "Vehicle.Exterior.AirTemperature", 0.9),
    (["acactive", "ac_active", "ac_compressor", "klimaanlage"],
     "Vehicle.Cabin.HVAC.IsAirConditioningActive", 0.85),

    # ADAS
    (["cruisecontrolactive", "cruise_active", "acc_active", "tempomat"],
     "Vehicle.ADAS.CruiseControl.IsActive", 0.85),
    (["cruisesetspeed", "cruise_set_speed", "acc_set_speed", "tempomat_soll"],
     "Vehicle.ADAS.CruiseControl.SpeedSet", 0.85),
    (["escactive", "esc_active", "esp_active", "stabilitaetskontrolle"],
     "Vehicle.ADAS.ESC.IsEngaged", 0.85),
]

# Unit conversion lookup: (from_unit, to_unit) -> (factor, offset)
_UNIT_CONVERSIONS: dict[tuple[str, str], tuple[float, float]] = {
    ("mph", "km/h"): (1.60934, 0.0),
    ("km/h", "mph"): (0.62137, 0.0),
    ("psi", "kPa"): (6.89476, 0.0),
    ("kPa", "psi"): (0.14504, 0.0),
    ("bar", "kPa"): (100.0, 0.0),
    ("kPa", "bar"): (0.01, 0.0),
    ("psi", "bar"): (0.06895, 0.0),
    ("bar", "psi"): (14.5038, 0.0),
    ("degF", "celsius"): (0.5556, -17.7778),
    ("fahrenheit", "celsius"): (0.5556, -17.7778),
    ("mi", "km"): (1.60934, 0.0),
    ("km", "mi"): (0.62137, 0.0),
    ("miles", "km"): (1.60934, 0.0),
    ("gal", "l"): (3.78541, 0.0),
    ("l", "gal"): (0.26417, 0.0),
    ("ft", "m"): (0.3048, 0.0),
    ("m", "ft"): (3.28084, 0.0),
    ("in", "mm"): (25.4, 0.0),
    ("mm", "in"): (0.03937, 0.0),
    ("lb", "kg"): (0.45359, 0.0),
    ("kg", "lb"): (2.20462, 0.0),
    ("min", "s"): (60.0, 0.0),
    ("s", "min"): (0.01667, 0.0),
}


# ──────────────────────────────────────────────────────────
#  Built-in lightweight DBC parser
# ──────────────────────────────────────────────────────────

def _parse_dbc_builtin(filepath: str | Path) -> list[DBCSignal]:
    """Parse a DBC file using the built-in parser (no dependencies).

    Handles the most common DBC format:
        BO_ <can_id> <message_name>: <dlc> <sender>
         SG_ <signal_name> : <start>|<length>@<endian><sign> (<factor>,<offset>) [<min>|<max>] "<unit>" <receivers>
    """
    filepath = Path(filepath)
    if not filepath.exists():
        raise DBCParseError(str(filepath), "File not found")

    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        raise DBCParseError(str(filepath), str(e))

    signals: list[DBCSignal] = []
    current_msg_name = ""
    current_can_id = 0
    current_sender = ""

    # Regex patterns
    msg_pattern = re.compile(
        r'BO_\s+(\d+)\s+(\w+)\s*:\s*(\d+)\s+(\w+)'
    )
    sig_pattern = re.compile(
        r'SG_\s+(\w+)\s*:\s*(\d+)\|(\d+)@([01])([+-])'
        r'\s*\(\s*([^,]+)\s*,\s*([^)]+)\s*\)'
        r'\s*\[\s*([^|]+)\|([^\]]+)\]'
        r'\s*"([^"]*)"'
        r'\s*(.*)'
    )
    comment_pattern = re.compile(
        r'CM_\s+SG_\s+(\d+)\s+(\w+)\s+"([^"]*)"'
    )

    # First pass: parse messages and signals
    for line in content.splitlines():
        line = line.strip()

        msg_match = msg_pattern.match(line)
        if msg_match:
            current_can_id = int(msg_match.group(1)) & 0x7FFFFFFF  # Mask extended ID bit
            current_msg_name = msg_match.group(2)
            current_sender = msg_match.group(4)
            continue

        sig_match = sig_pattern.match(line)
        if sig_match:
            receivers_str = sig_match.group(11).strip()
            receivers = [r.strip() for r in receivers_str.split(",") if r.strip() and r.strip() != "Vector__XXX"]

            signals.append(DBCSignal(
                name=sig_match.group(1),
                message_name=current_msg_name,
                can_id=current_can_id,
                start_bit=int(sig_match.group(2)),
                bit_length=int(sig_match.group(3)),
                byte_order="big_endian" if sig_match.group(4) == "0" else "little_endian",
                is_signed=sig_match.group(5) == "-",
                factor=float(sig_match.group(6)),
                offset=float(sig_match.group(7)),
                min_value=float(sig_match.group(8)),
                max_value=float(sig_match.group(9)),
                unit=sig_match.group(10),
                sender=current_sender,
                receivers=receivers,
            ))

    # Second pass: attach comments
    comments: dict[tuple[int, str], str] = {}
    for match in comment_pattern.finditer(content):
        can_id = int(match.group(1)) & 0x7FFFFFFF
        sig_name = match.group(2)
        comment = match.group(3)
        comments[(can_id, sig_name)] = comment

    for sig in signals:
        key = (sig.can_id, sig.name)
        if key in comments:
            sig.comment = comments[key]

    return signals


def _parse_dbc_cantools(filepath: str | Path) -> list[DBCSignal]:
    """Parse a DBC file using cantools (pip install cantools)."""
    try:
        import cantools
    except ImportError:
        raise ImportError(
            "cantools is required for advanced DBC parsing. "
            "Install with: pip install vss-translate[can]"
        )

    filepath = Path(filepath)
    if not filepath.exists():
        raise DBCParseError(str(filepath), "File not found")

    try:
        db = cantools.database.load_file(str(filepath))
    except Exception as e:
        raise DBCParseError(str(filepath), str(e))

    signals: list[DBCSignal] = []
    for msg in db.messages:
        for sig in msg.signals:
            signals.append(DBCSignal(
                name=sig.name,
                message_name=msg.name,
                can_id=msg.frame_id,
                start_bit=sig.start,
                bit_length=sig.length,
                byte_order="big_endian" if sig.byte_order == "big_endian" else "little_endian",
                is_signed=sig.is_signed,
                factor=sig.scale,
                offset=sig.offset,
                min_value=sig.minimum or 0.0,
                max_value=sig.maximum or 0.0,
                unit=sig.unit or "",
                sender=msg.senders[0] if msg.senders else "",
                comment=sig.comment or "",
            ))

    return signals


# ──────────────────────────────────────────────────────────
#  Main DBCParser class
# ──────────────────────────────────────────────────────────

class DBCParser:
    """Parse DBC files and map CAN signals to COVESA VSS.

    Usage::

        parser = DBCParser()

        # Parse DBC file
        signals = parser.parse("vehicle.dbc")

        # Get auto-suggested VSS mappings
        suggestions = parser.suggest_mappings(signals)

        # Review suggestions
        for s in suggestions:
            print(f"{s.dbc_signal} -> {s.vss_path} ({s.confidence:.0%})")

        # Register as a new brand for use with SignalTranslator
        parser.register_as_brand(suggestions, brand="my_vehicle")

        # Save mapping for reuse
        parser.save_mapping(suggestions, "my_vehicle_mapping.json")
    """

    def __init__(self, use_cantools: bool = False) -> None:
        """Initialize the parser.

        Args:
            use_cantools: If True, use cantools library for parsing.
                         If False (default), use the built-in lightweight parser.
                         cantools handles more edge cases and DBC variants.
        """
        self._use_cantools = use_cantools

    def parse(self, filepath: str | Path) -> list[DBCSignal]:
        """Parse a DBC file and return all signals.

        Args:
            filepath: Path to the .dbc file.

        Returns:
            List of DBCSignal objects.

        Raises:
            DBCParseError: If the file cannot be parsed.
        """
        if self._use_cantools:
            return _parse_dbc_cantools(filepath)
        return _parse_dbc_builtin(filepath)

    def suggest_mappings(self, signals: list[DBCSignal],
                         min_confidence: float = 0.3) -> list[MappingSuggestion]:
        """Auto-suggest VSS mappings for parsed DBC signals.

        Uses keyword matching, unit matching, and fuzzy string similarity
        to find the best VSS path for each DBC signal.

        Args:
            signals: List of DBCSignal from parse().
            min_confidence: Minimum confidence threshold (0-1).

        Returns:
            List of MappingSuggestion sorted by confidence (highest first).
        """
        suggestions: list[MappingSuggestion] = []

        for sig in signals:
            best = self._find_best_vss_match(sig)
            if best and best.confidence >= min_confidence:
                suggestions.append(best)

        suggestions.sort(key=lambda s: s.confidence, reverse=True)
        return suggestions

    def register_as_brand(self, suggestions: list[MappingSuggestion],
                          brand: str, aliases: list[str] | None = None,
                          min_confidence: float = 0.5) -> int:
        """Register suggested mappings as a new brand in vss-translate.

        After registration, the brand can be used with SignalTranslator:
            translator.to_vss("my_signal", brand="my_vehicle")

        Args:
            suggestions: List of MappingSuggestion from suggest_mappings().
            brand: Brand name to register (e.g., "mercedes_w213").
            aliases: Optional brand aliases.
            min_confidence: Only register suggestions above this confidence.

        Returns:
            Number of mappings registered.
        """
        mappings: list[SignalMapping] = []
        for s in suggestions:
            if s.confidence < min_confidence:
                continue
            mappings.append(SignalMapping(
                vss_path=s.vss_path,
                oem_signal=s.dbc_signal,
                brand=brand,
                vss_unit=s.vss_unit,
                oem_unit=s.dbc_unit,
                conversion_factor=s.conversion_factor,
                conversion_offset=s.conversion_offset,
                description=f"Auto-mapped from DBC: {s.dbc_message} (0x{s.can_id:03X})",
                can_id=s.can_id,
                can_start_bit=s.start_bit,
                can_bit_length=s.bit_length,
            ))

        if mappings:
            register_brand(brand, mappings, aliases=aliases)
        return len(mappings)

    def save_mapping(self, suggestions: list[MappingSuggestion],
                     filepath: str | Path) -> None:
        """Save suggested mappings to a JSON file for reuse.

        Args:
            suggestions: List of MappingSuggestion.
            filepath: Output JSON file path.
        """
        data = {
            "version": "1.0",
            "generator": "vss-translate",
            "mappings": [
                {
                    "dbc_signal": s.dbc_signal,
                    "dbc_message": s.dbc_message,
                    "can_id": s.can_id,
                    "vss_path": s.vss_path,
                    "confidence": s.confidence,
                    "dbc_unit": s.dbc_unit,
                    "vss_unit": s.vss_unit,
                    "conversion_factor": s.conversion_factor,
                    "conversion_offset": s.conversion_offset,
                    "start_bit": s.start_bit,
                    "bit_length": s.bit_length,
                    "match_reason": s.match_reason,
                }
                for s in suggestions
            ],
        }
        Path(filepath).write_text(json.dumps(data, indent=2), encoding="utf-8")

    def load_mapping(self, filepath: str | Path) -> list[MappingSuggestion]:
        """Load mappings from a previously saved JSON file.

        Args:
            filepath: Path to the mapping JSON file.

        Returns:
            List of MappingSuggestion.
        """
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"Mapping file not found: {filepath}")

        data = json.loads(path.read_text(encoding="utf-8"))
        suggestions: list[MappingSuggestion] = []

        for m in data.get("mappings", []):
            suggestions.append(MappingSuggestion(
                dbc_signal=m["dbc_signal"],
                dbc_message=m.get("dbc_message", ""),
                can_id=m.get("can_id", 0),
                vss_path=m["vss_path"],
                confidence=m.get("confidence", 1.0),
                dbc_unit=m.get("dbc_unit", ""),
                vss_unit=m.get("vss_unit", ""),
                conversion_factor=m.get("conversion_factor", 1.0),
                conversion_offset=m.get("conversion_offset", 0.0),
                start_bit=m.get("start_bit", 0),
                bit_length=m.get("bit_length", 0),
                match_reason=m.get("match_reason", "loaded from file"),
            ))

        return suggestions

    def load_and_register(self, filepath: str | Path, brand: str,
                          aliases: list[str] | None = None,
                          min_confidence: float = 0.0) -> int:
        """Load a mapping file and register it as a brand in one step.

        Args:
            filepath: Path to the mapping JSON file.
            brand: Brand name to register.
            aliases: Optional brand aliases.
            min_confidence: Minimum confidence threshold.

        Returns:
            Number of mappings registered.
        """
        suggestions = self.load_mapping(filepath)
        return self.register_as_brand(suggestions, brand, aliases, min_confidence)

    # ── Internal matching logic ──

    def _find_best_vss_match(self, sig: DBCSignal) -> MappingSuggestion | None:
        """Find the best VSS match for a single DBC signal."""
        candidates: list[MappingSuggestion] = []

        # Strategy 1: Keyword rule matching (highest priority)
        keyword_match = self._match_by_keywords(sig)
        if keyword_match:
            candidates.append(keyword_match)

        # Strategy 2: Unit + fuzzy name matching
        fuzzy_match = self._match_by_fuzzy(sig)
        if fuzzy_match:
            candidates.append(fuzzy_match)

        if not candidates:
            return None

        # Return highest confidence match
        candidates.sort(key=lambda c: c.confidence, reverse=True)
        return candidates[0]

    def _match_by_keywords(self, sig: DBCSignal) -> MappingSuggestion | None:
        """Match DBC signal against keyword rules."""
        # Normalize: lowercase, remove common prefixes and separators
        name_normalized = sig.name.lower().replace("_", "").replace("-", "").replace(".", "")
        msg_normalized = sig.message_name.lower().replace("_", "").replace("-", "")

        best_match: tuple[str, float, str] | None = None  # (vss_path, confidence, reason)

        for keywords, vss_path, base_confidence in _KEYWORD_RULES:
            for keyword in keywords:
                kw_clean = keyword.replace("_", "").replace("-", "")
                if kw_clean in name_normalized or kw_clean in msg_normalized:
                    confidence = base_confidence
                    reason = f"keyword match: '{keyword}'"

                    # Boost if unit also matches
                    vss_sig = VSS_SIGNALS.get(vss_path)
                    if vss_sig and sig.unit and sig.unit.lower() == vss_sig.unit.lower():
                        confidence = min(confidence + 0.05, 1.0)
                        reason += f" + unit match ({sig.unit})"

                    if best_match is None or confidence > best_match[1]:
                        best_match = (vss_path, confidence, reason)

        if best_match is None:
            return None

        vss_path, confidence, reason = best_match
        vss_sig = VSS_SIGNALS.get(vss_path)
        vss_unit = vss_sig.unit if vss_sig else ""

        factor, offset = self._get_unit_conversion(sig.unit, vss_unit)

        return MappingSuggestion(
            dbc_signal=sig.name,
            dbc_message=sig.message_name,
            can_id=sig.can_id,
            vss_path=vss_path,
            confidence=confidence,
            dbc_unit=sig.unit,
            vss_unit=vss_unit,
            conversion_factor=factor,
            conversion_offset=offset,
            start_bit=sig.start_bit,
            bit_length=sig.bit_length,
            match_reason=reason,
        )

    def _match_by_fuzzy(self, sig: DBCSignal) -> MappingSuggestion | None:
        """Match DBC signal using fuzzy string similarity against VSS catalog."""
        name_lower = sig.name.lower()
        best_path = ""
        best_score = 0.0

        for path, vss_sig in VSS_SIGNALS.items():
            # Compare against the leaf name and description
            leaf = vss_sig.leaf.lower()
            desc = vss_sig.description.lower()

            # Name similarity
            name_score = SequenceMatcher(None, name_lower, leaf).ratio()

            # Description similarity
            desc_score = SequenceMatcher(None, name_lower, desc).ratio()

            # Unit bonus
            unit_bonus = 0.1 if (sig.unit and vss_sig.unit
                                 and sig.unit.lower() == vss_sig.unit.lower()) else 0.0

            score = max(name_score, desc_score) * 0.7 + unit_bonus

            if score > best_score:
                best_score = score
                best_path = path

        if best_score < 0.3 or not best_path:
            return None

        vss_sig = VSS_SIGNALS.get(best_path)
        vss_unit = vss_sig.unit if vss_sig else ""
        factor, offset = self._get_unit_conversion(sig.unit, vss_unit)

        return MappingSuggestion(
            dbc_signal=sig.name,
            dbc_message=sig.message_name,
            can_id=sig.can_id,
            vss_path=best_path,
            confidence=round(best_score, 3),
            dbc_unit=sig.unit,
            vss_unit=vss_unit,
            conversion_factor=factor,
            conversion_offset=offset,
            start_bit=sig.start_bit,
            bit_length=sig.bit_length,
            match_reason=f"fuzzy match (score: {best_score:.2f})",
        )

    @staticmethod
    def _get_unit_conversion(from_unit: str, to_unit: str) -> tuple[float, float]:
        """Get conversion factor and offset between two units."""
        if not from_unit or not to_unit:
            return (1.0, 0.0)
        if from_unit.lower() == to_unit.lower():
            return (1.0, 0.0)

        key = (from_unit.lower().strip(), to_unit.lower().strip())
        if key in _UNIT_CONVERSIONS:
            return _UNIT_CONVERSIONS[key]

        # Try common aliases
        aliases = {
            "deg": "degrees", "degree": "degrees", "deg c": "celsius",
            "degc": "celsius", "c": "celsius", "kmh": "km/h", "kmph": "km/h",
            "m/s": "m/s", "kpa": "kPa", "mbar": "kPa",
        }
        norm_from = aliases.get(from_unit.lower().strip(), from_unit.lower().strip())
        norm_to = aliases.get(to_unit.lower().strip(), to_unit.lower().strip())

        if norm_from == norm_to:
            return (1.0, 0.0)

        key = (norm_from, norm_to)
        if key in _UNIT_CONVERSIONS:
            return _UNIT_CONVERSIONS[key]

        return (1.0, 0.0)
