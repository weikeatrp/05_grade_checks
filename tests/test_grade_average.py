"""Unit tests for grade_average.calculate_average (Requirements 2.x and 3.1)."""
import pytest

from grade_average import calculate_average


# Test valid marks
@pytest.mark.parametrize(
    "mark_one, mark_two, expected",
    [
        (0, 0, 0),         # lower boundary, both marks
        (100, 100, 100),   # upper boundary, both marks
        (0, 100, 50),      # opposite boundaries
        (100, 0, 50),      # argument order must not matter
        (60, 80, 70),      # typical mid-range, whole-number result
        (1, 1, 1),         # just above lower boundary
        (99, 99, 99),      # just below upper boundary
    ],
)
def test_average_valid_marks_whole_result(mark_one, mark_two, expected):
    assert calculate_average(mark_one, mark_two) == expected
#test

# Test fractional averages
@pytest.mark.parametrize(
    "mark_one, mark_two, expected",
    [
        (50, 51, 50.5),    # example given in the specification
        (0, 1, 0.5),       # lowest possible fractional average
        (99, 100, 99.5),   # highest possible fractional average
        (1, 2, 1.5),
    ],
)
def test_average_keeps_fractional_part(mark_one, mark_two, expected):
    assert calculate_average(mark_one, mark_two) == expected


# Test invalid data types
@pytest.mark.parametrize(
    "bad_value",
    [None, "50", 50.0, 50.5, True, False, [50], (50,)],
    ids=["None", "str", "float-whole", "float-frac", "True", "False", "list", "tuple"],
)
def test_average_invalid_type_first_argument(bad_value):
    with pytest.raises(TypeError):
        calculate_average(bad_value, 50)


@pytest.mark.parametrize(
    "bad_value",
    [None, "50", 50.0, 50.5, True, False, [50], (50,)],
    ids=["None", "str", "float-whole", "float-frac", "True", "False", "list", "tuple"],
)
def test_average_invalid_type_second_argument(bad_value):
    with pytest.raises(TypeError):
        calculate_average(50, bad_value)


# Test marks outside of 0 to 100
@pytest.mark.parametrize("bad_mark", [-1, 101, -100, 1000])
def test_average_out_of_range_first_argument(bad_mark):
    with pytest.raises(ValueError):
        calculate_average(bad_mark, 50)


@pytest.mark.parametrize("bad_mark", [-1, 101, -100, 1000])
def test_average_out_of_range_second_argument(bad_mark):
    with pytest.raises(ValueError):
        calculate_average(50, bad_mark)


def test_average_both_arguments_out_of_range():
    with pytest.raises(ValueError):
        calculate_average(-1, 101)
