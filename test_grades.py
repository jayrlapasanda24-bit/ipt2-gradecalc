# test_grades.py – ACTIVITY 2 STARTER
# Goal: at least 8 tests, use @pytest.mark.parametrize at least once,
#       and reach at least 90% coverage of grades.py.
#
# Run:   python -m pytest -v
#        python -m pytest --cov=grades --cov-report=term-missing
import pytest

from grades import compute_final_grade, remark


# ---------------------------------------------------------------------
# EXAMPLE (keep it – it counts as 1 of your 8 tests)
# Arrange – Act – Assert, like Slide 17.
# ---------------------------------------------------------------------
def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90             # Arrange
    result = compute_final_grade(prelim, midterm, finals)   # Act
    assert result == pytest.approx(85.5)             # Assert: 24 + 25.5 + 36
    # Tip: use pytest.approx() when comparing decimals (floats).


@pytest.mark.parametrize(
    ("prelim", "midterm", "finals", "expected"),
    [
        (90, 80, 70, 79.0),
        (100, 0, 0, 30.0),
        (0, 100, 0, 30.0),
        (0, 0, 100, 40.0),
        (80, 85, 90, 85.5),
    ],
)
def test_weighted_grade_for_normal_scores(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


@pytest.mark.parametrize(("scores", "expected"), [((0, 0, 0), 0), ((100, 100, 100), 100)])
def test_grade_at_score_limits(scores, expected):
    assert compute_final_grade(*scores) == expected


@pytest.mark.parametrize(
    ("final_grade", "expected"),
    [
        (0, "FAILED"),
        (74.99, "FAILED"),
        (75, "PASSED"),
        (75.01, "PASSED"),
        (100, "PASSED"),
    ],
)
def test_remark_at_passing_boundary(final_grade, expected):
    assert remark(final_grade) == expected


@pytest.mark.parametrize(
    ("prelim", "midterm", "finals"),
    [
        (-1, 50, 50),
        (101, 50, 50),
        (50, -1, 50),
        (50, 101, 50),
        (50, 50, -1),
        (50, 50, 101),
    ],
)
def test_out_of_range_score_raises_value_error(prelim, midterm, finals):
    with pytest.raises(ValueError, match="Scores must be 0-100"):
        compute_final_grade(prelim, midterm, finals)


def test_grade_is_rounded_to_two_decimal_places():
    assert compute_final_grade(1.01, 1.02, 1.03) == pytest.approx(1.02)
 
# ---------------------------------------------------------------------
# Integration tests for final grade and passing remark
# ---------------------------------------------------------------------
@pytest.mark.parametrize(
    ("prelim", "midterm", "finals", "expected_grade", "expected_remark"),
    [
        (74, 75, 75, 74.70, "FAILED"),
        (74, 76, 75, 75.00, "PASSED"),
        (76, 75, 75, 75.30, "PASSED"),
    ],
)
def test_final_grade_and_remark(
    prelim, midterm, finals, expected_grade, expected_remark
):
    final_grade = compute_final_grade(prelim, midterm, finals)
    assert final_grade == pytest.approx(expected_grade)
    assert remark(final_grade) == expected_remark
