import random

from sqlalchemy import select

from app.clues import build_clues
from app.models import City, Puzzle
from app.weather import fetch_daily_weather


def pick_city_for_day(cities, day):
    shuffled=list(cities)
    random.Random(7).shuffle(shuffled)
    return shuffled[day.toordinal() % len(cities)]

def get_or_create_puzzle(db,day,fetch_weather=fetch_daily_weather):
    puzzle = db.scalar(select(Puzzle).where(Puzzle.day == day))
    if puzzle is not None:
        return puzzle
    cities=db.scalars(select(City).order_by(City.id)).all()
    city=pick_city_for_day(cities,day)
    daily=fetch_weather(city.latitude,city.longitude)
    clues=build_clues(daily)
    final=Puzzle(day=day, city_id=city.id, clues=clues)
    db.add(final)
    db.commit()
    return final