import requests

from config import (
    API_KEY,
    BASE_URL,
    ICON_URL,
    UNITS,
    IPINFO_TOKEN
)


class WeatherAPI:
    @staticmethod
    def get_current_weather(city):
        url = (f"{BASE_URL}/weather?q={city}&appid={API_KEY}&units=metric")
        return requests.get(url)

    @staticmethod
    def get_weather_icon(icon_code):
        url = f"{ICON_URL}/{icon_code}@4x.png"
        return requests.get(url)

    @staticmethod
    def get_forecast(city):
        url = (f"{BASE_URL}/forecast?q={city}&appid={API_KEY}&units={UNITS}")
        return requests.get(url)

    @staticmethod
    def get_current_location():
        url = (f"https://ipinfo.io/json?token={IPINFO_TOKEN}")
        return requests.get(url)

    @staticmethod
    def detect_city():
        response = WeatherAPI.get_current_location()
        if response.status_code != 200:
            return None
        data = response.json()

        return data["city"]

