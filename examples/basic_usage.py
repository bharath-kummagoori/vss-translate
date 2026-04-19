"""Basic usage examples for vss-translate."""

from vss_translate import SignalTranslator

t = SignalTranslator()

# ─────────────────────────────────────────────
# 1. OEM → VSS (What's the standard name?)
# ─────────────────────────────────────────────
print("=== OEM -> VSS ===")
result = t.to_vss("MB_ESP_VehicleSpeed", brand="mercedes")
print(f"{result.source_signal} -> {result.target_signal}")

result = t.to_vss("BMW_DME_EngineSpeed", brand="bmw")
print(f"{result.source_signal} -> {result.target_signal}")

# ─────────────────────────────────────────────
# 2. VSS → OEM (What does Mercedes call it?)
# ─────────────────────────────────────────────
print("\n=== VSS -> OEM ===")
result = t.from_vss("Vehicle.Speed", brand="mercedes")
print(f"{result.source_signal} -> {result.target_signal}")

result = t.from_vss("Vehicle.Speed", brand="tesla")
print(f"{result.source_signal} -> {result.target_signal}")

# ─────────────────────────────────────────────
# 3. Cross-brand (Mercedes → BMW)
# ─────────────────────────────────────────────
print("\n=== Cross-Brand Translation ===")
result = t.cross_brand("MB_ESP_VehicleSpeed", "mercedes", "bmw")
print(f"{result.source_signal} ({result.source_brand}) -> {result.target_signal} ({result.target_brand})")

# ─────────────────────────────────────────────
# 4. Value conversion (Tesla mph → VSS km/h)
# ─────────────────────────────────────────────
print("\n=== Value Conversion ===")
result = t.to_vss("TESLA_DI_vehicleSpeed", brand="tesla", value=60)
print(f"{result.source_value} {result.source_unit} -> {result.target_value:.1f} {result.target_unit}")

result = t.to_vss("MB_TPM_PressureFL", brand="mercedes", value=2.4)
print(f"{result.source_value} {result.source_unit} -> {result.target_value:.0f} {result.target_unit}")

# ─────────────────────────────────────────────
# 5. Auto-detect brand
# ─────────────────────────────────────────────
print("\n=== Brand Detection ===")
detection = t.detect_brand(["MB_ESP_VehicleSpeed", "MB_ECM_EngineSpeed", "MB_IC_FuelLevel"])
print(f"Detected: {detection.brand} (confidence: {detection.confidence:.0%})")

detection = t.detect_brand({"TESLA_BMS_SOC": 85, "TESLA_DI_vehicleSpeed": 65})
print(f"Detected: {detection.brand} (confidence: {detection.confidence:.0%})")

# ─────────────────────────────────────────────
# 6. Search
# ─────────────────────────────────────────────
print("\n=== Search ===")
results = t.search("battery", brand="tesla", limit=5)
for r in results:
    print(f"  {r.source_signal} -> {r.target_signal}")

# ─────────────────────────────────────────────
# 7. List supported brands & coverage
# ─────────────────────────────────────────────
print("\n=== Brands & Coverage ===")
for brand in t.list_brands():
    cov = t.coverage(brand)
    print(f"  {brand:<15} {cov['mapped']:>3} signals ({cov['coverage_pct']}% VSS coverage)")
