"""vss-translate — Translate between OEM vehicle signals and COVESA VSS.

A Babel for car data. Translate proprietary vehicle signal names from any OEM
(Mercedes, BMW, VW, Tesla, Toyota, Hyundai, etc.) to the open COVESA Vehicle
Signal Specification (VSS) standard — and back.

Quick start::

    from vss_translate import SignalTranslator

    t = SignalTranslator()

    # OEM → VSS
    result = t.to_vss("MB_ESP_VehicleSpeed", brand="mercedes")
    print(result.target_signal)  # "Vehicle.Speed"

    # VSS → OEM
    result = t.from_vss("Vehicle.Speed", brand="bmw")
    print(result.target_signal)  # "BMW_DSC_VehicleSpeed"

    # Cross-brand translation
    result = t.cross_brand("MB_ESP_VehicleSpeed", "mercedes", "tesla")
    print(result.target_signal)  # "TESLA_DI_vehicleSpeed"

    # Auto-detect brand from signal names
    detection = t.detect_brand(["MB_ESP_VehicleSpeed", "MB_ECM_EngineSpeed"])
    print(detection.brand)  # "mercedes"
"""

__version__ = "0.2.0"

from .translator import SignalTranslator
from .dbc_parser import DBCParser, DBCSignal, MappingSuggestion
from .models import (
    BrandDetectionResult,
    DataType,
    OEMSignal,
    SignalMapping,
    SignalType,
    TranslationResult,
    VSSSignal,
)
from .exceptions import (
    DBCParseError,
    InvalidVSSPathError,
    SignalNotFoundError,
    UnknownBrandError,
    VSSTranslateError,
)
from .vss import (
    VSS_SIGNALS,
    get_signal,
    list_branches,
    list_signals,
    search_signals,
)

__all__ = [
    # Main API
    "SignalTranslator",
    # DBC Parser
    "DBCParser",
    "DBCSignal",
    "MappingSuggestion",
    # Models
    "BrandDetectionResult",
    "DataType",
    "OEMSignal",
    "SignalMapping",
    "SignalType",
    "TranslationResult",
    "VSSSignal",
    # Exceptions
    "DBCParseError",
    "InvalidVSSPathError",
    "SignalNotFoundError",
    "UnknownBrandError",
    "VSSTranslateError",
    # VSS catalog
    "VSS_SIGNALS",
    "get_signal",
    "list_branches",
    "list_signals",
    "search_signals",
]
