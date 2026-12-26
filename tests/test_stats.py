from datetime import date
from app.stats import current_streak
from helpers import login_as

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

def test_win_counts(client,puzzle_today):
    mia=login_as(client,"mia")
    client.post("/puzzle/today/guess",json={"city":"Lima"},headers=mia)
    response=client.get("/me/stats",headers=mia)
    assert response.status_code==200
    assert response.json()=={"wins":1,"streak":1}

def test_wrong_is_not_win(client,puzzle_today):
    mia=login_as(client,"mia")
    client.post("/puzzle/today/guess",json={"city":"Toronto"},headers=mia)
    response=client.get("/me/stats",headers=mia)
    assert response.status_code==200
    assert response.json()=={"wins":0,"streak":0}

def test_other_players_win_not_mine(client, puzzle_today):
    mia=login_as(client,"mia")
    bob=login_as(client,"bob")
    client.post("/puzzle/today/guess",json={"city":"Lima"},headers=mia)
    response=client.get("/me/stats",headers=bob)
    assert response.status_code==200
    assert response.json()=={"wins":0,"streak":0}

def test_stats_need_login(client):
    response=client.get("/me/stats")
    assert response.status_code==401

