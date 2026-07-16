import streamlit as st
import pickle
import pandas as pd

# Load the trained model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Page settings
st.set_page_config(
    page_title="USA Housing Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# Title
st.title("🏠 USA Housing Price Prediction")

st.write(
    "Predict house prices using a trained Linear Regression model."
)

st.divider()

# User inputs
income = st.number_input("Average Area Income", value=65000.0)
house_age = st.number_input("Average Area House Age", value=5.0)
rooms = st.number_input("Average Area Number of Rooms", value=7.0)
bedrooms = st.number_input("Average Area Number of Bedrooms", value=4.0)
population = st.number_input("Area Population", value=30000.0)

# Prediction
if st.button("Predict House Price"):

    input_data = pd.DataFrame(
        [[income, house_age, rooms, bedrooms, population]],
        columns=[
            "Avg. Area Income",
            "Avg. Area House Age",
            "Avg. Area Number of Rooms",
            "Avg. Area Number of Bedrooms",
            "Area Population"
        ]
    )

    prediction = model.predict(input_data)

    st.success(
        f"Predicted House Price: ${prediction[0]:,.2f}"
    )