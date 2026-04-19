"""Brand auto-detection from signal names or data patterns."""

from __future__ import annotations

import re
from collections import Counter

from .mappings import get_all_aliases, get_brand_mappings, list_brands, resolve_brand
from .models import BrandDetectionResult


# Common OEM signal name prefixes
_BRAND_PREFIXES: dict[str, list[str]] = {
    "mercedes": ["MB_", "MB.", "MERC_", "DAIMLER_"],
    "bmw": ["BMW_", "BMW.", "MINI_"],
    "volkswagen": ["VW_", "VW.", "AUDI_", "SKODA_", "SEAT_", "CUPRA_"],
    "tesla": ["TESLA_", "TSLA_"],
    "toyota": ["TOYOTA_", "LEXUS_", "TYT_"],
    "hyundai": ["HKG_", "HYUNDAI_", "KIA_", "GENESIS_"],
    "obd2": ["OBD2_", "OBD_", "PID_"],
}

# CAN module name patterns typical of each brand
_BRAND_MODULES: dict[str, list[str]] = {
    "mercedes": ["ESP", "ECM", "SAM", "EPS", "TCM", "IC", "SRS", "HV", "HVAC", "TPM"],
    "bmw": ["DSC", "DME", "FRM", "CAS", "EGS", "SAS", "KOMBI", "IHKA", "RDC", "SME"],
    "volkswagen": ["Motor", "Getriebe", "Kombi", "EPS", "ESP", "Licht", "Blinker", "ZV", "RDK", "BMS"],
    "tesla": ["DI", "BMS", "BCM", "EPAS", "AP", "CC", "HVAC", "UI", "TPMS"],
    "toyota": ["VSC", "ECM", "ECT", "EPS", "BCM", "METER", "HV", "TPWS"],
    "hyundai": ["ESC", "EMS", "MDPS", "BCM", "CLU", "TCU", "SCC", "BMS", "TPMS"],
}


class BrandDetector:
    """Detect vehicle brand from a set of signal names."""

    def detect(self, signals: list[str] | dict[str, object]) -> list[BrandDetectionResult]:
        """Detect brand from signal names.

        Args:
            signals: Either a list of signal name strings,
                     or a dict where keys are signal names.

        Returns:
            List of BrandDetectionResult sorted by confidence (highest first).
        """
        if isinstance(signals, dict):
            signal_names = list(signals.keys())
        else:
            signal_names = list(signals)

        if not signal_names:
            return []

        scores: Counter[str] = Counter()
        match_counts: Counter[str] = Counter()
        total = len(signal_names)

        for name in signal_names:
            name_upper = name.upper()

            # Strategy 1: Prefix matching (strongest signal)
            for brand, prefixes in _BRAND_PREFIXES.items():
                for prefix in prefixes:
                    if name_upper.startswith(prefix.upper()):
                        scores[brand] += 3
                        match_counts[brand] += 1
                        break

            # Strategy 2: Module name matching (medium signal)
            # Extract the module part — typically the second segment
            parts = re.split(r'[_.]', name)
            if len(parts) >= 2:
                module = parts[1].upper() if len(parts) > 2 else parts[0].upper()
                for brand, modules in _BRAND_MODULES.items():
                    if module in [m.upper() for m in modules]:
                        scores[brand] += 1

            # Strategy 3: Direct mapping match (strongest confirmation)
            name_lower = name.lower()
            for brand in list_brands():
                for mapping in get_brand_mappings(brand):
                    if mapping.oem_signal.lower() == name_lower:
                        scores[brand] += 5
                        match_counts[brand] += 1
                        break

        if not scores:
            return []

        max_score = max(scores.values())
        results: list[BrandDetectionResult] = []

        for brand, score in scores.most_common():
            confidence = min(score / (total * 3), 1.0)  # Normalize
            if confidence < 0.05:
                continue
            results.append(BrandDetectionResult(
                brand=brand,
                confidence=round(confidence, 3),
                matched_signals=match_counts[brand],
                total_signals=total,
                details={"raw_score": score},
            ))

        return results

    def detect_best(self, signals: list[str] | dict[str, object]) -> BrandDetectionResult | None:
        """Detect the most likely brand.

        Returns:
            The highest-confidence BrandDetectionResult, or None if no match.
        """
        results = self.detect(signals)
        return results[0] if results else None
