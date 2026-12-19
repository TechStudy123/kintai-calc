from kintai_calc.leave import remaining_leave_days


def test_no_leave_used():
    assert remaining_leave_days(10, []) == 10


def test_some_leave_used():
    assert remaining_leave_days(10, [1, 2]) == 7


def test_all_leave_used():
    assert remaining_leave_days(10, [5, 5]) == 0
