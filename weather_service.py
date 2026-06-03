import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def fetch_weather(city: str):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "imperial"
    }

    response = requests.get(BASE_URL, params=params)
    if response.status_code != 200:
        return None
    
    data = response.json()

    return {
        "city": data["name"],
        "temperature_f": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"]
        

    }