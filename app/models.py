from datetime import date, datetime
from sqlalchemy import ForeignKey, String, JSON, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base

class City(Base):
    __tablename__ ="cities"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(unique=True)

    country: Mapped[str]

    latitude: Mapped[float]

    longitude: Mapped[float]

    population: Mapped[int]

class Puzzle(Base):
    __tablename__="puzzles"

    id: Mapped[int] = mapped_column(primary_key=True)

    day: Mapped[date] = mapped_column(unique=True)

    city_id: Mapped[int] = mapped_column(ForeignKey("cities.id"))

    clues: Mapped[dict] = mapped_column(JSON)

    city: Mapped["City"] = relationship()

class Guess(Base):
    __tablename__="guesses"

    id: Mapped[int] = mapped_column(primary_key=True)

    puzzle_id: Mapped[int] = mapped_column(ForeignKey("puzzles.id"))

    city_id: Mapped[int] = mapped_column(ForeignKey("cities.id"))

    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))

    distance_km: Mapped[float]

    direction: Mapped[str] = mapped_column(String(2))

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

class User(Base):
    __tablename__= "users"

    id: Mapped[int]=mapped_column(primary_key=True)

    username:Mapped[str]= mapped_column(String(30),unique=True)

    password_hash:Mapped[str] = mapped_column(String)

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())