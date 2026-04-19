"""OEM signal mappings — auto-registers all brands on import."""

from ._registry import (
    get_all_aliases,
    get_all_mappings,
    get_brand_mappings,
    list_brands,
    register_brand,
    resolve_brand,
)

# Import each brand module to trigger registration via register_brand()
from . import bmw  # noqa: F401
from . import hyundai  # noqa: F401
from . import mercedes  # noqa: F401
from . import obd2  # noqa: F401
from . import tesla  # noqa: F401
from . import toyota  # noqa: F401
from . import volkswagen  # noqa: F401

__all__ = [
    "get_all_aliases",
    "get_all_mappings",
    "get_brand_mappings",
    "list_brands",
    "register_brand",
    "resolve_brand",
]
