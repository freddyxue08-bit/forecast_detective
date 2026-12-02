from pydantic import BaseModel, ConfigDict
from datetime import date

class PuzzleOut(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    day:date
    clues:dict