import time

import httpx

DAILY_VARIABLES = "temperature_2m_max,temperature_2m_min,precipitation_sum,daylight_duration"


def fetch_daily_weather(latitude, longitude, year=2025):
    for attempt in range(3):
        try:
            response = httpx.get("https://archive-api.open-meteo.com/v1/archive",
            params={"latitude":latitude, "longitude":longitude, "start_date":f"{year}-01-01","end_date":f"{year}-12-31","daily":DAILY_VARIABLES,"timezone": "auto"
            },timeout=30)
            break
        except httpx.TransportError:
            print(f"  retrying weather ({attempt + 1}/3)...")
            time.sleep(2)
    else:
        raise RuntimeError(f"Could not reach the weather API after 3 tries")

    response.raise_for_status()
    data = response.json()
    if "daily" not in data:
            raise ValueError(f"No daily weather found for {latitude},{longitude}")
    return data["daily"]
        
        