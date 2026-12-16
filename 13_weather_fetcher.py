import requests
from datetime import datetime

API_URL = "https://api.open-meteo.com/v1/forecast"


def get_weather(city, latitude, longitude):
    parameters = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "auto"
    }

    try:
        response = requests.get(
            API_URL,
            params=parameters,
            timeout=10
        )
        response.raise_for_status()
        weather = response.json()["current"]

        print("\n====== WEATHER REPORT ======")
        print("City:", city)
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind speed:", weather["wind_speed_10m"], "km/h")
        print("Retrieved:", datetime.now())

        return weather

    except requests.RequestException as error:
        print("Connection error:", error)

    except (KeyError, ValueError) as error:
        print("Data processing error:", error)


if __name__ == "__main__":
    city = input("Enter city name: ")
    latitude = float(input("Enter latitude: "))
    longitude = float(input("Enter longitude: "))

    get_weather(city, latitude, longitude)


        