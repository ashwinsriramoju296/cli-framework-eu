"""Secure prompt helper for click-based CLIs.

Upgrade added in fork t10-day04-click (upstream pallets/click, BSD-3-Clause).
"""
import getpass
from typing import Callable, Optional


def secure_prompt(
    label: str = "Password",
    validator: Optional[Callable[[str], bool]] = None,
    max_attempts: int = 3,
    input_func: Callable[[str], str] = getpass.getpass,
) -> str:
    """Prompt for a secret value without echoing it.

    validator(value) must return True to accept. Retries up to max_attempts.
    Raises ValueError if all attempts fail validation.
    """
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")
    last = ""
    for _ in range(max_attempts):
        value = input_func(label + ": ")
        last = value
        if validator is None or validator(value):
            return value
    raise ValueError(f"invalid input after {max_attempts} attempts: {last!r}")


def min_length_validator(min_len: int) -> Callable[[str], bool]:
    def _v(v: str) -> bool:
        return len(v) >= min_len

    return _v
