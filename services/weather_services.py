import requests


def get_coordinates(city: str):
    """Get latitude and longitude for a city."""

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "results" not in data:
        return None

    result = data["results"][0]

    return {
        "latitude": result["latitude"],
        "longitude": result["longitude"],
        "name": result["name"],
        "country": result.get("country", "")
    }


def get_weather(city: str):

    location = get_coordinates(city)

    if location is None:
        return f"Could not find '{city}'."

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }

    response = requests.get(url, params=params)
    weather = response.json()["current"]

    return {
        "city": location["name"],
        "country": location["country"],
        "temperature": weather["temperature_2m"],
        "humidity": weather["relative_humidity_2m"],
        "wind_speed": weather["wind_speed_10m"]
    }


if __name__ == "__main__":

    print(get_weather("Delhi"))