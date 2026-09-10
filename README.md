# Weather API

A Python script that fetches live NYC weather from the Open-Meteo API and prints it in a readable format.

## What it does

- Sends a GET request to Open-Meteo with location, unit, and field parameters
- Parses the JSON response into a Python dictionary
- Extracts temperature, feels-like temperature, precipitation, wind speed, and weather code
- Handles request failures and malformed responses without crashing

## Setup

```
pip install requests
```

## Usage

```
python weather_api.py
```

## Sample output

```
Weather for New York City
Temperature: 68.4°F
Feels like: 66.1°F
Precipitation: 0.0 inch
Wind speed: 6.3 mph
Weather code: 1
```

## What this taught me

- How to call a REST API with query parameters using `requests`
- How to parse nested JSON into Python dictionaries
- How to handle API errors (`requests.RequestException`) and malformed data (`KeyError`, `TypeError`) separately
- See `notes.md` for API/JSON concept notes from building this
