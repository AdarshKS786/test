import requests
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Get your API key
api_key = os.getenv("OPENWEATHER_API_KEY")

# Safety check
if not api_key or api_key == "your_actual_key_here":
    print("⚠️ Please update your .env file with a real OpenWeather API key.")
    exit()

# API request setup
url = "https://api.openweathermap.org/data/2.5/weather"
params = {"q": "Shimoga", "appid": api_key, "units": "metric"}

# Send request
response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()
    print("✅ City:", data["name"])
    print("🌤 Weather:", data["weather"][0]["description"])
    print("🌡 Temperature:", data["main"]["temp"], "°C")
else:
    print("Error:", response.status_code, response.text)
