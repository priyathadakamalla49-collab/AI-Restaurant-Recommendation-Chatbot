from restaurant_api import search_restaurants

intent = {
    "city": "Hyderabad",
    "cuisine": "Biryani",
    "restaurant_type": "Family",
    "budget": 1000
}

restaurants = search_restaurants(intent)

print(len(restaurants))

print()

for restaurant in restaurants[:5]:
    print(restaurant)
    print()