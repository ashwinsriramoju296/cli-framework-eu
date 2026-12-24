import pytest
from upgrade import secure_prompt, min_length_validator


def test_secure_prompt_accepts_valid():
    inputs = iter(["secret123"])
    v = secure_prompt("Pw", validator=min_length_validator(8), input_func=lambda _: next(inputs))
    assert v == "secret123"


def test_secure_prompt_retries_then_succeeds():
    inputs = iter(["short", "longenough"])
    v = secure_prompt("Pw", validator=min_length_validator(8), input_func=lambda _: next(inputs))
    assert v == "longenough"


def test_secure_prompt_raises_after_failures():
    inputs = iter(["a", "b", "c"])
    with pytest.raises(ValueError):
        secure_prompt("Pw", validator=min_length_validator(8), input_func=lambda _: next(inputs), max_attempts=3)


def test_min_length_validator():
    v = min_length_validator(5)
    assert v("12345") is True
    assert v("1234") is False


def test_invalid_attempts():
    with pytest.raises(ValueError):
        secure_prompt("Pw", max_attempts=0, input_func=lambda _: "x")
