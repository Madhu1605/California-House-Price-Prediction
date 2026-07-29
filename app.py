import streamlit as st
import pandas as pd
import pickle

# Load model and columns
import pickle as pk

model = pk.load(open("model.pkl", "rb"))
columns = pk.load(open("columns.pkl", "rb"))

st.set_page_config(page_title="California House Price Prediction")

st.title("🏡 California House Price Prediction")

st.write("Enter the house details below:")

# Numerical inputs
longitude = st.number_input("Longitude", value=-117.19)
latitude = st.number_input("Latitude", value=32.77)
housing_median_age = st.number_input("Housing Median Age", min_value=1.0, value=10.0)
total_rooms = st.number_input("Total Rooms", min_value=1.0, value=1000.0)
total_bedrooms = st.number_input("Total Bedrooms", min_value=1.0, value=200.0)
population = st.number_input("Population", min_value=1.0, value=500.0)
households = st.number_input("Households", min_value=1.0, value=150.0)
median_income = st.number_input("Median Income", min_value=0.0, value=3.5)

# Categorical input
ocean = st.selectbox(
    "Ocean Proximity",
    ["<1H OCEAN", "INLAND", "ISLAND", "NEAR BAY", "NEAR OCEAN"]
)

if st.button("Predict Price"):

    # Create dataframe with all columns initialized to 0
    input_df = pd.DataFrame(0, index=[0], columns=columns)

    # Fill numerical values
    input_df["longitude"] = longitude
    input_df["latitude"] = latitude
    input_df["housing_median_age"] = housing_median_age
    input_df["total_rooms"] = total_rooms
    input_df["total_bedrooms"] = total_bedrooms
    input_df["population"] = population
    input_df["households"] = households
    input_df["median_income"] = median_income

    # If your old model contains 'index'
    if "index" in input_df.columns:
        input_df["index"] = 0

    # One-hot encoding
    if ocean == "INLAND":
        if "ocean_proximity_INLAND" in input_df.columns:
            input_df["ocean_proximity_INLAND"] = 1

    elif ocean == "ISLAND":
        if "ocean_proximity_ISLAND" in input_df.columns:
            input_df["ocean_proximity_ISLAND"] = 1

    elif ocean == "NEAR BAY":
        if "ocean_proximity_NEAR BAY" in input_df.columns:
            input_df["ocean_proximity_NEAR BAY"] = 1

    elif ocean == "NEAR OCEAN":
        if "ocean_proximity_NEAR OCEAN" in input_df.columns:
            input_df["ocean_proximity_NEAR OCEAN"] = 1

    prediction = model.predict(input_df)

    st.success(f"🏠 Predicted House Price: ${prediction[0]:,.2f}")