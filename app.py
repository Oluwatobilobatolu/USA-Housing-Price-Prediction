import streamlit as st
import pickle
import pandas as pd

# ----------------------------
# Load the trained model
# ----------------------------
with open("lm.pkl", "rb") as file:
    model = pickle.load(file)

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="USA Housing Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# ----------------------------
# Title
# ----------------------------
st.title("🏠 USA Housing Price Prediction")

st.markdown("""
Predict housing prices using a **Linear Regression Machine Learning Model**.

Enter the housing characteristics below and click **Predict House Price**.
""")

st.divider()

# ----------------------------
# User Inputs
# ----------------------------
income = st.number_input(
    "Average Area Income",
    min_value=0.0,
    value=65000.0
)

house_age = st.number_input(
    "Average Area House Age",
    min_value=0.0,
    value=5.0
)

rooms = st.number_input(
    "Average Area Number of Rooms",
    min_value=0.0,
    value=7.0
)

bedrooms = st.number_input(
    "Average Area Number of Bedrooms",
    min_value=0.0,
    value=4.0
)

population = st.number_input(
    "Area Population",
    min_value=0.0,
    value=30000.0
)

st.divider()

# ----------------------------
# Prediction Button
# ----------------------------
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

    prediction = lm.predict(input_data)

    st.success(
        f"Predicted House Price: ${prediction[0]:,.2f}"
    )
