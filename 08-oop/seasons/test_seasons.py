from datetime import date

from seasons import calculate_minutes, format_minutes


def test_calculate_minutes():
    assert calculate_minutes(date(1999, 1, 1), date(2000, 1, 1)) == 525600
    assert calculate_minutes(date(2001, 1, 1), date(2003, 1, 1)) == 1051200
    assert calculate_minutes(date(1995, 1, 1), date(2000, 1, 1)) == 2629440


def test_format_minutes():
    assert format_minutes(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert format_minutes(1051200) == "One million, fifty-one thousand, two hundred minutes"
