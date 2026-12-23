# Forecast Detective

Forecast Detective is a daily guessing game. Every day, everyone gets the same mystery city, and the only clues are its weather stats. The player types a city name (with autocomplete) and is told how far away the mystery city is and in which direction. Keep guessing until you find the right city.

## Tech stack (planned)

- Python + FastAPI (backend API)
- PostgreSQL + SQLAlchemy (database)
- Open-Meteo API (weather data)
- pytest (tests)
- Vanilla JavaScript + Chart.js (frontend)
- Docker
- GitHub Actions (CI)
- Render + Neon (hosting)

## Run it locally

You need Python 3 and Docker. Run these from the project folder (Linux, macOS or WSL):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env                 # then replace change-me with your own password (3 places)
docker compose up -d                 # start PostgreSQL
alembic upgrade head                 # create the tables
python -m scripts.seed_cities        # add the 171 cities
uvicorn app.main:app --reload        # start the API
```

Open http://localhost:8000/docs to try the endpoints. The first request of the day fetches the weather from Open-Meteo, so it needs internet.

## Run the tests

The tests use their own database, which you create once:

```bash
docker compose exec db createdb -U forecast forecast_test
python -m pytest
```

## Stretch goals

- Show a photo of the city's sky or nature as an extra clue
