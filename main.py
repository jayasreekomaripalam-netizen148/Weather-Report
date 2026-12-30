
import requests
from datetime import datetime


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

TIMEOUT = 10


def get_city_coordinates(city):
    """Find the latitude and longitude of a city."""

    params = {
        "name": city,
        "count": 5,
        "language": "en",
        "format": "json"
    }

    response = requests.get(
        GEOCODING_URL,
        params=params,
        timeout=TIMEOUT
    )
    response.raise_for_status()

    data = response.json()
    results = data.get("results", [])

    if not results:
        return None

    return results[0]


def get_weather(latitude, longitude):
    """Fetch today's weather forecast."""

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_probability_max,"
            "wind_speed_10m_max"
        ),
        "timezone": "auto",
        "forecast_days": 1
    }

    response = requests.get(
        WEATHER_URL,
        params=params,
        timeout=TIMEOUT
    )
    response.raise_for_status()

    return response.json()


def display_report(city, weather):
    """Display a readable weather report."""

    daily = weather.get("daily", {})

    date = daily.get("time", ["Unknown"])[0]
    max_temp = daily.get("temperature_2m_max", [None])[0]
    min_temp = daily.get("temperature_2m_min", [None])[0]
    rain = daily.get("precipitation_probability_max", [None])[0]
    wind = daily.get("wind_speed_10m_max", [None])[0]

    print("\n" + "=" * 40)
    print("          WEATHER REPORT")
    print("=" * 40)

    print(f"City: {city}")
    print(f"Date: {date}")

    print("-" * 40)

    if max_temp is not None and min_temp is not None:
        print(f"Maximum Temperature: {max_temp} °C")
        print(f"Minimum Temperature: {min_temp} °C")
    else:
        print("Temperature: Not available")

    if rain is not None:
        print(f"Chance of Rain: {rain}%")
    else:
        print("Chance of Rain: Not available")

    if wind is not None:
        print(f"Maximum Wind Speed: {wind} km/h")
    else:
        print("Wind Speed: Not available")

    print("=" * 40)


def main():
    print("WELCOME TO WEATHER REPORT")

    city = input("Enter city name: ").strip()

    if not city:
        print("Error: City name cannot be empty.")
        return

    try:
        print("\nSearching for city...")

        location = get_city_coordinates(city)

        if location is None:
            print("Error: City not found. Check the city name.")
            return

        city_name = location["name"]
        country = location.get("country", "")
        state = location.get("admin1", "")

        full_name = ", ".join(
            part for part in [city_name, state, country] if part
        )

        print(f"Location found: {full_name}")
        print("Fetching weather forecast...")

        weather = get_weather(
            location["latitude"],
            location["longitude"]
        )

        display_report(full_name, weather)

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")

    except requests.exceptions.RequestException as error:
        print(f"Weather API error: {error}")

    except (ValueError, KeyError, IndexError, TypeError):
        print("Error: Unable to process weather data.")


if __name__ == "__main__":
    main()

