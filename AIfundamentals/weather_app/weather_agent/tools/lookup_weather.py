import requests
from ..config import FORECAST_URL, GEOCODE_URL, WEATHER_REQUEST_TIMEOUT


WEATHER_CODE_MAPPING = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm (slight or moderate)",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail"
}

def weather_lookup(location:str)->str:
    try:
        geo = requests.get(GEOCODE_URL, params={"name": location,"count": 1}, timeout=WEATHER_REQUEST_TIMEOUT)
        geo.raise_for_status()
        matches = geo.json().get("results", [])
        if not matches:
            raise ValueError(f"No geocoding results found for location: {location}")

        place = matches[0]
        lat, lon = place["latitude"], place["longitude"]
        label  = ", ".join(part for part in [place.get("name"), place.get("admin1"), place.get("country")] if part)

        forecast = requests.get(
            FORECAST_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current": "temperature_2m,weather_code,wind_speed_10m",
            },
            timeout=WEATHER_REQUEST_TIMEOUT,
        )
        if forecast.status_code == 503:
            return "The weather service is temporarily unavailable. Please try again shortly."
        forecast.raise_for_status()
        current  = forecast.json().get("current", {})
        temperature = current.get("temperature_2m", "N/A")
        weather_code = current.get("weather_code", "N/A")
        wind_speed = current.get("wind_speed_10m", f"N/A")
        sky_condition = WEATHER_CODE_MAPPING.get(weather_code, f"Unknown weather code: {weather_code}")
        wind_note = f"Wind speed is {wind_speed} m/s" if wind_speed != "N/A" else "Wind speed data not available"
        return f"The current weather in {label} is {temperature}°C with {sky_condition}. {wind_note}."
    except requests.RequestException as e:
        return f"An error occurred while fetching weather data: {e}"
    except ValueError as ve:
        return str(ve)
