"""Signal mapping engine — matches OEM signals to VSS and vice versa."""

from __future__ import annotations

import re
from difflib import SequenceMatcher

from .exceptions import SignalNotFoundError, UnknownBrandError
from .mappings import get_brand_mappings, list_brands, resolve_brand
from .models import SignalMapping, TranslationResult
from .vss import VSS_SIGNALS


class SignalMapper:
    """Maps signals between OEM-proprietary names and COVESA VSS paths."""

    def __init__(self) -> None:
        # Build lookup indices
        self._oem_to_vss: dict[str, dict[str, SignalMapping]] = {}  # brand -> oem_signal -> mapping
        self._vss_to_oem: dict[str, dict[str, SignalMapping]] = {}  # brand -> vss_path -> mapping
        self._reload()

    def _reload(self) -> None:
        """Rebuild internal lookup indices from registered mappings."""
        self._oem_to_vss.clear()
        self._vss_to_oem.clear()
        for brand in list_brands():
            oem_idx: dict[str, SignalMapping] = {}
            vss_idx: dict[str, SignalMapping] = {}
            for m in get_brand_mappings(brand):
                oem_idx[m.oem_signal.lower()] = m
                vss_idx[m.vss_path.lower()] = m
            self._oem_to_vss[brand] = oem_idx
            self._vss_to_oem[brand] = vss_idx

    def oem_to_vss(self, oem_signal: str, brand: str,
                   value: float | None = None) -> TranslationResult:
        """Translate an OEM signal name to a VSS path.

        Args:
            oem_signal: OEM-proprietary signal name.
            brand: Brand name or alias.
            value: Optional signal value to convert units.

        Returns:
            TranslationResult with VSS path and optional converted value.

        Raises:
            UnknownBrandError: If the brand is not registered.
            SignalNotFoundError: If no mapping exists for this OEM signal.
        """
        brand = resolve_brand(brand)
        if brand not in self._oem_to_vss:
            raise UnknownBrandError(brand, list_brands())

        mapping = self._oem_to_vss[brand].get(oem_signal.lower())
        if mapping is None:
            raise SignalNotFoundError(oem_signal, brand)

        target_value = None
        if value is not None:
            target_value = mapping.convert_to_vss(value)

        return TranslationResult(
            source_signal=oem_signal,
            target_signal=mapping.vss_path,
            source_brand=brand,
            vss_path=mapping.vss_path,
            source_value=value,
            target_value=target_value,
            source_unit=mapping.oem_unit,
            target_unit=mapping.vss_unit,
            confidence=1.0,
            mapping=mapping,
        )

    def vss_to_oem(self, vss_path: str, brand: str,
                   value: float | None = None) -> TranslationResult:
        """Translate a VSS path to an OEM signal name.

        Args:
            vss_path: COVESA VSS standard path.
            brand: Target brand name or alias.
            value: Optional VSS value to convert to OEM units.

        Returns:
            TranslationResult with OEM signal name and optional converted value.

        Raises:
            UnknownBrandError: If the brand is not registered.
            SignalNotFoundError: If no mapping exists for this VSS path.
        """
        brand = resolve_brand(brand)
        if brand not in self._vss_to_oem:
            raise UnknownBrandError(brand, list_brands())

        mapping = self._vss_to_oem[brand].get(vss_path.lower())
        if mapping is None:
            raise SignalNotFoundError(vss_path, brand)

        target_value = None
        if value is not None:
            target_value = mapping.convert_from_vss(value)

        return TranslationResult(
            source_signal=vss_path,
            target_signal=mapping.oem_signal,
            target_brand=brand,
            vss_path=vss_path,
            source_value=value,
            target_value=target_value,
            source_unit=mapping.vss_unit,
            target_unit=mapping.oem_unit,
            confidence=1.0,
            mapping=mapping,
        )

    def cross_brand(self, oem_signal: str, source_brand: str,
                    target_brand: str, value: float | None = None) -> TranslationResult:
        """Translate an OEM signal from one brand to another.

        Goes through VSS as the intermediate standard:
        source_brand OEM → VSS → target_brand OEM

        Args:
            oem_signal: Source OEM signal name.
            source_brand: Source brand name.
            target_brand: Target brand name.
            value: Optional value to convert.

        Returns:
            TranslationResult with the target OEM signal and converted value.
        """
        # Step 1: OEM → VSS
        vss_result = self.oem_to_vss(oem_signal, source_brand, value)

        # Step 2: VSS → target OEM
        oem_result = self.vss_to_oem(vss_result.vss_path, target_brand, vss_result.target_value)

        return TranslationResult(
            source_signal=oem_signal,
            target_signal=oem_result.target_signal,
            source_brand=source_brand,
            target_brand=target_brand,
            vss_path=vss_result.vss_path,
            source_value=value,
            target_value=oem_result.target_value,
            source_unit=vss_result.source_unit,
            target_unit=oem_result.target_unit,
            confidence=1.0,
            mapping=oem_result.mapping,
        )

    def fuzzy_search(self, query: str, brand: str | None = None,
                     threshold: float = 0.4, limit: int = 10) -> list[TranslationResult]:
        """Fuzzy-search for signals by keyword.

        Searches both OEM signal names and VSS paths across the specified brand
        (or all brands if not specified).

        Args:
            query: Search keyword or partial signal name.
            brand: Optional brand to search within.
            threshold: Minimum similarity score (0-1).
            limit: Maximum number of results.

        Returns:
            List of TranslationResult sorted by confidence (descending).
        """
        query_lower = query.lower()
        results: list[TranslationResult] = []

        brands_to_search = [resolve_brand(brand)] if brand else list_brands()

        for b in brands_to_search:
            for oem_key, mapping in self._oem_to_vss.get(b, {}).items():
                # Score against OEM signal name
                oem_score = self._similarity(query_lower, oem_key)
                # Score against VSS path
                vss_score = self._similarity(query_lower, mapping.vss_path.lower())
                # Score against description
                desc_score = self._similarity(query_lower, mapping.description.lower())

                best_score = max(oem_score, vss_score, desc_score)

                # Boost exact substring matches
                if query_lower in oem_key or query_lower in mapping.vss_path.lower():
                    best_score = max(best_score, 0.8)

                if best_score >= threshold:
                    results.append(TranslationResult(
                        source_signal=mapping.oem_signal,
                        target_signal=mapping.vss_path,
                        source_brand=b,
                        vss_path=mapping.vss_path,
                        source_unit=mapping.oem_unit,
                        target_unit=mapping.vss_unit,
                        confidence=best_score,
                        mapping=mapping,
                    ))

        results.sort(key=lambda r: r.confidence, reverse=True)
        return results[:limit]

    def get_brand_coverage(self, brand: str) -> dict[str, int]:
        """Get signal coverage stats for a brand.

        Returns:
            Dict with 'mapped' count and 'total_vss' count.
        """
        brand = resolve_brand(brand)
        mapped = len(self._vss_to_oem.get(brand, {}))
        return {
            "brand": brand,
            "mapped": mapped,
            "total_vss": len(VSS_SIGNALS),
            "coverage_pct": round(mapped / len(VSS_SIGNALS) * 100, 1) if VSS_SIGNALS else 0,
        }

    @staticmethod
    def _similarity(a: str, b: str) -> float:
        """Compute string similarity (0-1) using SequenceMatcher."""
        return SequenceMatcher(None, a, b).ratio()
