# APIs and JSON Notes

## What is an API?

An API is a way for two programs to communicate. This project asks Open-Meteo
for live weather data and receives a response that Python can process.

## What is an API endpoint?

An endpoint is a specific web address where an API accepts requests. This
project uses `https://api.open-meteo.com/v1/forecast`.

## What is a GET request?

A GET request asks an API to return information. The project sends a GET
request with location, weather fields, and preferred units as parameters.

## What is JSON?

JSON is a text format for structured data. JSON objects become Python
dictionaries, and JSON arrays become Python lists.

## What does `response.json()` do?

It converts the API's JSON response into Python dictionaries and lists.

## How do you access a nested JSON value?

Use a key for each level. For example,
`data["current"]["temperature_2m"]` retrieves the current temperature.

## What does status code 200 mean?

It means the request succeeded. `response.raise_for_status()` raises an error
for unsuccessful responses so the program can handle the problem.
