import requests

from config import GEOAPIFY_API_KEY


def get_coordinates(city: str):

    url = "https://api.geoapify.com/v1/geocode/search"

    params = {
        "text": city,
        "apiKey": GEOAPIFY_API_KEY,
        "limit": 1
    }

    response = requests.get(url, params=params, timeout=20)

    response.raise_for_status()

    data = response.json()

    features = data.get("features", [])

    if not features:
        return None

    longitude, latitude = features[0]["geometry"]["coordinates"]

    return latitude, longitude


def search_restaurants(intent: dict, radius: int = 5000):

    city = intent.get("city", "")

    if not city:
        return []

    coordinates = get_coordinates(city)

    if coordinates is None:
        return []

    latitude, longitude = coordinates

    url = "https://api.geoapify.com/v2/places"

    params = {

        "categories": "catering.restaurant",

        "filter": f"circle:{longitude},{latitude},{radius}",

        "bias": f"proximity:{longitude},{latitude}",

        "limit": 50,

        "apiKey": GEOAPIFY_API_KEY

    }

    response = requests.get(url, params=params, timeout=30)

    response.raise_for_status()

    data = response.json()

    restaurants = []

    for place in data.get("features", []):

        properties = place.get("properties", {})

        restaurants.append({

            "name": properties.get("name", "Unknown Restaurant"),

            "address": properties.get(
                "formatted",
                "Address Not Available"
            ),

            "latitude": properties.get("lat"),

            "longitude": properties.get("lon"),

            "cuisine": properties.get("catering", ""),

            "website": properties.get("website", ""),

            "phone": properties.get("contact", "")
        })

    return restaurants