from datetime import date

from kintai_calc.holiday import is_holiday


def test_weekday_is_not_holiday():
    assert is_holiday(date(2026, 12, 18), set()) is False


def test_saturday_is_holiday():
    assert is_holiday(date(2026, 12, 19), set()) is True


def test_company_holiday():
    assert is_holiday(date(2026, 12, 29), {date(2026, 12, 29)}) is True
