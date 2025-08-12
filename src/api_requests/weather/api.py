import requests
import json

API_KEY = '079247d7d47f424b96c143604252907'
API_BASE_URL = 'https://api.weatherapi.com/v1'


def fetch_current_data():
    try:
        URL = f"{API_BASE_URL}/current.json?key={API_KEY}&q=Toronto"
        response = requests.get(URL)
        # Raise an exception if fails
        response.raise_for_status()
        response = response.json()
        print(response)
        print(json.dumps(response, indent=2))
        print('Weather current data fetched successfully')
        return response
    except requests.exceptions.RequestException as e:
        print(f"Fetching weather current data failed due to {e}!")
        raise


def fetch_forecast_data():
    try:
        URL = f"{API_BASE_URL}/forecast.json?key={API_KEY}&q=Toronto&days=1&aqi=no&alerts=no"
        response = requests.get(URL)
        # Raise an exception if fails
        response.raise_for_status()
        response = response.json()
        print(json.dumps(response, indent=2))
        print('Weather forecast data fetched successfully')
        return response
    except requests.exceptions.RequestException as e:
        print(f"Fetching weather forecast data failed due to {e}!")
        raise
