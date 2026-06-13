import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={API_KEY}"
        f"&units=metric"
    )

    response = requests.get(url)

    data = response.json()

    if response.status_code != 200:
        return "Weather data not found."

    return f"""
Temperature: {data['main']['temp']}°C
Weather: {data['weather'][0]['description']}
Humidity: {data['main']['humidity']}%
"""