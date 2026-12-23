from pwdlib import PasswordHash
hasher = PasswordHash.recommended()  

def hash_password(password):
    return hasher.hash(password)

def verify_password(password,password_hash):
    return hasher.verify(password, password_hash)