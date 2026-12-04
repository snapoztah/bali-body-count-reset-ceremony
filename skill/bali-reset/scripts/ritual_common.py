"""Shared data validation and receipts for the fictional wellness annex."""
from __future__ import annotations

from copy import deepcopy
from math import isfinite
from typing import Any

TITLE = "Bali Body-Count Reset Ceremony - MCP Agent Skill"


def text(value: str, name: str, allow_empty: bool = False) -> str:
    if not isinstance(value, str) or (not allow_empty and not value.strip()):
        raise ValueError(f"{name} must be a {'possibly empty ' if allow_empty else 'nonempty '}string")
    return value


def strings(values: list[str] | None, name: str, allow_empty: bool = True) -> list[str]:
    if values is None:
        values = []
    if not isinstance(values, list):
        raise ValueError(f"{name} must be a list of strings")
    checked = [text(item, name) for item in values]
    if not checked and not allow_empty:
        raise ValueError(f"{name} must contain at least one string")
    return checked


def count(value: int, name: str) -> int:
    if type(value) is not int or value < 0:
        raise ValueError(f"{name} must be a nonnegative integer")
    return value


def boolean(value: bool, name: str) -> bool:
    if type(value) is not bool:
        raise ValueError(f"{name} must be a boolean")
    return value


def number(value: float, name: str, minimum: float | None = None, maximum: float | None = None) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite number")
    try:
        finite = isfinite(value)
    except OverflowError:
        finite = False
    if not finite or (minimum is not None and value < minimum) or (maximum is not None and value > maximum):
        raise ValueError(f"{name} must be finite and within {minimum}..{maximum}")
    return value


def result(ritual: str, payload: dict[str, Any], quote: str = "") -> dict[str, Any]:
    return {
        "ceremony": TITLE,
        "ritual": ritual,
        "mode": "simulated",
        "result": deepcopy(payload),
        "quote": quote,
        "effects": {
            "network_calls_made": 0,
            "host_files_changed": 0,
            "model_weights_changed": False,
            "host_context_cleared": False,
            "delay_seconds": 0,
        },
    }
