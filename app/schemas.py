from pydantic import BaseModel, ConfigDict, Field
from datetime import date

class PuzzleOut(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    day:date
    clues:dict

class GuessIn(BaseModel):
    city:str

class GuessOut(BaseModel):
    city:str
    distance_km:float
    direction:str
    correct:bool

class UserIn(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=8)

class UserOut(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    username: str

