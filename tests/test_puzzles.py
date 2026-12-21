import json
from datetime import date

from sqlalchemy import select

from app.models import City, Puzzle
from app.puzzles import pick_city_for_day, get_or_create_puzzle
calls=[]
def add_cities(db):
    db.add_all([City(name="Toronto", country="Canada", latitude=43.70643, longitude=-79.39864, population=2794356), City(name="Cairo", country="Egypt", latitude=30.06263, longitude=31.24967, population=9606916), City(name="Lima", country="Peru", latitude=-12.04318, longitude=-77.02824, population=7737002)])
    db.commit()

def test_same_day_same_city():
    cities = ["Toronto", "Lima", "Montreal"]
    day = date(2026, 12, 8)
    first = pick_city_for_day(cities, day)
    second = pick_city_for_day(cities, day)
    assert first == second

def test_next_day_different_city():
    cities=["Toronto","Lima","Montreal"]
    day= date(2026,12,8)
    first= pick_city_for_day(cities,day)
    second= pick_city_for_day(cities, date(2026,12,9))
    assert first!=second
    
def test_picks_from_the_list():
    cities=["Toronto","Lima","Montreal"]
    assert pick_city_for_day(cities,date(2026,12,8)) in cities

def test_no_change_list():
    cities=["Toronto","Lima","Montreal"]
    original=list(cities)
    picked=pick_city_for_day(cities,date(2026,12,21))
    assert original==cities

def fake_weather(latitude,longitude):
    with open(f"tests/fixtures/toronto_2025.json") as f:
        calls.append(1)
        return json.load(f)["daily"]

def test_create_when_none(db):
    calls.clear()
    add_cities(db)
    day= date(2026, 12, 25)
    puzzle=get_or_create_puzzle(db,day,fetch_weather=fake_weather)
    assert puzzle.day==day
    assert "total_rain_mm" in puzzle.clues
    assert len(db.scalars(select(Puzzle)).all())==1
    assert len(calls)==1

def test_call_twice_same(db):
    calls.clear()
    add_cities(db)
    day=date(2026, 12, 25)
    first=get_or_create_puzzle(db,day,fetch_weather=fake_weather)
    second=get_or_create_puzzle(db,day,fetch_weather=fake_weather)
    assert first.id==second.id
    assert len(db.scalars(select(Puzzle)).all())==1
    assert len(calls)==1

def test_already_exists(db, puzzle_today):
    calls.clear()
    test=get_or_create_puzzle(db,date.today(),fetch_weather=fake_weather)
    assert len(calls)==0
    assert puzzle_today.id==test.city_id