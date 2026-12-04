"""Compatibility exports for earlier packages that imported the root core module."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_CORE_PATH = Path(__file__).resolve().parent / "skill" / "bali-reset" / "scripts" / "core.py"
_spec = spec_from_file_location("_bali_reset_core", _CORE_PATH)
if _spec is None or _spec.loader is None:
    raise ImportError(f"Cannot load Bali Reset core from {_CORE_PATH}")
_core = module_from_spec(_spec)
_spec.loader.exec_module(_core)
__all__ = [name for name in vars(_core) if not name.startswith("_")]
globals().update({name: getattr(_core, name) for name in __all__})
