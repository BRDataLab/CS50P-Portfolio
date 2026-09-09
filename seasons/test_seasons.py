from seasons import calculate_minutes
from datetime import date


def test_one_year():
    assert calculate_minutes(date(2025, 9, 3), date(2026, 9, 3)) == 525600
def test_leap_year():
    assert calculate_minutes(date(2000, 1, 1), date(2001, 1, 1)) == 527040
def test_two_year():
    assert calculate_minutes(date(2024, 1, 1), date(2026, 1, 1)) == 1052640
def test_short_term():
    assert calculate_minutes(date(2026, 1, 10), date(2026, 9, 10)) == 349920
def test_leap_day():
    assert calculate_minutes(date(2024, 2, 28), date(2024, 3, 1)) == 2880

    