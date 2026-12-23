from sqlalchemy import select

from app.models import User
from app.security import verify_password

def test_valid_user(client,db):
    response=client.post("/signup",json={"username":"Freddy","password":"picasso1"})
    assert response.status_code==201
    assert "password" not in response.text

def test_hashed_password(client,db):
    response=client.post("/signup",json={"username":"Freddy","password":"picasso1"})
    user=db.scalar(select(User))
    assert user.password_hash!="picasso1"
    assert verify_password("picasso1",user.password_hash)

def test_name_taken(client,db):
    response=client.post("/signup",json={"username":"mia","password":"radishes"})
    assert response.status_code==201
    response=client.post("/signup",json={"username":"MIA","password":"potatoes"})
    assert response.status_code==409

def test_short_password(client,db):
    response=client.post("/signup",json={"username":"abc","password":"carrots"})
    assert response.status_code==422