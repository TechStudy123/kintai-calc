from kintai_calc.overtime import calc_night_minutes


def test_22時ちょうどから1時間():
    assert calc_night_minutes("22:00", "23:00", 0) == 60


def test_日をまたぐ():
    assert calc_night_minutes("21:00", "01:00", 0) == 180


def test_深夜にかからない():
    assert calc_night_minutes("09:00", "18:00", 60) == 0
