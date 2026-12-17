import requests
import os
import asyncio
from dotenv import load_dotenv
from agents import (
    Agent,
    AsyncOpenAI,
    function_tool,
    OpenAIChatCompletionsModel,
    Runner,
    set_tracing_disabled,
)
import openai


async def main():
    load_dotenv()
    api_key = os.getenv('GROK_API_KEY')

    if not api_key:
        raise ValueError("API_KEY is not set")
    set_tracing_disabled(disabled=True)

    client = AsyncOpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

    agent = Agent(
        name="agent",
        model=OpenAIChatCompletionsModel(model="openai/gpt-oss-120b", openai_client=client),
        tools=[power],
        instructions="Jesteś pomocnym agentem.")

    query = "Oblicz 7^0.123"
    try:
        result = await Runner.run(agent, query)
    except openai.PermissionDeniedError as e:
        print(e)
        exit(1)
    print_run(result)


def print_run(response):
    print("\n--- Agent response ---")
    print(response.final_output)

    usage = response.context_wrapper.usage

    print("\n--- Token usage ---")
    print("LLM calls:", usage.requests)
    print("Input tokens:", usage.input_tokens)
    print("Output tokens:", usage.output_tokens)

    print("\n--- Agent steps ---")
    for i, item in enumerate(response.new_items, 1):
        print(f"\nStep {i}: {item.type}")
        print(item.raw_item)


@function_tool
def power(x: float, y: float) -> float:
    """Oblicza x podniesione do potęgi y.

    Args:
        x: Podstawa potęgi.
        y: Wykładnik potęgi.
    """
    print(f"Wywołuję narzędzie power z parametrami: x={x}, y={y}")
    return x ** y

@function_tool
def get_weather(latitude: float, longitude: float):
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
        f"hourly=temperature_2m,relative_humidity_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']


if __name__ == "__main__":
    asyncio.run(main())
