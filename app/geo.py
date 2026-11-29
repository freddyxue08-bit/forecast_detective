from math import radians, sin, cos, asin, sqrt
R=6371

def distance_km(lat1, lon1, lat2, lon2):
    dlat = (lat1 - lat2)
    dlon = (lon1 - lon2)
    a=sin((radians(dlat)/2))**2+cos(radians(lat1))*cos(radians(lat2))*sin((radians(dlon)/2))**2
    distance=2*R*asin(sqrt(a))
    return distance