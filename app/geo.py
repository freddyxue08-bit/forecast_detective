from math import radians, sin, cos, asin, sqrt, atan2, degrees

R = 6371
DIRECTIONS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]

def distance_km(lat1, lon1, lat2, lon2):
    dlat = (lat1 - lat2)
    dlon = (lon1 - lon2)
    a=sin((radians(dlat)/2))**2+cos(radians(lat1))*cos(radians(lat2))*sin((radians(dlon)/2))**2
    distance=2*R*asin(sqrt(a))
    return distance

def bearing_deg(lat1, lon1, lat2, lon2):
    phi1 = radians(lat1)
    phi2 = radians(lat2)
    dlon = radians(lon2 - lon1)
    x = sin(dlon) * cos(phi2)
    y = cos(phi1) * sin(phi2) - sin(phi1) * cos(phi2) * cos(dlon)
    angle = degrees(atan2(x, y))
    return (angle + 360) % 360


def compass_direction(bearing):
    index = round(bearing / 45) % 8
    return DIRECTIONS[index]

    