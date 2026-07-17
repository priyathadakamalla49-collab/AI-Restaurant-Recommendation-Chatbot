def filter_restaurants(
    restaurants: list[dict],
    intent: dict
) -> list[dict]:
    """
    Filter restaurants using available cuisine information.
    Falls back to restaurant name and address.
    """

    cuisine = intent.get("cuisine", "").strip().lower()

    if not cuisine:
        return restaurants

    filtered = []

    for restaurant in restaurants:

        searchable_text = " ".join(
            [
                str(restaurant.get("name", "")),
                str(restaurant.get("address", "")),
                str(restaurant.get("cuisine", "")),
            ]
        ).lower()

        if cuisine in searchable_text:
            filtered.append(restaurant)

    if filtered:
        return filtered

    return restaurants