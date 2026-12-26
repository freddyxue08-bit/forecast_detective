from pytest import approx
from sqlalchemy import select
from app.models import Guess, Puzzle
from helpers import calls, add_cities
from app.main import get_weather_fetcher, app

def test_health(client):
    response= client.get("/health")
    assert response.status_code==200
    assert response.json() == {"status":"ok"}
    

def test_today_puzzle_is_created(client,db):
    calls.clear()
    add_cities(db)
    response= client.get("/puzzle/today")
    assert response.status_code == 200
    assert "total_rain_mm" in response.json()["clues"]
    assert len(calls)==1

def test_today_puzzle_hides_the_answer(client, puzzle_today):
    response = client.get("/puzzle/today")
    assert response.status_code == 200
    body = response.json()
    assert body["clues"] == {"total_rain_mm": 12.3}
    assert "city_id" not in body
    assert "Lima" not in response.text

def test_first_guess_creates_puzzle(client, db):
    calls.clear()
    add_cities(db)
    response= client.post("/puzzle/today/guess",json={"city":"Lima"})
    assert response.status_code == 201
    assert len(db.scalars(select(Puzzle)).all())==1

def test_wrong_guess(client,puzzle_today):
    response=client.post("/puzzle/today/guess",json={"city":"Toronto"})
    assert response.status_code==201
    body=response.json()
    assert body["city"]=="Toronto"
    assert body["distance_km"]==approx(6203.7,abs=0.1)
    assert body["direction"]=="S"
    assert body["correct"] is False

def test_correct_guess(client, puzzle_today):
    response= client.post("/puzzle/today/guess",json={"city":"Lima"})
    assert response.status_code== 201
    body=response.json()
    assert body["correct"]
    assert body["distance_km"]==0

def test_unknown_city(client, puzzle_today):
    response = client.post("/puzzle/today/guess",json={"city": "Atlantis"})
    assert response.status_code==404
    assert response.json()["detail"]=="Unknown city"

def test_bad_body(client, puzzle_today):
    response= client.post("/puzzle/today/guess",json={"town": "Lima"})
    assert response.status_code== 422

def test_guess_is_saved(client,db,puzzle_today):
    response=client.post("/puzzle/today/guess",json={"city": "Toronto"})
    guesses=db.scalars(select(Guess)).all()
    assert len(guesses)==1
    assert guesses[0].distance_km==approx(6203.7,abs=0.1)

def test_broken_api(client,db):
    add_cities(db)
    app.dependency_overrides[get_weather_fetcher] = lambda: broken_weather
    response=client.get("/puzzle/today")
    assert response.status_code==503

def broken_weather(latitude, longitude):
    raise RuntimeError("down")

def test_guess_ignores_case(client, puzzle_today):
    response= client.post("/puzzle/today/guess",json={"city":" lima "})
    assert response.status_code== 201
    body=response.json()
    assert body["correct"]
    assert body["distance_km"]==0

def test_cities_in_order(client,puzzle_today):
    response=client.get("/cities")
    assert response.status_code==200
    assert response.json()==["Cairo","Lima","Toronto"]