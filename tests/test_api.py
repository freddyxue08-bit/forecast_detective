import pytest


def test_health(client):
    response= client.get("/health")
    assert response.status_code==200
    assert response.json() == {"status":"ok"}
    

def test_today_puzzle_404_when_none(client):
    response= client.get("/puzzle/today")
    assert response.status_code == 404