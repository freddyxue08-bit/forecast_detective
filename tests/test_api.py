import pytest


def test_health(client):
    response= client.get("/health")
    assert response.status_code==200
    assert response.json() == {"status":"ok"}
    

def test_today_puzzle_404_when_none(client):
    response= client.get("/puzzle/today")
    assert response.status_code == 404

def test_today_puzzle_hides_the_answer(client, puzzle_today):
    response = client.get("/puzzle/today")
    assert response.status_code == 200
    body = response.json()
    assert body["clues"] == {"total_rain_mm": 12.3} 
    assert "city_id" not in body          
    assert "Lima" not in response.text