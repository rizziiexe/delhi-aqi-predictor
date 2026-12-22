import streamlit as st
import pandas as pd
import joblib

model = joblib.load("aqi_model.pkl")

def category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    else:
        return "Severe"

st.title("Delhi next-day AQI forecast")
st.write("Enter the last 4 days of Delhi AQI and the month. The app guesses tomorrow's AQI.")

today = st.number_input("Today's AQI", 0, 500, 200)
yesterday = st.number_input("Yesterday's AQI", 0, 500, 200)
two_days = st.number_input("AQI 2 days ago", 0, 500, 200)
three_days = st.number_input("AQI 3 days ago", 0, 500, 200)
month = st.selectbox("Month (1 = January)", list(range(1, 13)))

if st.button("Predict tomorrow"):
    row = pd.DataFrame([[today, yesterday, two_days, three_days, month]],
                       columns=["aqi_today", "aqi_yesterday", "aqi_2days_ago",
                                "aqi_3days_ago", "month"])
    guess = model.predict(row)[0]
    st.subheader(f"Predicted AQI for tomorrow: {round(guess)} ({category(guess)})")
    st.caption("On 2023 test data, this model was off by about 31 AQI points on average.")
