import requests
from agents import function_tool


@function_tool
def power(x: float, y: float) -> float:
    """Oblicza x podniesione do potęgi y.

    Args:
        x: Podstawa potęgi.
        y: Wykładnik potęgi.
    """
    print(f"Wywołuję narzędzie power z parametrami: x={x}, y={y}")
    return x**y


@function_tool
def get_weather(latitude: float, longitude: float) -> int | float:
    """Pobiera aktualną temperaturę dla podanych współrzędnych w stopniach Celsjusza.

    Args:
        latitude: Szerokość geograficzna.
        longitude: Długość geograficzna.
    """
    print(f"Wywołuję narzędzie get_weather z parametrami: lat.={latitude}, long.={longitude}")
    response = requests.get(
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}&longitude={longitude}&"
        f"current=temperature_2m,wind_speed_10m&"
        f"hourly=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )
    data = response.json()
    return data["current"]["temperature_2m"]
