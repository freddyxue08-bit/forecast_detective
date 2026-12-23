from app.db import SessionLocal
from datetime import date
from app.models import City, Puzzle
from app.clues import build_clues
from app.cities import load_cities
from sqlalchemy import select
import json


def load_daily(city):
    with open(f"tests/fixtures/{city}_2025.json") as f:
        return json.load(f)["daily"]

with SessionLocal() as session:
    existing = session.scalar(select(Puzzle).where(Puzzle.day == date.today()))
    if existing is not None:
        print(f"A puzzle for {date.today()} already exists, skipping")
    else:
        toronto = session.scalar(select(City).where(City.name == "Toronto"))
        clues = build_clues(load_daily("toronto"))
        session.add(Puzzle(day=date.today(), city_id=toronto.id, clues=clues))
        session.commit()
        print(f"Created puzzle for {date.today()}")