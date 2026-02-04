import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from config import API_KEY

# -----------------------------
# BASIC SETTINGS
# -----------------------------
CITIES = ["Paris", "Angers", "Italy", "London", "Berlin", "New York", "Tokyo"]
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

all_data = []

print("\nFetching live weather data...\n")

# -----------------------------
# FETCH DATA FROM API
# -----------------------------
for city in CITIES:
    params = {
        "q": city,
        "appid": API_KEY,   # MUST be string from config.py
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    # -----------------------------
    # ERROR HANDLING (PRO LEVEL)
    # -----------------------------
    if "main" in data:
        city_weather = {
            "City": city,
            "Temperature (°C)": data["main"]["temp"],
            "Humidity (%)": data["main"]["humidity"],
            "Pressure (hPa)": data["main"]["pressure"],
            "Weather": data["weather"][0]["description"]
        }

        all_data.append(city_weather)
        print(f"✔ Data received for {city}")
    else:
        print(
            f"❌ API Error for {city}: {data.get('message', 'Unknown error')}")

# -----------------------------
# CREATE DATAFRAME
# -----------------------------
df = pd.DataFrame(all_data)

if df.empty:
    print("\nNo valid data collected. Please check your API key or internet connection.")
else:
    df.to_csv("weather_data.csv", index=False)
    print("\n✔ Data saved to weather_data.csv")

    # -----------------------------
    # VISUALIZATION DASHBOARD
    # -----------------------------
    plt.figure(figsize=(10, 6))
    sns.barplot(x="City", y="Temperature (°C)", data=df)

    plt.title("Live City Temperature Dashboard")
    plt.xlabel("City")
    plt.ylabel("Temperature (°C)")
    plt.show()
