"""Data models for vss-translate."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable


class SignalType(Enum):
    """Type of vehicle signal."""
    SENSOR = "sensor"
    ACTUATOR = "actuator"
    ATTRIBUTE = "attribute"


class DataType(Enum):
    """Data type of a signal value."""
    FLOAT = "float"
    INT = "int"
    BOOL = "bool"
    STRING = "string"
    INT_ARRAY = "int[]"
    FLOAT_ARRAY = "float[]"


@dataclass(frozen=True)
class VSSSignal:
    """A signal defined in the COVESA VSS standard."""
    path: str               # e.g., "Vehicle.Speed"
    description: str = ""
    unit: str = ""          # e.g., "km/h"
    data_type: DataType = DataType.FLOAT
    signal_type: SignalType = SignalType.SENSOR
    min_value: float | None = None
    max_value: float | None = None

    @property
    def branch(self) -> str:
        """Top-level branch, e.g., 'Powertrain' from 'Vehicle.Powertrain.Speed'."""
        parts = self.path.split(".")
        return parts[1] if len(parts) > 1 else ""

    @property
    def leaf(self) -> str:
        """Leaf name, e.g., 'Speed' from 'Vehicle.Speed'."""
        return self.path.rsplit(".", 1)[-1]


@dataclass(frozen=True)
class OEMSignal:
    """A proprietary OEM signal."""
    name: str               # e.g., "MB_ESP_VehicleSpeed"
    brand: str              # e.g., "mercedes"
    description: str = ""
    unit: str = ""
    can_id: int | None = None
    can_start_bit: int | None = None
    can_bit_length: int | None = None


@dataclass(frozen=True)
class SignalMapping:
    """Maps an OEM signal to a VSS signal."""
    vss_path: str
    oem_signal: str
    brand: str
    vss_unit: str = ""
    oem_unit: str = ""
    conversion_factor: float = 1.0
    conversion_offset: float = 0.0
    description: str = ""
    can_id: int | None = None
    can_start_bit: int | None = None
    can_bit_length: int | None = None
    bidirectional: bool = True

    def convert_to_vss(self, value: float) -> float:
        """Convert OEM value to VSS standard unit."""
        return value * self.conversion_factor + self.conversion_offset

    def convert_from_vss(self, value: float) -> float:
        """Convert VSS value to OEM unit."""
        if self.conversion_factor == 0:
            raise ValueError("Cannot reverse conversion with factor=0")
        return (value - self.conversion_offset) / self.conversion_factor


@dataclass
class TranslationResult:
    """Result of a signal translation."""
    source_signal: str
    target_signal: str
    source_brand: str | None = None
    target_brand: str | None = None
    vss_path: str = ""
    source_value: float | None = None
    target_value: float | None = None
    source_unit: str = ""
    target_unit: str = ""
    confidence: float = 1.0
    mapping: SignalMapping | None = None

    @property
    def is_exact(self) -> bool:
        return self.confidence >= 1.0


@dataclass
class BrandDetectionResult:
    """Result of brand auto-detection."""
    brand: str
    confidence: float
    matched_signals: int
    total_signals: int
    details: dict[str, Any] = field(default_factory=dict)
