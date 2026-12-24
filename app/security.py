from pwdlib import PasswordHash
import os
from dotenv import load_dotenv
import jwt
from datetime import datetime, timedelta, timezone
load_dotenv()
SECRET_KEY= os.environ["SECRET_KEY"]
hasher = PasswordHash.recommended()  

def hash_password(password):
    return hasher.hash(password)

def verify_password(password,password_hash):
    return hasher.verify(password, password_hash)

def create_token(user_id, minutes=60):
    data = { "sub": str(user_id), "exp": datetime.now(timezone.utc)+timedelta(minutes=minutes),}
    return jwt.encode(data, SECRET_KEY, algorithm="HS256")

def read_token(token):
    try:
        data= jwt.decode(token, SECRET_KEY, algorithms= ["HS256"] )
    except jwt.InvalidTokenError:
        return None
    return int(data["sub"])