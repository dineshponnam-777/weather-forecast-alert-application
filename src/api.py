import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

def fetch_weather(city):

    print("Loaded API Key:", API_KEY)

    url = (
        f"https://api.openweathermap.org/data/2.5/forecast?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url)

    print("Status Code:", response.status_code)

    if response.status_code != 200:
        print("API Response:", response.text)
        raise Exception("API Error")

    return response.json()