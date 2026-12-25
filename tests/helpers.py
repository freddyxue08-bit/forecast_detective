import json
from app.models import City
calls=[]

def fake_weather(latitude,longitude):
    with open(f"tests/fixtures/toronto_2025.json") as f:
        calls.append(1)
        return json.load(f)["daily"]

def add_cities(db):
    db.add_all([City(name="Toronto", country="Canada", latitude=43.70643, longitude=-79.39864, population=2794356), City(name="Cairo", country="Egypt", latitude=30.06263, longitude=31.24967, population=9606916), City(name="Lima", country="Peru", latitude=-12.04318, longitude=-77.02824, population=7737002)])
    db.commit()

def login_as(client, username):
    account={"username":username,"password":"radishes"}
    client.post("/signup",json=account)
    token=client.post("/login",json=account).json()["access_token"]
    return {"Authorization":f"Bearer {token}"}