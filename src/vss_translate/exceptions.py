"""Custom exceptions for vss-translate."""


class VSSTranslateError(Exception):
    """Base exception for vss-translate."""


class UnknownBrandError(VSSTranslateError):
    """Raised when a brand is not recognized."""

    def __init__(self, brand: str, available: list[str] | None = None):
        self.brand = brand
        self.available = available or []
        brands = ", ".join(self.available) if self.available else "none registered"
        super().__init__(f"Unknown brand '{brand}'. Available brands: {brands}")


class SignalNotFoundError(VSSTranslateError):
    """Raised when a signal cannot be found in mappings."""

    def __init__(self, signal: str, brand: str | None = None):
        self.signal = signal
        self.brand = brand
        ctx = f" for brand '{brand}'" if brand else ""
        super().__init__(f"Signal '{signal}' not found{ctx}")


class InvalidVSSPathError(VSSTranslateError):
    """Raised when a VSS path is not valid."""

    def __init__(self, path: str):
        self.path = path
        super().__init__(f"Invalid VSS path: '{path}'. Must start with 'Vehicle.'")


class DBCParseError(VSSTranslateError):
    """Raised when a DBC file cannot be parsed."""

    def __init__(self, path: str, reason: str = ""):
        self.path = path
        detail = f": {reason}" if reason else ""
        super().__init__(f"Failed to parse DBC file '{path}'{detail}")
