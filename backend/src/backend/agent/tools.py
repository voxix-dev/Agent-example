from backend.shared.schemas import RunContext
from typing import Callable, Any, cast
from agents import function_tool, RunContextWrapper, Tool, AgentBase
import requests


def _tool_enabled(
    tool_id: str,
) -> Callable[[RunContextWrapper[Any], AgentBase[Any]], bool]:
    def enabled(ctx: RunContextWrapper[Any], _agent: AgentBase[Any]) -> bool:
        run_context = cast(RunContext, ctx.context)
        return tool_id in run_context.enabled_tool_ids

    return enabled


def get_context_tools(
    requested_ids: frozenset[str] | list[str],
) -> RunContext:
    unknown = requested_ids - TOOL_REGISTRY.keys()
    if unknown:
        raise ValueError(f"Unknown tool IDs: {', '.join(sorted(unknown))}")

    return RunContext(enabled_tool_ids=frozenset(requested_ids))


@function_tool(is_enabled=_tool_enabled("power"))
def power(x: float, y: float) -> float:
    """Oblicza x podniesione do potęgi y.

    Args:
        x: Podstawa potęgi.
        y: Wykładnik potęgi.
    """
    print(f"Wywołuję narzędzie power z parametrami: x={x}, y={y}")
    return x**y


@function_tool(is_enabled=_tool_enabled("weather"))
def weather(latitude: float, longitude: float) -> int | float:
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
+        , timeout=(3.05, 10)
    )
    data = response.json()
    return data["current"]["temperature_2m"]


TOOL_REGISTRY = {
    "weather": weather,
    "power": power,
}

ALL_TOOLS: list[Tool] = list(TOOL_REGISTRY.values())
