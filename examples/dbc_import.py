"""DBC file import example — parse a real CAN database and map to VSS.

This example shows how to:
1. Parse a DBC file (standard CAN database format)
2. Auto-suggest VSS mappings for each signal
3. Register the mappings as a new brand
4. Use the new brand with SignalTranslator
5. Save/load mappings for reuse
"""

from pathlib import Path
from vss_translate import SignalTranslator, DBCParser

# Path to the sample DBC file (included in the repo)
SAMPLE_DBC = Path(__file__).parent.parent / "tests" / "sample.dbc"

parser = DBCParser()

# ─────────────────────────────────────────────
# 1. Parse the DBC file
# ─────────────────────────────────────────────
print("=== Parsing DBC File ===")
signals = parser.parse(SAMPLE_DBC)
print("Parsed %d signals from %d messages:" % (
    len(signals), len(set(s.message_name for s in signals))))
print()

for sig in signals[:10]:  # Show first 10
    print("  [0x%03X] %-25s %d|%d  %s  %s" % (
        sig.can_id, sig.name, sig.start_bit, sig.bit_length,
        sig.unit or "(no unit)", sig.message_name))
if len(signals) > 10:
    print("  ... and %d more" % (len(signals) - 10))

# ─────────────────────────────────────────────
# 2. Auto-suggest VSS mappings
# ─────────────────────────────────────────────
print("\n=== Auto-Suggested VSS Mappings ===")
suggestions = parser.suggest_mappings(signals, min_confidence=0.3)
print("Found %d mappings (out of %d signals):\n" % (len(suggestions), len(signals)))

for s in suggestions:
    conf = "%d%%" % (s.confidence * 100)
    unit_info = ""
    if s.dbc_unit and s.vss_unit and s.dbc_unit != s.vss_unit:
        unit_info = " (%s -> %s, x%.2f)" % (s.dbc_unit, s.vss_unit, s.conversion_factor)
    elif s.dbc_unit:
        unit_info = " (%s)" % s.dbc_unit
    print("  [%4s] %-25s -> %s%s" % (conf, s.dbc_signal, s.vss_path, unit_info))

# ─────────────────────────────────────────────
# 3. Register as a new brand
# ─────────────────────────────────────────────
print("\n=== Registering as Brand ===")
count = parser.register_as_brand(suggestions, brand="my_car", aliases=["mycar"])
print("Registered %d mappings as brand 'my_car'" % count)

# ─────────────────────────────────────────────
# 4. Use with SignalTranslator
# ─────────────────────────────────────────────
print("\n=== Using with SignalTranslator ===")
t = SignalTranslator()

# Now 'my_car' works like any other brand
result = t.to_vss("ESP_VehicleSpeed", brand="my_car")
print("to_vss:      ESP_VehicleSpeed -> %s" % result.target_signal)

result = t.from_vss("Vehicle.Speed", brand="my_car")
print("from_vss:    Vehicle.Speed -> %s" % result.target_signal)

# Cross-brand: my_car -> Tesla
result = t.cross_brand("ESP_VehicleSpeed", "my_car", "tesla")
print("cross_brand: ESP_VehicleSpeed (my_car) -> %s (tesla)" % result.target_signal)

# Brand detection still works
detection = t.detect_brand(["ESP_VehicleSpeed", "ECM_EngineSpeed", "IC_FuelLevel"])
if detection:
    print("detect:      %s (confidence: %d%%)" % (detection.brand, detection.confidence * 100))

# Coverage
cov = t.coverage("my_car")
print("coverage:    %d signals mapped (%s%% of VSS)" % (cov["mapped"], cov["coverage_pct"]))

# ─────────────────────────────────────────────
# 5. Save mapping for reuse
# ─────────────────────────────────────────────
print("\n=== Save & Reload ===")
outfile = Path(__file__).parent / "my_car_mapping.json"
parser.save_mapping(suggestions, outfile)
print("Saved to: %s" % outfile)

# Later, load and register in one step
count = parser.load_and_register(outfile, brand="my_car_v2")
print("Reloaded and registered %d mappings as 'my_car_v2'" % count)

# Clean up the example file
outfile.unlink()
print("Cleaned up example file")
