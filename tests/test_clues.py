from app.clues import seconds_to_hours

def test_seconds_to_hours_one_hour():
    assert seconds_to_hours(3600)==1

def test_seconds_to_hours_rounds_to_one_decimal():
    assert seconds_to_hours(5000)==1.4