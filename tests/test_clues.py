import json
from app.clues import seconds_to_hours,build_clues

def load_daily(city):
    with open(f"tests/fixtures/{city}_2025.json") as f:
        return json.load(f)["daily"]


def test_seconds_to_hours_one_hour():
    assert seconds_to_hours(3600)==1

def test_seconds_to_hours_rounds_to_one_decimal():
    assert seconds_to_hours(5000)==1.4

def test_toronto_hottest_day():
    clues = build_clues(load_daily("toronto"))          # 1 + 2: prepare and call
    assert clues["hottest"]["date"] == "2025-06-24"     # 3: check the result
    assert clues["hottest"]["temp_c"] == 36.0

def test_toronto_coldest_day():
    clues = build_clues(load_daily("toronto"))  
    assert clues["coldest"]["temp_c"]==-20.1
    assert clues["coldest"]["date"]=="2025-03-02"

def test_toronto_total_rain():
    clues = build_clues(load_daily("toronto"))  
    assert clues["total_rain_mm"]==817.2
def test_monthly_highs_has_twelve_values():
    clues = build_clues(load_daily("toronto"))
    assert len(clues["monthly_avg_high_c"])==12

def test_cairo_is_drier_than_toronto():
    toronto = build_clues(load_daily("toronto"))  
    cairo = build_clues(load_daily("cairo"))  
    assert toronto["total_rain_mm"]>cairo["total_rain_mm"]

def test_daylight_gap_smaller_near_equator():
    toronto = build_clues(load_daily("toronto"))  
    cairo = build_clues(load_daily("cairo"))    
    assert toronto["daylight_hours"]["longest"]-toronto["daylight_hours"]["shortest"]> cairo["daylight_hours"]["longest"]-cairo["daylight_hours"]["shortest"]

