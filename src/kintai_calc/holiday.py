"""休日かどうかを判定する。"""

from datetime import date


def is_holiday(day: date, company_holidays: set[date]) -> bool:
    """土曜・日曜、または会社の休日なら True を返す。"""
    return day.weekday() >= 5 or day in company_holidays
