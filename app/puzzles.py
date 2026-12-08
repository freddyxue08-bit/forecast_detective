def pick_city_for_day(cities, day):
    return cities[day.toordinal() % len(cities)]