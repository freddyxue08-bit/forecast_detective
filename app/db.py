import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()                                  # reads .env into the environment
DATABASE_URL = os.environ["DATABASE_URL"]                 # which variable holds the URL?

engine = create_engine(DATABASE_URL)                    # connect to that URL
SessionLocal = sessionmaker(bind=engine)          # sessions that use the engine


class Base(DeclarativeBase):
    pass

def get_db():
    with SessionLocal() as session:
        yield session