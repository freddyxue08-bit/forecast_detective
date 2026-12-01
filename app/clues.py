import json

def seconds_to_hours(seconds):
    return round(seconds/3600,1)

def monthly_averages(dates,values):
    monthly_values={}
    for date,value in zip(dates,values):
        month=int(date[5:7])
        if month not in monthly_values.keys():
            monthly_values[month]=[]
        monthly_values[month].append(value)
    averages = []
    for month in range(1, 13):
        averages.append(round(sum(monthly_values[month]) / len(monthly_values[month]), 1))
    return averages


def build_clues(daily):
    hottest = max(daily["temperature_2m_max"])
    hottest_i = daily["temperature_2m_max"].index(hottest)

    coldest = min(daily["temperature_2m_min"])
    coldest_i = daily["temperature_2m_min"].index(coldest)

    total_rain = round(sum(daily["precipitation_sum"]), 1)

    shortest_daylight=seconds_to_hours(min(daily["daylight_duration"]))
    longest_daylight =seconds_to_hours(max(daily["daylight_duration"]))

    monthly_highs = monthly_averages(daily["time"], daily["temperature_2m_max"])

    return {
        "hottest": {"date": daily["time"][hottest_i], "temp_c": hottest},
        "coldest": {"date": daily["time"][coldest_i], "temp_c": coldest},
        "total_rain_mm": total_rain,
        "daylight_hours": {"shortest": shortest_daylight, "longest": longest_daylight},
        "monthly_avg_high_c": monthly_highs,
    }


if __name__ == "__main__":
    with open("tests/fixtures/toronto_2025.json") as f:
        weather = json.load(f)
    print(build_clues(weather["daily"]))

