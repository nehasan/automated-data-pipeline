API_CURRENT_MOCK = {
    "location": {
        "name": "Toronto",
        "region": "Ontario",
        "country": "Canada",
        "lat": 43.6667,
        "lon": -79.4167,
        "tz_id": "America/Toronto",
        "localtime_epoch": 1754505722,
        "localtime": "2025-08-06 14:42"
    },
    "current": {
        "last_updated_epoch": 1754505000,
        "last_updated": "2025-08-06 14:30",
        "temp_c": 24.1,
        "temp_f": 75.4,
        "is_day": 1,
        "condition": {
            "text": "Cloudy",
            "icon": "//cdn.weatherapi.com/weather/64x64/day/119.png",
            "code": 1006
        },
        "wind_mph": 9.2,
        "wind_kph": 14.8,
        "wind_degree": 92,
        "wind_dir": "E",
        "pressure_mb": 1027.0,
        "pressure_in": 30.34,
        "precip_mm": 0.0,
        "precip_in": 0.0,
        "humidity": 83,
        "cloud": 0,
        "feelslike_c": 25.9,
        "feelslike_f": 78.7,
        "windchill_c": 23.5,
        "windchill_f": 74.2,
        "heatindex_c": 25.4,
        "heatindex_f": 77.6,
        "dewpoint_c": 19.0,
        "dewpoint_f": 66.3,
        "vis_km": 14.0,
        "vis_miles": 8.0,
        "uv": 5.6,
        "gust_mph": 10.6,
        "gust_kph": 17.0,
        "short_rad": 644.05,
        "diff_rad": 138.27,
        "dni": 1141.57,
        "gti": 478.5
    }
}


def mock_fetch_current_data():
    print(API_CURRENT_MOCK)
    return API_CURRENT_MOCK


def mock_fetch_forecast_data():
    return "Forecast"


'''
{'location': {'name': 'Toronto', 'region': 'Ontario', 'country': 'Canada', 'lat': 43.6667, 'lon': -79.4167, 'tz_id': 'America/Toronto', 'localtime_epoch': 1754505722, 'localtime': '2025-08-06 14:42'}, 'current': {'last_updated_epoch': 1754505000, 'last_updated': '2025-08-06 14:30', 'temp_c': 24.1, 'temp_f': 75.4, 'is_day': 1, 'condition': {'text': 'Cloudy', 'icon': '//cdn.weatherapi.com/weather/64x64/day/119.png', 'code': 1006}, 'wind_mph': 9.2, 'wind_kph': 14.8, 'wind_degree': 92, 'wind_dir': 'E', 'pressure_mb': 1027.0, 'pressure_in': 30.34, 'precip_mm': 0.0, 'precip_in': 0.0, 'humidity': 83, 'cloud': 0, 'feelslike_c': 25.9, 'feelslike_f': 78.7, 'windchill_c': 23.5, 'windchill_f': 74.2, 'heatindex_c': 25.4, 'heatindex_f': 77.6, 'dewpoint_c': 19.0, 'dewpoint_f': 66.3, 'vis_km': 14.0, 'vis_miles': 8.0, 'uv': 5.6, 'gust_mph': 10.6, 'gust_kph': 17.0, 'short_rad': 644.05, 'diff_rad': 138.27, 'dni': 1141.57, 'gti': 478.5}}
{
  "location": {
    "name": "Toronto",
    "region": "Ontario",
    "country": "Canada",
    "lat": 43.6667,
    "lon": -79.4167,
    "tz_id": "America/Toronto",
    "localtime_epoch": 1754505722,
    "localtime": "2025-08-06 14:42"
  },
  "current": {
    "last_updated_epoch": 1754505000,
    "last_updated": "2025-08-06 14:30",
    "temp_c": 24.1,
    "temp_f": 75.4,
    "is_day": 1,
    "condition": {
      "text": "Cloudy",
      "icon": "//cdn.weatherapi.com/weather/64x64/day/119.png",
      "code": 1006
    },
    "wind_mph": 9.2,
    "wind_kph": 14.8,
    "wind_degree": 92,
    "wind_dir": "E",
    "pressure_mb": 1027.0,
    "pressure_in": 30.34,
    "precip_mm": 0.0,
    "precip_in": 0.0,
    "humidity": 83,
    "cloud": 0,
    "feelslike_c": 25.9,
    "feelslike_f": 78.7,
    "windchill_c": 23.5,
    "windchill_f": 74.2,
    "heatindex_c": 25.4,
    "heatindex_f": 77.6,
    "dewpoint_c": 19.0,
    "dewpoint_f": 66.3,
    "vis_km": 14.0,
    "vis_miles": 8.0,
    "uv": 5.6,
    "gust_mph": 10.6,
    "gust_kph": 17.0,
    "short_rad": 644.05,
    "diff_rad": 138.27,
    "dni": 1141.57,
    "gti": 478.5
  }
}
'''
