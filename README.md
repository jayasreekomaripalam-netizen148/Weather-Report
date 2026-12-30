Weather Report from a Public API

Project Overview

Weather Report is a Python application that fetches weather forecasts for any supported city using the free Open-Meteo public API.

The application finds the city's geographical coordinates and retrieves the daily weather forecast. It displays temperature, chance of rain, and wind speed in a clean and readable format.

Features

- Search weather by city name.
- Find city coordinates using Open-Meteo Geocoding API.
- Fetch daily weather forecasts.
- Display maximum and minimum temperatures.
- Display chance of rain.
- Display maximum wind speed.
- Handle unknown cities.
- Handle internet connection errors.
- Handle API timeouts.
- Automated testing using unittest.

Technologies Used

- Python 3
- Requests library
- Open-Meteo API
- JSON
- unittest

APIs Used

1. Geocoding API

https://geocoding-api.open-meteo.com/v1/search

Used to find the latitude and longitude of a city.

2. Weather Forecast API

https://api.open-meteo.com/v1/forecast

Used to retrieve daily weather information.

Open-Meteo provides free access for non-commercial use without requiring an API key.

Project Structure

Weather-Report/
│
├── main.py
├── test_weather.py
├── requirements.txt
└── README.md

Installation

Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the project

cd Weather-Report

Step 3: Install dependencies

pip install -r requirements.txt

How to Run

Execute:

python main.py

Enter a city name when prompted.

Example:

WELCOME TO WEATHER REPORT
Enter city name: Hyderabad

Searching for city...
Location found: Hyderabad, Telangana, India
Fetching weather forecast...

========================================
          WEATHER REPORT
========================================
City: Hyderabad, Telangana, India
Date: 2026-12-30
----------------------------------------
Maximum Temperature: XX °C
Minimum Temperature: XX °C
Chance of Rain: XX%
Maximum Wind Speed: XX km/h
========================================

Note: XX represents sample placeholders. Actual values are fetched from the live API.

Run Automated Tests

python -m unittest test_weather -v

The test suite checks:

1. City coordinate lookup.
2. Unknown city handling.
3. Weather data retrieval.
4. Timeout handling.
5. Internet connection error handling.

Error Handling

The application handles:

- Empty city names.
- Unknown cities.
- Internet connection failures.
- Request timeouts.
- API request errors.
- Invalid or unexpected API responses.

Learning Outcomes

- Understanding REST APIs.
- Sending HTTP requests using Python.
- Processing JSON responses.
- Working with external public APIs.
- Handling network exceptions.
- Writing automated tests using unittest.

Author

Jayasree Komaripalem

B.Tech – Computer Science and Engineering

Project Status

Completed as a Python API integration project.

