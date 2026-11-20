import pytest

from grade_pass import has_passed


# Test passing scores
@pytest.mark.parametrize("score", [50, 51, 75, 99, 100])
def test_has_passed_true_for_50_and_above(score):
    assert has_passed(score) is True


# Test failing scores
@pytest.mark.parametrize("score", [0, 1, 25, 48, 49])
def test_has_passed_false_below_50(score):
    assert has_passed(score) is False


# Test boolean return type
@pytest.mark.parametrize("score", [0, 49, 50, 100])
def test_has_passed_returns_bool_type(score):
    assert type(has_passed(score)) is bool


# Test invalid data types
@pytest.mark.parametrize(
    "bad_score",
    [None, "50", 50.0, 49.5, True, False, [50], (50,)],
    ids=["None", "str", "float-whole", "float-frac", "True", "False", "list", "tuple"],
)
def test_has_passed_invalid_type(bad_score):
    with pytest.raises(TypeError):
        has_passed(bad_score)


# Test scores outside of 0 to 100
@pytest.mark.parametrize("bad_score", [-1, 101, -100, 1000])
def test_has_passed_out_of_range(bad_score):
    with pytest.raises(ValueError):
        has_passed(bad_score)
