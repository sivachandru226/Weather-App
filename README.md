# Weather App with Live OpenWeather API

## Project Description

This project is developed using Python to display real-time weather information for different cities using the OpenWeather API.

The application fetches weather details such as temperature, humidity, weather description, wind speed, and a five-day forecast.

It uses the Requests library to connect to the API and JSON parsing to process the weather information.

## Features

- Search weather by city name.
- Display current temperature in Celsius.
- Display humidity percentage.
- Display weather description.
- Display wind speed.
- Display five-day weather forecast.
- Handle unknown cities.
- Handle invalid API keys.
- Handle network errors.
- Implement request timeout.
- Store API key securely using an environment file.
- Cache weather results for 10 minutes.
- Search multiple cities continuously.

## Technologies Used

- Python 3.10+
- OpenWeather API
- Requests
- Python-dotenv
- JSON
- VS Code

## Project Files

- `weather_app.py` – Main Python application.
- `.env` – Stores the secret OpenWeather API key.
- `.gitignore` – Prevents secret files from being uploaded.
- `requirements.txt` – Contains required Python libraries.
- `README.md` – Project documentation.

## API Used

OpenWeather Current Weather API:

https://api.openweathermap.org/data/2.5/weather

OpenWeather Five Day Forecast API:

https://api.openweathermap.org/data/2.5/forecast

## Installation

Install the required libraries:

```bash
pip install requests python-dotenv
```

## API Key Configuration

1. Create a free account at https://openweathermap.org/.
2. Generate an API key.
3. Create a `.env` file in the project folder.
4. Add the following line:

```env
OPENWEATHER_KEY=your_actual_api_key
```

5. Never upload the `.env` file to GitHub.

## How to Run

1. Install Python 3.10 or newer.
2. Install the required libraries.
3. Configure the API key in `.env`.
4. Open the project folder in VS Code.
5. Open the terminal.
6. Execute:

```bash
python weather_app.py
```

7. Enter a city name to view its weather.
8. Press Enter without entering a city name to exit.

## Weather Information Displayed

- City name
- Temperature in Celsius
- Humidity percentage
- Weather description
- Wind speed
- Five-day forecast

## Error Handling

The application handles:

- Invalid API keys.
- Unknown city names.
- Network connection problems.
- Request timeouts.
- Missing API key configuration.

## API Key Security

The API key is stored in a `.env` file and accessed using the Python-dotenv library. The `.gitignore` file prevents the API key from being uploaded to the GitHub repository.

## Expected Outcome

A working Python weather application that demonstrates REST API integration, JSON response parsing, environment variable management, error handling, and real-time weather information retrieval.

## Author

Chandru K

**InternCircle – Python Programming Project 5**