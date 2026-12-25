from datetime import date
from app.stats import current_streak

TODAY = date(2026,3,10)

def test_three_in_a_row():
    days = {date(2026,3,8), date(2026,3,9), date(2026,3,10)}
    assert current_streak(days, TODAY) == 3

def test_no_wins():
    assert current_streak(set(), TODAY) == 0

def test_not_today():
    days={date(2026,3,8), date(2026,3,9)}
    assert current_streak(days, TODAY) == 2

def test_missed_yesterday():
    days={date(2026,3,7),date(2026,3,8)}
    assert current_streak(days, TODAY)== 0

def test_gap():
    days={date(2026,3,6), date(2026,3,7), date(2026,3,9), date(2026,3,10)}
    assert current_streak(days, TODAY) == 2
    