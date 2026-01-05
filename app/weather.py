# API interaction logic
import os
import requests

def get_temperature(place):
    """
    Fetch current temperature for a given place using OpenWeatherMap API.
    Returns (temperature, error_message)
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")
    print(f"DEBUG: Using API key: {api_key}")
    if not api_key:
        return None, "API key not set. Please set the OPENWEATHER_API_KEY environment variable."
    url = f"https://api.openweathermap.org/data/2.5/weather?q={place}&appid={api_key}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()
        if response.status_code != 200 or "main" not in data:
            return None, data.get("message", "Failed to fetch temperature.")
        temp = data["main"]["temp"]
        return temp, None
    except Exception as e:
        return None, str(e)
