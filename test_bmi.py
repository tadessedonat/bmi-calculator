import pytest
from hypothesis import given
from hypothesis import strategies as st

from bmi import (
    History,
    InvalidNumberError,
    Measurement,
    MeasurementRangeError,
    NonPositiveError,
    Record,
    calculate_bmi,
    get_bmi_category,
    parse_number,
)

# BMI calculation tests

@pytest.mark.parametrize(
    ("weight", "height", "expected"),
    [
        (70, 1.75, 22.86),
        (90, 2.00, 22.50),
        (50, 1.60, 19.53),
    ],
)
def test_calculate_bmi(
    weight: float, height: float, expected: float
) -> None:
    assert round(calculate_bmi(weight, height), 2) == expected


# BMI category tests

@pytest.mark.parametrize(
    ("bmi", "expected"),
    [
        (16.0, "Underweight"),
        (18.4, "Underweight"),
        (18.5, "Normal weight"),
        (24.9, "Normal weight"),
        (25.0, "Overweight"),
        (30.0, "Obese"),
    ],
)
def test_bmi_category(bmi: float, expected: str) -> None:
    assert get_bmi_category(bmi) == expected


# Input validation tests

def test_invalid_number() -> None:
    with pytest.raises(InvalidNumberError):
        parse_number("hello", "weight")


def test_zero_number() -> None:
    with pytest.raises(NonPositiveError):
        parse_number("0", "weight")


def test_negative_number() -> None:
    with pytest.raises(NonPositiveError):
        parse_number("-5", "weight")


# Measurement tests

def test_measurement() -> None:
    measurement = Measurement(70, 1.75)
    assert round(measurement.bmi, 2) == 22.86
    assert measurement.category == "Normal weight"


def test_invalid_weight_range() -> None:
    with pytest.raises(MeasurementRangeError):
        Measurement(1, 1.75)


def test_invalid_height_range() -> None:
    with pytest.raises(MeasurementRangeError):
        Measurement(70, 3.0)


# History tests

def test_history() -> None:
    history = History()
    record = Record("2026-12-20", 22.86, "Normal weight")

    history.add(record)

    assert len(history) == 1
    assert history[0] == record


def test_empty_history() -> None:
    history = History()
    assert len(history) == 0
    assert list(history) == []


# Hypothesis property-based test

@given(
    weight=st.floats(
        min_value=2,
        max_value=500,
        allow_nan=False,
        allow_infinity=False,
    ),
    height=st.floats(
        min_value=0.5,
        max_value=2.5,
        allow_nan=False,
        allow_infinity=False,
    ),
)
def test_bmi_is_always_positive(
    weight: float, height: float
) -> None:
    bmi = calculate_bmi(weight, height)
    assert bmi > 0