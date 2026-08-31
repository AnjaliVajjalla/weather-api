"""Request current New York City weather from the Open-Meteo API."""

import requests

# An endpoint is the web address where an API accepts requests.
API_URL = "https://api.open-meteo.com/v1/forecast"

# Parameters tell Open-Meteo which location and weather fields we want.
PARAMETERS = {
    "latitude": 40.7128,
    "longitude": -74.0060,
    "current": (
        "temperature_2m,"
        "apparent_temperature,"
        "precipitation,"
        "weather_code,wind_speed_10m"
    ),
    "temperature_unit": "fahrenheit",
    "precipitation_unit": "inch",
    "wind_speed_unit": "mph",
    "timezone": "America/New_York",
}


def get_nyc_weather() -> dict:
    """Call Open-Meteo and return its JSON response as a Python dictionary."""
    response = requests.get(API_URL, params=PARAMETERS, timeout=10)
    response.raise_for_status()
    return response.json()


def display_weather(data: dict) -> None:
    """Extract useful values from the response and print them clearly."""
    current = data["current"]
    units = data["current_units"]


    print("Weather for New York City")
    print(f"Temperature: {current['temperature_2m']}{units['temperature_2m']}")
    print(
        f"Feels like: {current['apparent_temperature']}"
        f"{units['apparent_temperature']}"
    )
    print(f"Precipitation: {current['precipitation']} {units['precipitation']}")
    print(f"Wind speed: {current['wind_speed_10m']} {units['wind_speed_10m']}")
    print(f"Weather code: {current['weather_code']}")


def main() -> None:
    """Run the request and show a friendly error if something goes wrong."""
    try:
        weather_data = get_nyc_weather()
        display_weather(weather_data)
    except requests.RequestException as error:
        print(f"The weather request failed: {error}")
    except (KeyError, TypeError) as error:
        print(f"The API response did not have the expected data: {error}")


if __name__ == "__main__":
    main()
