from datetime import timedelta
from sqlalchemy import select
from app.models import Guess, Puzzle

def current_streak(days_won, today):
    day = today
    # if they haven't won today, start from yesterday instead
    if day not in days_won:
        day=day-timedelta(days=1)
    streak = 0
    # while that day is in days_won: add 1, then go back one day
    
    while day in days_won:
        streak+=1
        day-=timedelta(days=1)
    return streak

def get_days_won(db, user):
    query = (
        select(Puzzle.id)
        .join(Guess, Guess.puzzle_id == Puzzle.day)
        .where(Guess.user_id == user.id, Guess.city_id == Puzzle.city_id)
    )
    return set(db.scalars(query))