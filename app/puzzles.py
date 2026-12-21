import random
def pick_city_for_day(cities, day):
    shuffled=list(cities)
    random.Random(7).shuffle(shuffled)
    return shuffled[day.toordinal() % len(cities)]