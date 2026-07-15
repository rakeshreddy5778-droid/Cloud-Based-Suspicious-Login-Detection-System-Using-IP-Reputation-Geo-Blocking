import requests
from config import GEO_API

def get_geo(ip):

    response = requests.get(GEO_API + ip)

    data = response.json()

    location = {
        "country": data.get("country"),
        "city": data.get("city"),
        "lat": data.get("lat"),
        "lon": data.get("lon"),
        "isp": data.get("isp")
    }

    return location