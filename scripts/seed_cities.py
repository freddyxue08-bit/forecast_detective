from app.db import SessionLocal
from app.models import City
from app.cities import load_cities
from sqlalchemy import select


with SessionLocal() as session:
    cities=load_cities()
    count=0
    for city in cities:
        if session.scalar(select(City).where(City.name ==city["name"])) is None:
            session.add(City(**city))
            count+=1
    session.commit()
    print(f"Added {count} cities")
