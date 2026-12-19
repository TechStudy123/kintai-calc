"""有給休暇の残りの日数を計算する。"""


def remaining_leave_days(granted_days: int, used_days: list[int]) -> int:
    """付与された日数から、使った日数の合計を引いた残りを返す。"""
    return granted_days - sum(used_days)
