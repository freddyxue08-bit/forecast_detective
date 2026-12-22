import json
from datetime import date

from sqlalchemy import select
from helpers import calls, fake_weather, add_cities
from app.models import City, Puzzle
from app.puzzles import pick_city_for_day, get_or_create_puzzle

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