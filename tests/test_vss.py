"""Tests for VSS signal catalog."""

from vss_translate.vss import (
    VSS_SIGNALS,
    get_signal,
    list_branches,
    list_signals,
    search_signals,
)


def test_signal_count():
    assert len(VSS_SIGNALS) > 100


def test_get_signal():
    signal = get_signal("Vehicle.Speed")
    assert signal is not None
    assert signal.unit == "km/h"
    assert signal.path == "Vehicle.Speed"


def test_get_signal_not_found():
    assert get_signal("Vehicle.DoesNotExist") is None


def test_search_signals():
    results = search_signals("tire")
    assert len(results) > 0
    assert all("Tire" in s.path or "tire" in s.description for s in results)


def test_search_case_insensitive():
    upper = search_signals("SPEED")
    lower = search_signals("speed")
    assert len(upper) == len(lower)


def test_list_branches():
    branches = list_branches()
    assert "Powertrain" in branches
    assert "Chassis" in branches
    assert "Body" in branches
    assert "Cabin" in branches
    assert "ADAS" in branches
    assert "Exterior" in branches


def test_list_signals_all():
    all_signals = list_signals()
    assert len(all_signals) == len(VSS_SIGNALS)


def test_list_signals_by_branch():
    powertrain = list_signals("Powertrain")
    assert len(powertrain) > 0
    assert all(s.branch == "Powertrain" for s in powertrain)


def test_signal_properties():
    signal = get_signal("Vehicle.Powertrain.TractionBattery.StateOfCharge.Current")
    assert signal is not None
    assert signal.unit == "%"
    assert signal.min_value == 0
    assert signal.max_value == 100
    assert signal.branch == "Powertrain"
    assert signal.leaf == "Current"
