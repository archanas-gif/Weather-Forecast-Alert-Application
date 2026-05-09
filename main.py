import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv

# Load API Key
load_dotenv()

API_KEY = os.getenv("API_KEY")

# User Input
city = input("Enter city name: ")

# API URL
url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    data = response.json()

    # Error Handling
    if data["cod"] != "200":
        print("Error fetching weather data.")
        exit()

    forecasts = data["list"]

    temperatures = []
    humidities = []
    dates = []

    alerts = []

    print("\n===== WEATHER FORECAST =====\n")

    for forecast in forecasts[:10]:

        temp = forecast["main"]["temp"]
        humidity = forecast["main"]["humidity"]
        weather = forecast["weather"][0]["main"]
        date_time = forecast["dt_txt"]

        temperatures.append(temp)
        humidities.append(humidity)
        dates.append(date_time)

        print(f"Date: {date_time}")
        print(f"Temperature: {temp} °C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {weather}")

        # Alert Logic
        if temp > 38:
            alerts.append(f"High Temperature Alert on {date_time}")

        if humidity > 85:
            alerts.append(f"High Humidity Alert on {date_time}")

        if weather.lower() in ["rain", "thunderstorm"]:
            alerts.append(f"Rain/Storm Alert on {date_time}")

        print("-" * 40)

    # Create Report
    df = pd.DataFrame({
        "Date": dates,
        "Temperature": temperatures,
        "Humidity": humidities
    })

    os.makedirs("reports", exist_ok=True)
    report_path = "reports/weather_report.csv"

    df.to_csv(report_path, index=False)

    # Visualization
    os.makedirs("outputs", exist_ok=True)

    plt.figure(figsize=(10,5))

    plt.plot(dates, temperatures, marker='o')

    plt.xticks(rotation=45)

    plt.title(f"Temperature Forecast for {city}")

    plt.xlabel("Date")

    plt.ylabel("Temperature (°C)")

    plt.tight_layout()

    chart_path = "outputs/temperature_chart.png"

    plt.savefig(chart_path)

    # Alerts
    print("\n===== ALERTS =====\n")

    if alerts:
        for alert in alerts:
            print(alert)
    else:
        print("No alerts detected.")

    print("\nReport Generated Successfully")
    print(f"CSV Report: {report_path}")
    print(f"Chart Saved: {chart_path}")

except Exception as e:
    print("An error occurred:")
    print(e)