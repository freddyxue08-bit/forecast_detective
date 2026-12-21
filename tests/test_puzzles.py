from datetime import date

from app.puzzles import pick_city_for_day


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