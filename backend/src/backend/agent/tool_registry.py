from .tools import weather, power

TOOL_REGISTRY = {
    "weather": weather,
    "power": power,
}

ALL_TOOLS = list(TOOL_REGISTRY.values())
