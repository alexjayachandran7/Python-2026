#!/usr/bin/env python3
"""Weather program using Open-Meteo API (no API key required)."""

import urllib.request
import urllib.parse
import json
import sys


def get_coordinates(city: str) -> tuple[float, float, str]:
    """Geocode a city name to lat/lon using Open-Meteo geocoding API."""
    params = urllib.parse.urlencode({"name": city, "count": 1, "language": "en", "format": "json"})
    url = f"https://geocoding-api.open-meteo.com/v1/search?{params}"
    with urllib.request.urlopen(url, timeout=10) as resp:
        data = json.loads(resp.read())
    results = data.get("results")
    if not results:
        raise ValueError(f"City not found: {city}")
    r = results[0]
    label = f"{r['name']}, {r.get('admin1', '')}, {r.get('country', '')}".strip(", ")
    return r["latitude"], r["longitude"], label


def get_weather(lat: float, lon: float) -> dict:
    """Fetch current weather and daily forecast from Open-Meteo."""
    params = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,wind_speed_10m,weather_code",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum",
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
        "timezone": "auto",
        "forecast_days": 5,
    })
    url = f"https://api.open-meteo.com/v1/forecast?{params}"
    with urllib.request.urlopen(url, timeout=10) as resp:
        return json.loads(resp.read())


WMO_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Icy fog",
    51: "Light drizzle", 53: "Drizzle", 55: "Heavy drizzle",
    61: "Light rain", 63: "Rain", 65: "Heavy rain",
    71: "Light snow", 73: "Snow", 75: "Heavy snow",
    80: "Rain showers", 81: "Rain showers", 82: "Violent rain showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail", 99: "Thunderstorm with heavy hail",
}


def describe(code: int) -> str:
    return WMO_CODES.get(code, f"Unknown ({code})")


def print_weather(city: str) -> None:
    print(f"\nFetching weather for: {city}")
    lat, lon, label = get_coordinates(city)
    data = get_weather(lat, lon)

    cur = data["current"]
    print(f"\n{'='*50}")
    print(f"  {label}")
    print(f"{'='*50}")
    print(f"  Condition:    {describe(cur['weather_code'])}")
    print(f"  Temperature:  {cur['temperature_2m']}°C (feels like {cur['apparent_temperature']}°C)")
    print(f"  Humidity:     {cur['relative_humidity_2m']}%")
    print(f"  Wind:         {cur['wind_speed_10m']} km/h")
    print(f"  Precipitation:{cur['precipitation']} mm")

    daily = data["daily"]
    print(f"\n  5-Day Forecast:")
    print(f"  {'Date':<12} {'Condition':<22} {'High':>6} {'Low':>6} {'Rain':>8}")
    print(f"  {'-'*58}")
    for i in range(len(daily["time"])):
        print(
            f"  {daily['time'][i]:<12} "
            f"{describe(daily['weather_code'][i]):<22} "
            f"{daily['temperature_2m_max'][i]:>5}°C "
            f"{daily['temperature_2m_min'][i]:>5}°C "
            f"{daily['precipitation_sum'][i]:>6}mm"
        )
    print()


def main() -> None:
    if len(sys.argv) > 1:
        cities = sys.argv[1:]
    else:
        cities = [input("Enter city name: ").strip()]

    for city in cities:
        try:
            print_weather(city)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
        except Exception as e:
            print(f"Failed to fetch weather for '{city}': {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
