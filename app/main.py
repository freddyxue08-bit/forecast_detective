from datetime import date

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Puzzle
from app.schemas import PuzzleOut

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