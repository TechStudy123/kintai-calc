"""勤務の記録から、働いた時間と残業の時間を計算する。"""

WORK_LIMIT_MINUTES = 8 * 60  # 1日の所定の上限（8時間）


def to_minutes(time_text: str) -> int:
    """"22:30" のような時刻の文字列を、0時からの分に直す。"""
    hours, minutes = time_text.split(":")
    return int(hours) * 60 + int(minutes)


def worked_minutes(start: str, end: str, break_minutes: int) -> int:
    """出勤と退勤の時刻と休憩の分から、働いた分を返す。"""
    return to_minutes(end) - to_minutes(start) - break_minutes


def overtime_minutes(start: str, end: str, break_minutes: int) -> int:
    """8時間を超えた分（残業の分）を返す。"""
    return max(0, worked_minutes(start, end, break_minutes) - WORK_LIMIT_MINUTES)
