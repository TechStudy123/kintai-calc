from kintai_calc.overtime import overtime_minutes, to_minutes, worked_minutes


def test_to_minutes():
    assert to_minutes("09:30") == 570


def test_worked_minutes():
    assert worked_minutes("09:00", "18:00", 60) == 480


def test_no_overtime():
    assert overtime_minutes("09:00", "18:00", 60) == 0


def test_overtime():
    assert overtime_minutes("09:00", "20:00", 60) == 120


def test_早く来た分も残業になる():
    assert overtime_minutes("08:00", "18:00", 60) == 30
