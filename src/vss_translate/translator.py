"""SignalTranslator — the main public API for vss-translate."""

from __future__ import annotations

from .detector import BrandDetector
from .exceptions import SignalNotFoundError, UnknownBrandError
from .mapper import SignalMapper
from .mappings import get_brand_mappings, list_brands, resolve_brand
from .models import BrandDetectionResult, SignalMapping, TranslationResult
from .vss import VSS_SIGNALS, VSSSignal, get_signal, list_signals, search_signals


class SignalTranslator:
    """Translate between OEM-proprietary vehicle signals and COVESA VSS.

    This is the main entry point for the vss-translate library.

    Usage::

        from vss_translate import SignalTranslator

        t = SignalTranslator()

        # OEM → VSS
        result = t.to_vss("MB_ESP_VehicleSpeed", brand="mercedes")
        print(result.target_signal)  # "Vehicle.Speed"

        # VSS → OEM
        result = t.from_vss("Vehicle.Speed", brand="bmw")
        print(result.target_signal)  # "BMW_DSC_VehicleSpeed"

        # Cross-brand
        result = t.cross_brand("MB_ESP_VehicleSpeed", "mercedes", "bmw")
        print(result.target_signal)  # "BMW_DSC_VehicleSpeed"

        # Auto-detect brand
        brand = t.detect_brand(["MB_ESP_VehicleSpeed", "MB_ECM_EngineSpeed"])
        print(brand.brand)  # "mercedes"

        # With value conversion
        result = t.to_vss("TESLA_DI_vehicleSpeed", brand="tesla", value=60)
        print(f"{result.target_value} {result.target_unit}")  # "96.56 km/h"
    """

    def __init__(self) -> None:
        self._mapper = SignalMapper()
        self._detector = BrandDetector()

    # ── Translation ──

    def to_vss(self, oem_signal: str, brand: str,
               value: float | None = None) -> TranslationResult:
        """Translate an OEM signal to COVESA VSS.

        Args:
            oem_signal: OEM-proprietary signal name (e.g., "MB_ESP_VehicleSpeed").
            brand: Brand name or alias (e.g., "mercedes", "mb", "bmw").
            value: Optional numeric value to convert to VSS units.

        Returns:
            TranslationResult with the VSS path, converted value, and metadata.

        Raises:
            UnknownBrandError: If the brand is not registered.
            SignalNotFoundError: If no mapping exists for this OEM signal.

        Example::

            result = translator.to_vss("TESLA_TPMS_pressFL", "tesla", value=35)
            # result.target_signal = "Vehicle.Chassis.Axle.Row1.Wheel.Left.Tire.Pressure"
            # result.target_value  = 241.3 (converted from 35 psi to kPa)
        """
        return self._mapper.oem_to_vss(oem_signal, brand, value)

    def from_vss(self, vss_path: str, brand: str,
                 value: float | None = None) -> TranslationResult:
        """Translate a COVESA VSS path to an OEM signal.

        Args:
            vss_path: VSS standard path (e.g., "Vehicle.Speed").
            brand: Target brand name or alias.
            value: Optional VSS value to convert to OEM units.

        Returns:
            TranslationResult with the OEM signal name and converted value.

        Raises:
            UnknownBrandError: If the brand is not registered.
            SignalNotFoundError: If no mapping exists for this VSS path.
        """
        return self._mapper.vss_to_oem(vss_path, brand, value)

    def cross_brand(self, oem_signal: str, source_brand: str,
                    target_brand: str, value: float | None = None) -> TranslationResult:
        """Translate an OEM signal from one brand to another.

        Uses VSS as the intermediate standard:
        source OEM → VSS → target OEM

        Args:
            oem_signal: Source OEM signal name.
            source_brand: Source brand name or alias.
            target_brand: Target brand name or alias.
            value: Optional value (in source OEM units) to convert.

        Returns:
            TranslationResult with the target OEM signal and converted value.

        Example::

            # Mercedes tire pressure (bar) → Tesla tire pressure (psi)
            result = translator.cross_brand(
                "MB_TPM_PressureFL", "mercedes", "tesla", value=2.4
            )
            # result.target_signal = "TESLA_TPMS_pressFL"
            # result.target_value  ≈ 34.8 psi
        """
        return self._mapper.cross_brand(oem_signal, source_brand, target_brand, value)

    def batch_to_vss(self, signals: dict[str, float | None],
                     brand: str) -> dict[str, TranslationResult]:
        """Translate a batch of OEM signals to VSS.

        Args:
            signals: Dict of {oem_signal_name: value_or_None}.
            brand: Brand name or alias.

        Returns:
            Dict of {oem_signal_name: TranslationResult}.
            Signals that can't be translated are omitted.
        """
        results: dict[str, TranslationResult] = {}
        for signal, value in signals.items():
            try:
                results[signal] = self.to_vss(signal, brand, value)
            except (SignalNotFoundError, UnknownBrandError):
                continue
        return results

    def batch_from_vss(self, signals: dict[str, float | None],
                       brand: str) -> dict[str, TranslationResult]:
        """Translate a batch of VSS paths to OEM signals.

        Args:
            signals: Dict of {vss_path: value_or_None}.
            brand: Target brand name or alias.

        Returns:
            Dict of {vss_path: TranslationResult}.
            Signals that can't be translated are omitted.
        """
        results: dict[str, TranslationResult] = {}
        for signal, value in signals.items():
            try:
                results[signal] = self.from_vss(signal, brand, value)
            except (SignalNotFoundError, UnknownBrandError):
                continue
        return results

    # ── Detection ──

    def detect_brand(self, signals: list[str] | dict[str, object]) -> BrandDetectionResult | None:
        """Auto-detect the vehicle brand from signal names.

        Args:
            signals: A list of signal name strings, or a dict where keys are signal names.

        Returns:
            BrandDetectionResult with the most likely brand, or None if undetectable.

        Example::

            result = translator.detect_brand(["MB_ESP_VehicleSpeed", "MB_ECM_EngineSpeed"])
            print(result.brand)       # "mercedes"
            print(result.confidence)  # 1.0
        """
        return self._detector.detect_best(signals)

    def detect_all_brands(self, signals: list[str] | dict[str, object]) -> list[BrandDetectionResult]:
        """Detect all possible brands with confidence scores.

        Returns:
            Sorted list of BrandDetectionResult (highest confidence first).
        """
        return self._detector.detect(signals)

    # ── Search & Discovery ──

    def search(self, query: str, brand: str | None = None,
               threshold: float = 0.4, limit: int = 10) -> list[TranslationResult]:
        """Fuzzy search for signals by keyword.

        Searches OEM signal names, VSS paths, and descriptions.

        Args:
            query: Search keyword or partial signal name.
            brand: Optional brand to restrict search.
            threshold: Minimum similarity (0-1). Lower = more results.
            limit: Maximum results.

        Returns:
            List of TranslationResult sorted by relevance.
        """
        return self._mapper.fuzzy_search(query, brand, threshold, limit)

    def search_vss(self, query: str) -> list[VSSSignal]:
        """Search the VSS signal catalog.

        Args:
            query: Keyword to search in VSS paths and descriptions.

        Returns:
            List of matching VSSSignal objects.
        """
        return search_signals(query)

    # ── Introspection ──

    def list_brands(self) -> list[str]:
        """List all supported brands."""
        return list_brands()

    def list_mappings(self, brand: str) -> list[SignalMapping]:
        """List all signal mappings for a brand.

        Args:
            brand: Brand name or alias.

        Returns:
            List of SignalMapping objects.
        """
        return get_brand_mappings(resolve_brand(brand))

    def get_vss_signal(self, path: str) -> VSSSignal | None:
        """Look up a VSS signal definition.

        Args:
            path: Full VSS path (e.g., "Vehicle.Speed").

        Returns:
            VSSSignal or None if not found.
        """
        return get_signal(path)

    def coverage(self, brand: str) -> dict[str, int]:
        """Get signal mapping coverage for a brand.

        Returns:
            Dict with 'mapped', 'total_vss', and 'coverage_pct'.
        """
        return self._mapper.get_brand_coverage(brand)
