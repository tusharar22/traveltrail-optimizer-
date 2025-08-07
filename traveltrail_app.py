import streamlit as st
import pandas as pd
import json
import os

# Load flights and hotels data
def load_data():
    with open(os.path.join("data", "flights.json"), "r") as f:
        flights = json.load(f)
    with open(os.path.join("data", "hotels.json"), "r") as f:
        hotels = json.load(f)
    return flights, hotels

# Compute combined recommendations with ranking
def get_recommendations(flights, hotels, from_city, to_city, start_date, end_date):
    results = []
    for flight in flights:
        if flight["from"].lower() == from_city.lower() and flight["to"].lower() == to_city.lower():
            for hotel in hotels:
                if hotel["city"].lower() == to_city.lower():
                    total_cost = flight["price"] + hotel["price"]
                    combined_loyalty = (flight["loyalty"] + hotel["loyalty"]) / 2
                    score = (1 / total_cost) * 0.6 + combined_loyalty * 0.4  # Weighted ranking
                    results.append({
                        "flight_airline": flight["airline"],
                        "hotel_name": hotel["name"],
                        "flight_price": flight["price"],
                        "flight_duration": flight["duration"],
                        "hotel_price": hotel["price"],
                        "total_cost": total_cost,
                        "combined_loyalty": round(combined_loyalty, 2),
                        "score": score
                    })
    ranked_results = sorted(results, key=lambda x: x["score"], reverse=True)
    return ranked_results[:5]

# Streamlit app UI
st.set_page_config(page_title="TravelTrail – Business-Travel Optimizer", layout="wide")

st.title("✈️ TravelTrail – Business-Travel Optimizer")

with st.form("travel_form"):
    col1, col2 = st.columns(2)
    from_city = col1.text_input("From", placeholder="e.g., New York")
    to_city = col1.text_input("To", placeholder="e.g., San Francisco")
    start_date = col2.date_input("Start Date")
    end_date = col2.date_input("End Date")
    submitted = st.form_submit_button("Search")

if submitted:
    flights, hotels = load_data()
    recommendations = get_recommendations(flights, hotels, from_city, to_city, start_date, end_date)
    if recommendations:
        st.markdown("## Top 5 Recommendations")
        for rec in recommendations:
            st.markdown(
                f"""
                ✈️ **{rec['flight_airline']}** + 🏨 **{rec['hotel_name']}**
                - **Flight Price:** ${rec['flight_price']}
                - **Flight Duration:** {rec['flight_duration']} hrs
                - **Hotel Price:** ${rec['hotel_price']}
                - **Total Cost:** ${rec['total_cost']}
                - **Combined Loyalty Score:** {rec['combined_loyalty']}
                """
            )
    else:
        st.warning("No recommendations found for your search criteria.")
        




