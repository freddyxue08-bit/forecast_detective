from datetime import date
import httpx
from fastapi.security import HTTPBearer
from fastapi import Depends, FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.weather import fetch_daily_weather
from app.geo import distance_km, compass_direction, bearing_deg
from app.db import get_db
from app.models import Puzzle, City, Guess, User
from app.schemas import PuzzleOut, GuessIn, GuessOut, UserIn, UserOut
from app.puzzles import get_or_create_puzzle
from app.security import hash_password, create_token, verify_password, read_token
from app.stats import get_days_won, current_streak, get_leaderboard

app=FastAPI()

bearer = HTTPBearer(auto_error=False)

def get_current_user(credentials=Depends(bearer), db: Session=Depends(get_db)):
    if credentials is None:
        return None
    user_id = read_token(credentials.credentials)
    if user_id is None:
        raise HTTPException(status_code=401, detail="Please log in again")
    return db.get(User, user_id)

@app.get("/health")
def get_health():
    return {"status":"ok"}

def get_weather_fetcher():
    return fetch_daily_weather

@app.get("/puzzle/today", response_model=PuzzleOut)
def get_today_puzzle(db: Session = Depends(get_db), fetch_weather=Depends(get_weather_fetcher)):
    puzzle=load_today_puzzle(db,fetch_weather)
    return puzzle
@app.post("/puzzle/today/guess", response_model=GuessOut, status_code=201)
def create_guess(guess_in: GuessIn, db: Session = Depends(get_db), fetch_weather=Depends(get_weather_fetcher), user=Depends(get_current_user)):
    # 1. today's puzzle (same as your GET endpoint)
    puzzle = load_today_puzzle(db, fetch_weather)
    # 2. the guessed city
    guessed = db.scalar(select(City).where(func.lower(City.name) == guess_in.city.strip().lower()))
    if guessed is None:
        raise HTTPException(status_code=404, detail="Unknown city")

    # 3. distance + direction FROM the guess TO the answer
    answer = puzzle.city
    km = round(distance_km(guessed.latitude, guessed.longitude, puzzle.city.latitude,puzzle.city.longitude), 1)
    direction = compass_direction(bearing_deg(guessed.latitude, guessed.longitude, puzzle.city.latitude,puzzle.city.longitude))

    # 4. save the guess
    db.add(Guess(puzzle_id=puzzle.id, city_id=guessed.id, distance_km=km, direction=direction,user_id=user.id if user else None))
    db.commit()

    # 5. the response
    return GuessOut(city=guessed.name, distance_km=km, direction=direction,
                    correct=(guessed.id == puzzle.city.id))

@app.post("/signup",response_model=UserOut, status_code=201)
def create_user(user_in:UserIn, db: Session=Depends(get_db)):
    user=User(username=user_in.username.lower(), password_hash=hash_password(user_in.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409,detail="username exists")
    return user

@app.post("/login")
def login(user_in: UserIn, db: Session=Depends(get_db)):
    user=db.scalar(select(User).where(User.username==user_in.username.lower()))
    if user is None or not verify_password(user_in.password,user.password_hash):
        raise HTTPException(status_code=401, detail="Wrong username or password")
    return {"access_token": create_token(user.id)}

@app.get("/me/stats")
def get_my_stats(user=Depends(get_current_user), db: Session=Depends(get_db)):
    if user is None:
        raise HTTPException(status_code=401, detail="Please log in")
    days_won = get_days_won(db, user)
    return {"wins": len(days_won), "streak": current_streak(days_won, date.today())}

@app.get("/leaderboard")
def leaderboard(db: Session=Depends(get_db)):
    return get_leaderboard(db)

@app.get("/cities")
def cities(db: Session=Depends(get_db)):
    return db.scalars(select(City.name).order_by(City.name)).all()


def load_today_puzzle(db, fetch_weather):
    try:
        return get_or_create_puzzle(db,date.today(),fetch_weather)
    except (RuntimeError, httpx.HTTPStatusError):
        raise HTTPException(status_code=503, detail="API unavailable")

app.mount("/", StaticFiles(directory="static", html=True), name="static")