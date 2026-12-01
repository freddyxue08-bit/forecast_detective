import csv
import time

import httpx

NAMES_FILE = "data/city_names.txt"
OUTPUT_FILE = "data/cities.csv"
FIELDS = ["name", "country", "latitude", "longitude", "population"]


def geocode(query):
    for attempt in range(3):
        try:
            response = httpx.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={"name": query, "count": 1, "language": "en"},
                timeout=30,
            )
            break
        except httpx.TransportError:
            print(f"  retrying {query} ({attempt + 1}/3)...")
            time.sleep(2)
    else:
        raise RuntimeError(f"Could not reach the geocoding API for {query!r} after 3 tries")

    response.raise_for_status()
    result = response.json()
    if "name" not in result:
            raise ValueError(f"No repositories found for {query!r}")
    result=result["results"][0]
    
    return {
        "name": result["name"],
        "country": result["country"],
        "latitude": result["latitude"],
        "longitude": result["longitude"],
        "population": result.get("population", 0),
    }


def read_names(path):
    names = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            name = line.strip()               
            if name:                 
                names.append(name)
    return names


def write_csv(path, cities):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f,fieldnames=FIELDS)                 
        writer.writeheader()                          
        for city in cities:
            writer.writerow(city)                      


if __name__ == "__main__":
    cities = []
    for query in read_names(NAMES_FILE):
        city = geocode(query)
        cities.append(city)
        print(f"✓ {query}")
    write_csv(OUTPUT_FILE, cities)
    print(f"Saved {len(cities)} cities to {OUTPUT_FILE}")