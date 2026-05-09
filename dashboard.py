import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import os
from dotenv import load_dotenv

# Load API Key
load_dotenv()

API_KEY = os.getenv("API_KEY")

# Streamlit Title
st.title("Weather Forecast & Alert Dashboard")

# User Input
city = st.text_input("Enter City Name")

# Button
if st.button("Get Weather Forecast"):

    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data["cod"] != "200":
        st.error("Error fetching weather data.")
    else:

        forecasts = data["list"]

        temperatures = []
        humidities = []
        dates = []

        alerts = []

        for forecast in forecasts[:10]:

            temp = forecast["main"]["temp"]
            humidity = forecast["main"]["humidity"]
            weather = forecast["weather"][0]["main"]
            date_time = forecast["dt_txt"]

            temperatures.append(temp)
            humidities.append(humidity)
            dates.append(date_time)

            # Alert Logic
            if temp > 38:
                alerts.append(f"High Temperature Alert on {date_time}")

            if humidity > 85:
                alerts.append(f"High Humidity Alert on {date_time}")

            if weather.lower() in ["rain", "thunderstorm"]:
                alerts.append(f"Rain/Storm Alert on {date_time}")

        # Create DataFrame
        df = pd.DataFrame({
            "Date": dates,
            "Temperature": temperatures,
            "Humidity": humidities
        })

        # Show Data
        st.subheader("Weather Forecast Data")
        st.dataframe(df)

        # Temperature Chart
        st.subheader("Temperature Trend")
        st.line_chart(df["Temperature"])

        # Humidity Chart
        st.subheader("Humidity Trend")
        st.bar_chart(df["Humidity"])

        # Alerts
        st.subheader("Weather Alerts")

        if alerts:
            for alert in alerts:
                st.warning(alert)
        else:
            st.success("No Alerts Detected")

        # Save CSV
        os.makedirs("reports", exist_ok=True)

        report_path = "reports/weather_report.csv"

        df.to_csv(report_path, index=False)

        st.success("Report Generated Successfully")