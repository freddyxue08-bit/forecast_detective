from datetime import date

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.geo import distance_km, compass_direction, bearing_deg
from app.db import get_db
from app.models import Puzzle, City, Guess
from app.schemas import PuzzleOut, GuessIn, GuessOut


app=FastAPI()

@app.get("/health")
def get_health():
    return {"status":"ok"}
@app.get("/puzzle/today", response_model=PuzzleOut)
def get_today_puzzle(db: Session = Depends(get_db)):
    puzzle = db.scalar(select(Puzzle).where(Puzzle.day == date.today()))
    if puzzle is None:
        raise HTTPException(status_code=404, detail="No puzzle for today")
    return puzzle
@app.post("/puzzle/today/guess", response_model=GuessOut, status_code=201)
def create_guess(guess_in: GuessIn, db: Session = Depends(get_db)):
    # 1. today's puzzle (same as your GET endpoint)
    puzzle = db.scalar(select(Puzzle).where(Puzzle.day == date.today()))
    if puzzle is None:
        raise HTTPException(status_code=404, detail="No puzzle for today")

    # 2. the guessed city
    guessed = db.scalar(select(City).where(City.name == guess_in.city))
    if guessed is None:
        raise HTTPException(status_code=404, detail="Unknown city")

    # 3. distance + direction FROM the guess TO the answer
    answer = puzzle.city
    km = round(distance_km(guessed.latitude, guessed.longitude, puzzle.city.latitude,puzzle.city.longitude), 1)
    direction = compass_direction(bearing_deg(guessed.latitude, guessed.longitude, puzzle.city.latitude,puzzle.city.longitude))

    # 4. save the guess
    db.add(Guess(puzzle_id=puzzle.id, city_id=guessed.id, distance_km=km, direction=direction))
    db.commit()

    # 5. the response
    return GuessOut(city=guessed.name, distance_km=km, direction=direction,
                    correct=(guessed.id == puzzle.city.id))