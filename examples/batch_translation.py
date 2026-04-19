"""Batch translation example — translate a full data snapshot at once."""

from vss_translate import SignalTranslator

t = SignalTranslator()

# Simulate a Mercedes CAN data snapshot
mercedes_data = {
    "MB_ESP_VehicleSpeed": 120.5,
    "MB_ECM_EngineSpeed": 3500.0,
    "MB_ECM_CoolantTemp": 92.0,
    "MB_IC_FuelLevel": 65.0,
    "MB_TPM_PressureFL": 2.4,
    "MB_TPM_PressureFR": 2.4,
    "MB_TPM_PressureRL": 2.3,
    "MB_TPM_PressureRR": 2.3,
    "MB_IC_OutsideTemp": 22.0,
}

print("=== Mercedes → VSS (Batch) ===")
results = t.batch_to_vss(mercedes_data, "mercedes")

for oem_signal, result in results.items():
    if result.source_value is not None and result.target_value is not None:
        unit_info = f"{result.source_value} {result.source_unit} → {result.target_value:.1f} {result.target_unit}"
    else:
        unit_info = ""
    print(f"  {oem_signal:<30} → {result.target_signal:<55} {unit_info}")


# Now convert the same data to Tesla format
print("\n=== VSS → Tesla (What would Tesla call these?) ===")
vss_data = {result.target_signal: result.target_value for result in results.values()}
tesla_results = t.batch_from_vss(vss_data, "tesla")

for vss_path, result in tesla_results.items():
    if result.source_value is not None and result.target_value is not None:
        unit_info = f"{result.source_value:.1f} {result.source_unit} → {result.target_value:.1f} {result.target_unit}"
    else:
        unit_info = ""
    print(f"  {vss_path:<55} → {result.target_signal:<30} {unit_info}")
