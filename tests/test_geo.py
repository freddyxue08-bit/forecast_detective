from pytest import approx
from app.geo import distance_km, bearing_deg,compass_direction

def test_distance_same_point_is_zero():
    assert distance_km(51.5074, -0.1278,51.5074, -0.1278)==approx(0,abs=1)

def test_distance_london_to_paris():
    km = distance_km(51.5074, -0.1278, 48.8566, 2.3522)
    assert km == approx(343.6, abs=1)

def test_distance_is_symmetric():
    km = distance_km(51.5074, -0.1278, 48.8566, 2.3522)
    mk= distance_km(48.8566, 2.3522, 51.5074, -0.1278)
    assert km == approx(mk,abs=1)

def test_distance_pole_to_pole():
    assert distance_km(90,0,-90,0)==approx(20015,abs=1)

def test_bearing_due_north():
    assert bearing_deg(0, 0, 10, 0) == approx(0, abs=1)

def test_bearing_due_east():
    assert bearing_deg(0, 0, 0, 10) == approx(90, abs=1)

def test_bearing_due_south():
    assert bearing_deg(10, 0, 0, 0) == approx(180, abs=1)

def test_bearing_due_west():
    assert bearing_deg(0, 10, 0, 0) == approx(270, abs=1)

def test_bearing_london_to_paris():
    assert bearing_deg(51.5074, -0.1278, 48.8566, 2.3522)==approx(148.1,abs=1)

def test_compass_main_directions():
    assert compass_direction(0)=="N"
    assert compass_direction(90)=="E"
    assert compass_direction(180)=="S"
    assert compass_direction(270)=="W"

def test_compass_in_between():
    assert compass_direction(45)=="NE"
    assert compass_direction(148)=="SE"

def test_compass_wraps_around():
    assert compass_direction(350)=="N"

def test_compass_boundary():
    assert compass_direction(22)=="N"
    assert compass_direction(23)=="NE"
    



    

