import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db import Base, get_db
from app.main import app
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
    yield TestClient(app)
    app.dependency_overrides.clear()           # undo the swap after the test