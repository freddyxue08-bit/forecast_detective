from app.cities import load_cities
from pytest import approx
def test_loads_at_least_150_cities():
    assert len(load_cities())>=150

def test_coordinates_are_floats():
    assert isinstance(load_cities()[0]["latitude"], float)
    assert isinstance(load_cities()[0]["longitude"], float)

def test_latitudes_in_range():
    for city in load_cities():
        assert -90<=city["latitude"]<=90

def test_longitudes_in_range():
    for city in load_cities():
        assert -180<=city["longitude"]<=180

def test_no_duplicate_names():
    names=[]
    for city in load_cities():
        names.append(city["name"])
    assert len(set(names))==len(load_cities())

def test_cities_in_both_hemispheres():
    north=False
    south=False
    for city in load_cities():
        if city["latitude"]>0:
            north=True
        elif city["latitude"]<0:
            south=True
    assert north
    assert south



def test_toronto_is_in_the_list():
    toronto=None
    for city in load_cities():
        if city["name"]=="Toronto":
            toronto=city
    assert toronto is not None
    assert toronto["latitude"] == approx(43.7, abs=0.1)