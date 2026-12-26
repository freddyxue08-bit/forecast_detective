from datetime import timedelta
from sqlalchemy import func, select
from app.models import Guess, Puzzle, User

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
        select(Puzzle.day)
        .join(Guess, Guess.puzzle_id == Puzzle.id)
        .where(Guess.user_id == user.id, Guess.city_id == Puzzle.city_id)
    )
    return set(db.scalars(query))

def get_leaderboard(db):
    wins=func.count(Guess.puzzle_id.distinct())
    query= (
        select(User.username,wins)
        .select_from(Guess)
        .join(User,User.id == Guess.user_id)
        .join(Puzzle, Puzzle.id == Guess.puzzle_id)
        .where(Guess.city_id==Puzzle.city_id)
        .group_by(User.username)
        .order_by(wins.desc(), User.username)
        .limit(10)
    )
    return [{"username": name, "wins": count} for name, count in db.execute(query)]