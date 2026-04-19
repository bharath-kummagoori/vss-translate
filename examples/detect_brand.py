"""Brand detection example — identify the car brand from CAN signal names."""

from vss_translate import SignalTranslator

t = SignalTranslator()

# Scenario: You receive a CAN log with unknown signals
unknown_signals = [
    "BMW_DME_EngineSpeed",
    "BMW_DSC_VehicleSpeed",
    "BMW_EGS_CurrentGear",
    "BMW_KOMBI_FuelLevel",
    "BMW_RDC_PressFL",
    "BMW_KOMBI_OutsideTemp",
]

print("=== Unknown Signal Set ===")
for s in unknown_signals:
    print(f"  {s}")

print("\n=== Detection Results ===")
all_results = t.detect_all_brands(unknown_signals)
for result in all_results:
    print(f"  {result.brand:<15} confidence: {result.confidence:.0%}  "
          f"(matched {result.matched_signals}/{result.total_signals} signals)")

best = t.detect_brand(unknown_signals)
if best:
    print(f"\nBest match: {best.brand} ({best.confidence:.0%} confidence)")

    # Now translate all signals using the detected brand
    print(f"\n=== Translated to VSS ===")
    for signal in unknown_signals:
        result = t.to_vss(signal, brand=best.brand)
        print(f"  {signal:<30} → {result.target_signal}")
