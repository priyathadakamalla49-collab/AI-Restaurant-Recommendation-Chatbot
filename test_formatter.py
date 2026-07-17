from restaurant_api import search_restaurants
from formatter import prepare_restaurants

intent = {
    "city": "Hyderabad",
    "cuisine": "Biryani",
    "restaurant_type": "Family",
    "budget": 1000
}

restaurants = search_restaurants(intent)

restaurants = prepare_restaurants(
    restaurants,
    intent
)

for restaurant in restaurants:
    print(restaurant)
    print()