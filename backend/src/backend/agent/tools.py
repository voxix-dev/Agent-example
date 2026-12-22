from __future__ import annotations
from typing import Optional, TYPE_CHECKING
from collections.abc import Callable
from agents import function_tool, RunContextWrapper, Agent
import requests

def _tool_enabled(
    tool_id: str,
) -> Callable[[RunContextWrapper[RunContext], Agent[RunContext]], bool]:
    return lambda ctx, _agent: tool_id in ctx.context.enabled_tool_ids


@function_tool
def power(x: float, y: float, is_enabled: Optional[bool] = _tool_enabled("power")) -> float:
    """Oblicza x podniesione do potęgi y.

    Args:
        x: Podstawa potęgi.
        y: Wykładnik potęgi.
    """
    print(f"Wywołuję narzędzie power z parametrami: x={x}, y={y}")
    return x**y


@function_tool
def weather(latitude: float, longitude: float, is_enabled: bool = _tool_enabled("weather")) -> int | float:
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
