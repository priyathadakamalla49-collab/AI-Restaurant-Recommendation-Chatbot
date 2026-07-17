from utils.helper import filter_restaurants


def generate_google_maps_link(latitude: float, longitude: float) -> str:
    """
    Generate a Google Maps URL using restaurant coordinates.
    """
    return (
        f"https://www.google.com/maps/search/?api=1&query={latitude},{longitude}"
    )


def prepare_restaurants(
    restaurants: list[dict],
    intent: dict
) -> list[dict]:
    """
    Filter, clean, remove duplicates, add Google Maps links,
    and return the top 5 restaurants.
    """

    # Filter restaurants based on user intent
    restaurants = filter_restaurants(restaurants, intent)

    cleaned_restaurants = []

    seen = set()

    for restaurant in restaurants:

        name = restaurant.get("name", "Unknown Restaurant")

        # Skip duplicate restaurant names
        if name.lower() in seen:
            continue

        seen.add(name.lower())

        latitude = restaurant.get("latitude")
        longitude = restaurant.get("longitude")

        # Skip restaurants with missing coordinates
        if latitude is None or longitude is None:
            continue

        cleaned_restaurants.append(
            {
                "name": name,
                "address": restaurant.get(
                    "address",
                    "Address Not Available"
                ),
                "latitude": latitude,
                "longitude": longitude,
                "website": restaurant.get("website", ""),
                "phone": restaurant.get("phone", ""),
                "google_maps": generate_google_maps_link(
                    latitude,
                    longitude
                ),
            }
        )

    return cleaned_restaurants[:5]