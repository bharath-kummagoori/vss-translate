"""Brand mapping registry — discovers and loads OEM signal mappings."""

from __future__ import annotations

from ..models import SignalMapping

# Global registry: brand_name -> list of SignalMapping
_BRAND_MAPPINGS: dict[str, list[SignalMapping]] = {}

# Brand aliases (e.g., "mb" -> "mercedes", "vw" -> "volkswagen")
_BRAND_ALIASES: dict[str, str] = {}


def register_brand(brand: str, mappings: list[SignalMapping],
                   aliases: list[str] | None = None) -> None:
    """Register signal mappings for a brand."""
    brand = brand.lower()
    _BRAND_MAPPINGS[brand] = mappings
    if aliases:
        for alias in aliases:
            _BRAND_ALIASES[alias.lower()] = brand


def resolve_brand(name: str) -> str:
    """Resolve a brand name or alias to the canonical brand name."""
    name = name.lower()
    return _BRAND_ALIASES.get(name, name)


def get_brand_mappings(brand: str) -> list[SignalMapping]:
    """Get all signal mappings for a brand."""
    brand = resolve_brand(brand)
    return _BRAND_MAPPINGS.get(brand, [])


def list_brands() -> list[str]:
    """List all registered brand names."""
    return sorted(_BRAND_MAPPINGS.keys())


def get_all_mappings() -> dict[str, list[SignalMapping]]:
    """Get all registered brand mappings."""
    return dict(_BRAND_MAPPINGS)


def get_all_aliases() -> dict[str, str]:
    """Get all registered brand aliases."""
    return dict(_BRAND_ALIASES)
