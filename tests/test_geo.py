from pytest import approx
from app.geo import distance_km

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