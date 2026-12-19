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


NIGHT_START_MINUTES = 22 * 60  # 深夜の始まり（22時）
NIGHT_END_MINUTES = 29 * 60  # 深夜の終わり（翌5時）


def calc_night_minutes(start: str, end: str, break_minutes: int) -> int:
    """22時から翌5時までに働いた分（深夜の分）を返す。

    退勤が出勤より前の時刻なら、日をまたいだとみなす。
    休憩は深夜の時間の外でとる前提で、深夜の分からは引かない。
    """
    start_minutes = to_minutes(start)
    end_minutes = to_minutes(end)
    if end_minutes <= start_minutes:
        end_minutes += 24 * 60
    overlap_start = max(start_minutes, NIGHT_START_MINUTES)
    overlap_end = min(end_minutes, NIGHT_END_MINUTES)
    return max(0, overlap_end - overlap_start)
