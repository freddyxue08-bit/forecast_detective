from sqlalchemy import select

from app.models import User, Guess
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

def test_login_gives_token(client,db):
    client.post("/signup",json={"username":"mia","password":"radishes"})
    response=client.post("/login", json={"username":"MIA", "password":"radishes"})
    assert response.status_code==200
    assert "access_token" in response.json()

def test_login_wrong_password(client,db):
    client.post("/signup",json={"username":"mia","password":"radishes"})
    response=client.post("/login",json={"username":"mia","password":"bananas1"})
    assert response.status_code==401

def test_login_unknown_user(client,db):
    response=client.post("/login",json={"username":"Gary","password":"Neville1"})
    assert response.status_code==401

def test_guess_belongs_to_player(client,db,puzzle_today):
    client.post("/signup",json={"username":"mia","password":"radishes"})
    login=client.post("/login",json={"username":"mia","password":"radishes"})
    token=login.json()["access_token"]
    response=client.post("/puzzle/today/guess",json={"city":"Toronto"},
                         headers={"Authorization":f"Bearer {token}"})
    assert response.status_code==201
    mia=db.scalar(select(User))
    guess=db.scalar(select(Guess))
    assert guess.user_id==mia.id

def test_guest_guess_has_no_player(client,db,puzzle_today):
    # same guess, but no headers. Check for 201, then that the saved guess's user_id is None
    response=client.post("/puzzle/today/guess",json={"city":"Toronto"})
    assert response.status_code==201
    assert db.scalar(select(Guess)).user_id==None

def test_bad_token_refused(client,puzzle_today):
    # same guess, but the header is "Bearer banana". Check for 401
    client.post("/signup",json={"username":"mia","password":"radishes"})
    login=client.post("/login",json={"username":"mia","password":"radishes"})
    response=client.post("/puzzle/today/guess",json={"city":"Toronto"},
                            headers={"Authorization":"Bearer banana"})
    assert response.status_code==401