import csv


def load_cities(path="data/cities.csv"):
    data=[]
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            data.append({"name":row["name"],"country":row["country"],"latitude":float(row["latitude"]),"longitude":float(row["longitude"]),"population":int(row["population"])})
    return data