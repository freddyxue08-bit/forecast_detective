import pytest
from sqlalchemy.exc import IntegrityError
from app.models import User

def test_username_is_unique(db):
    db.add(User(username="Freddy", password_hash="asdkjfhsieu"))
    db.commit()
    db.add(User(username="Freddy", password_hash=" asjdhfi"))
    with pytest.raises(IntegrityError):
        db.commit()