from app.security import hash_password, verify_password

def test_has_not_password():
    assert "banana"!=hash_password("banana")

def test_right_password_true():
    password_hash=hash_password("banana")
    assert verify_password("banana", password_hash)==True

def test_wrong_password_false():
    password_hash=hash_password("banana")
    assert verify_password("apple",password_hash)==False

def test_same_password_different_hash():
    p1=hash_password("banana")
    p2=hash_password("banana")
    assert p1!=p2
    