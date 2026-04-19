"""Tests for OEM signal mappings."""

from vss_translate.mappings import get_brand_mappings, list_brands, resolve_brand


def test_all_brands_registered():
    brands = list_brands()
    assert "mercedes" in brands
    assert "bmw" in brands
    assert "volkswagen" in brands
    assert "tesla" in brands
    assert "toyota" in brands
    assert "hyundai" in brands
    assert "obd2" in brands


def test_resolve_aliases():
    assert resolve_brand("mb") == "mercedes"
    assert resolve_brand("mercedes-benz") == "mercedes"
    assert resolve_brand("vw") == "volkswagen"
    assert resolve_brand("audi") == "volkswagen"
    assert resolve_brand("kia") == "hyundai"
    assert resolve_brand("genesis") == "hyundai"
    assert resolve_brand("lexus") == "toyota"
    assert resolve_brand("tsla") == "tesla"
    assert resolve_brand("obd") == "obd2"


def test_mercedes_mappings_not_empty():
    mappings = get_brand_mappings("mercedes")
    assert len(mappings) > 40


def test_bmw_mappings_not_empty():
    assert len(get_brand_mappings("bmw")) > 20


def test_all_mappings_have_vss_path():
    for brand in list_brands():
        for m in get_brand_mappings(brand):
            assert m.vss_path.startswith("Vehicle."), \
                f"Mapping {m.oem_signal} ({brand}) has invalid VSS path: {m.vss_path}"


def test_all_mappings_have_brand():
    for brand in list_brands():
        for m in get_brand_mappings(brand):
            assert m.brand == brand, \
                f"Mapping {m.oem_signal} has brand={m.brand}, expected {brand}"


def test_all_mappings_have_oem_signal():
    for brand in list_brands():
        for m in get_brand_mappings(brand):
            assert m.oem_signal, f"Mapping for {m.vss_path} ({brand}) has empty oem_signal"


def test_no_duplicate_oem_signals_per_brand():
    for brand in list_brands():
        signals = [m.oem_signal.lower() for m in get_brand_mappings(brand)]
        assert len(signals) == len(set(signals)), \
            f"Brand '{brand}' has duplicate OEM signals"


def test_conversion_factor_positive():
    for brand in list_brands():
        for m in get_brand_mappings(brand):
            assert m.conversion_factor > 0, \
                f"Mapping {m.oem_signal} ({brand}) has non-positive conversion_factor"
