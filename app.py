import streamlit as st

from intent import extract_intent
from restaurant_api import search_restaurants
from formatter import prepare_restaurants


st.set_page_config(
    page_title="Restaurant Recommendation Chatbot",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ AI Restaurant Recommendation Chatbot")

# st.write(
#     "Ask something like:"
# )

# st.info(
#     "Family restaurants in Hyderabad\n\n"
#     "Best biryani near Gachibowli\n\n"
#     "Italian restaurants in Bangalore"
# )

query = st.text_input(
    "Enter your request"
)

if st.button("Search Restaurants"):

    if not query.strip():

        st.warning("Please enter a query.")

    else:

        with st.spinner("Finding restaurants..."):

            intent = extract_intent(query)

            restaurants = search_restaurants(intent)

            restaurants = prepare_restaurants(
                restaurants,
                intent
            )

        if not restaurants:

            st.error("No restaurants found.")

        else:

            st.success(
                f"Top {len(restaurants)} Restaurants"
            )

            for index, restaurant in enumerate(
                restaurants,
                start=1
            ):

                st.markdown(
                    f"## {index}. {restaurant['name']}"
                )

                st.write(
                    f"📍 {restaurant['address']}"
                )

                if restaurant["website"]:
                    st.write(
                        f"🌐 {restaurant['website']}"
                    )

                if restaurant["phone"]:
                    st.write(
                        f"📞 {restaurant['phone']}"
                    )

                st.markdown(
                    f"[🗺 Open in Google Maps]"
                    f"({restaurant['google_maps']})"
                )

                st.divider()