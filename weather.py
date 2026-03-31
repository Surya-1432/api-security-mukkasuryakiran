import os
import requests

# Optional dotenv support; if missing package, continue and rely on env var already set.
try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

if load_dotenv:
    load_dotenv()

# Get API key and trim accidental spaces/quotes (common .env formatting issue)
API_KEY = os.getenv("API_KEY", "").strip().strip('"').strip("'")

if not API_KEY:
    API_KEY = input("API_KEY not found in environment. Enter your OpenWeatherMap API key: ").strip()

if not API_KEY:
    raise ValueError("API key missing! Please set API_KEY in .env or environment variables.")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)

        if response.status_code == 200:
            data = response.json()
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            return f"{temp}°C, {desc}"

        elif response.status_code == 429:
           
            return "Too many requests (429). Please wait 60 seconds and retry."

        elif response.status_code == 401:
            
            err = response.json().get("message", "Unauthorized")
            return f"Unauthorized (401): {err}. Check API_KEY in .env."

        elif response.status_code == 404:
            return "City not found."

        else:
            return f"Error: {response.status_code}"

    except requests.exceptions.RequestException:
        return "Network error."


if __name__ == "__main__":
    city = input("Enter city name: ")

    
    result = get_weather(city)
    print(result)