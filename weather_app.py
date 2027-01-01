
# Project 5: Weather App with Live OpenWeather API

import os
import time
import requests
from datetime import datetime
from dotenv import load_dotenv


# Load API key from .env file
# Load .env from the same folder as this Python file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(BASE_DIR, ".env"))

API_KEY = os.getenv("OPENWEATHER_KEY")

CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"

FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

if API_KEY:
    print("API Key loaded successfully!")
else:
    print("API Key not found!")

# Cache weather results for 10 minutes
CACHE = {}

CACHE_DURATION = 600


# Function to fetch data from API
def get_api_data(url, city):

    try:

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            print("City not found! Please enter a valid city.")
            return None

        elif response.status_code == 401:
            print("Authentication Error!")
            print("Server response:", response.text)
            return None

        elif response.status_code != 200:
            print("API Error:", response.status_code)
            return None

        return response.json()

    except requests.exceptions.Timeout:

        print("Request timed out! Please try again.")
        return None

    except requests.exceptions.RequestException:

        print("Network problem. Check your internet connection.")
        return None


# Function to get current weather
def get_weather(city):

    city_key = city.lower()

    # Check cache
    if city_key in CACHE:

        saved_time, current_data, forecast_data = CACHE[city_key]

        if time.time() - saved_time < CACHE_DURATION:

            print("\nShowing recently cached weather data.")

            return current_data, forecast_data

    print("\nFetching live weather information...")

    current_data = get_api_data(CURRENT_URL, city)

    if current_data is None:
        return None, None

    forecast_data = get_api_data(FORECAST_URL, city)

    if forecast_data is None:
        return None, None

    # Store data in cache
    CACHE[city_key] = (
        time.time(),
        current_data,
        forecast_data
    )

    return current_data, forecast_data


# Function to display current weather
def display_weather(data):

    print("\n" + "=" * 50)
    print("             CURRENT WEATHER")
    print("=" * 50)

    city = data.get("name", "Unknown")

    main = data.get("main", {})

    weather = data.get("weather", [])

    wind = data.get("wind", {})

    temperature = main.get("temp", "N/A")

    humidity = main.get("humidity", "N/A")

    description = "N/A"

    if weather:
        description = weather[0].get(
            "description", "N/A"
        )

    wind_speed = wind.get("speed", "N/A")

    print("City          :", city)
    print("Temperature   :", temperature, "°C")
    print("Humidity      :", humidity, "%")
    print("Description   :", description.title())
    print("Wind Speed    :", wind_speed, "m/s")

    print("=" * 50)


# Function to display five-day forecast
def display_forecast(data):

    print("\n" + "=" * 65)
    print("                    FIVE-DAY FORECAST")
    print("=" * 65)

    print(
        f"{'DATE':<15}"
        f"{'TEMP (C)':<15}"
        f"{'DESCRIPTION':<25}"
    )

    print("-" * 65)

    forecast_list = data.get("list", [])

    daily_forecast = {}

    # Select one forecast entry per day
    for item in forecast_list:

        date_time = item.get("dt_txt", "")

        if not date_time:
            continue

        date = date_time.split(" ")[0]

        if date not in daily_forecast:

            main = item.get("main", {})

            weather = item.get("weather", [])

            temperature = main.get("temp", "N/A")

            description = "N/A"

            if weather:
                description = weather[0].get(
                    "description", "N/A"
                )

            daily_forecast[date] = (
                temperature,
                description
            )

    # Display forecast
    for date, values in list(daily_forecast.items())[:5]:

        temperature, description = values

        print(
            f"{date:<15}"
            f"{str(temperature):<15}"
            f"{description.title():<25}"
        )

    print("=" * 65)


# Main function
def main():

    print("=" * 50)
    print("          LIVE WEATHER APPLICATION")
    print("=" * 50)

    # Check API key
    if not API_KEY:

        print("\nAPI key not found!")

        print("Please add OPENWEATHER_KEY to your .env file.")

        return

    while True:

        print("\nEnter a city name to check its weather.")

        city = input("City (blank to quit): ").strip()

        # Exit condition
        if city == "":
            print("\nThank you for using Weather App!")
            break

        # Fetch weather data
        current_data, forecast_data = get_weather(city)

        if current_data and forecast_data:

            display_weather(current_data)

            display_forecast(forecast_data)

        print("\nSearch another city or press Enter to exit.")


# Start program
if __name__ == "__main__":
    main()
