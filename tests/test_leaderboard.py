from datetime import date, timedelta
from sqlalchemy import select
from app.models import Guess, Puzzle, User
from helpers import login_as

def test_most_wins_first(client,db,puzzle_today):
    mia=login_as(client,"mia")
    zoe=login_as(client,"zoe")
    client.post("/puzzle/today/guess",json={"city":"Lima"},headers=mia)
    client.post("/puzzle/today/guess",json={"city":"Lima"},headers=zoe)
    old=Puzzle(day=date.today()-timedelta(days=1), city_id=puzzle_today.id, clues={})
    db.add(old)
    db.commit()
    zoe_row=db.scalar(select(User).where(User.username=="zoe"))
    db.add(Guess(puzzle_id=old.id, city_id=puzzle_today.id, user_id=zoe_row.id, distance_km=0, direction="N"))
    db.commit()
    assert client.get("/leaderboard").json()==[{"username":"zoe","wins":2},{"username":"mia","wins":1}]

def test_only_winners(client,db,puzzle_today):
    mia=login_as(client,"mia")
    zoe=login_as(client, "zoe")
    client.post("/puzzle/today/guess",json={"city":"Lima"},headers=mia)
    client.post("/puzzle/today/guess",json={"city":"Toronto"},headers=zoe)
    response=client.get("/leaderboard")
    assert response.status_code==200
    assert response.json()==[{"username":"mia","wins":1}]

def test_same_puzzle_counts_once(client,db,puzzle_today):
    mia=login_as(client,"mia")
    client.post("/puzzle/today/guess",json={"city":"Lima"},headers=mia)
    client.post("/puzzle/today/guess",json={"city":"Lima"},headers=mia)
    assert client.get("/leaderboard").json()==[{"username":"mia","wins":1}]
