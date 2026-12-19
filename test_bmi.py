import pytest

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


@pytest.mark.parametrize(
    "weight, height, expected",
    [
        (70, 1.75, 22.857142857),
        (50, 1.60, 19.53125),
        (90, 1.80, 27.777777778),
    ],
)
def test_calculate_bmi(
    weight: float,
    height: float,
    expected: float
) -> None:
    assert calculate_bmi(weight, height) == pytest.approx(expected)


@pytest.mark.parametrize(
    "bmi, expected",
    [
        (18.4, "Underweight"),
        (18.5, "Normal weight"),
        (24.9, "Normal weight"),
        (25, "Overweight"),
        (29.9, "Overweight"),
        (30, "Obese"),
    ],
)
def test_bmi_categories(bmi: float, expected: str) -> None:
    assert get_bmi_category(bmi) == expected


def test_invalid_number() -> None:
    with pytest.raises(InvalidNumberError):
        parse_number("abc", "Weight")


def test_zero_number() -> None:
    with pytest.raises(NonPositiveError):
        parse_number("0", "Weight")


def test_negative_number() -> None:
    with pytest.raises(NonPositiveError):
        parse_number("-5", "Weight")


def test_measurement() -> None:
    measurement = Measurement(70, 1.75)
    assert measurement.bmi == pytest.approx(22.857142857)
    assert measurement.category == "Normal weight"


def test_invalid_weight_range() -> None:
    with pytest.raises(MeasurementRangeError):
        Measurement(600, 1.75)


def test_invalid_height_range() -> None:
    with pytest.raises(MeasurementRangeError):
        Measurement(70, 3.0)


def test_history() -> None:
    history = History()
    record = Record("2026-12-20", 22.86, "Normal weight")

    history.add(record)

    assert len(history) == 1
    assert history[0] == record
    assert list(history) == [record]


def test_empty_history() -> None:
    history = History()
    assert len(history) == 0
    assert list(history) == []