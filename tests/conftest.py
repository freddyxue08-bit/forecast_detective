import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from helpers import fake_weather
from datetime import date
from app.models import City, Puzzle
from app.db import Base, get_db
from app.main import app, get_weather_fetcher
from app import models  # noqa: F401  (registers the tables with Base)

engine = create_engine(os.environ["TEST_DATABASE_URL"])
TestSession = sessionmaker(bind=engine)


@pytest.fixture
def db():
    Base.metadata.create_all(engine)          # fresh, empty tables...
    session = TestSession()
    yield session                              # ...the test runs here...
    session.close()
    Base.metadata.drop_all(engine)             # ...then everything is wiped


@pytest.fixture
def client(db):                                # uses the db fixture above
    app.dependency_overrides[get_db] = lambda: db
    app.dependency_overrides[get_weather_fetcher] = lambda: fake_weather
    yield TestClient(app)
    app.dependency_overrides.clear()           # undo the swap after the test

@pytest.fixture
def puzzle_today(db):
    toronto = City(name="Toronto", country="Canada", latitude=43.70643, longitude=-79.39864, population=2794356)
    cairo = City(name="Cairo", country="Egypt", latitude=30.06263, longitude=31.24967, population=9606916)
    lima = City(name="Lima", country="Peru", latitude=-12.04318, longitude=-77.02824, population=7737002)
    db.add_all([toronto, cairo, lima])          # added in this order → ids 1, 2, 3
    db.commit()

    puzzle = Puzzle(day=date.today(), city_id=lima.id, clues={"total_rain_mm": 12.3})
    db.add(puzzle)
    db.commit()
    return lima          