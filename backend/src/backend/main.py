import os
import sys

import openai
from agents import (
    Agent,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Runner,
    RunResult,
    set_tracing_disabled,
)
from dotenv import load_dotenv

from .tools import power


async def app() -> None:
    load_dotenv()
    api_key = os.getenv("GROK_API_KEY")

    if not api_key:
        raise ValueError("API_KEY is not set")
    set_tracing_disabled(disabled=True)

    client = AsyncOpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

    agent = Agent(
        name="agent",
        model=OpenAIChatCompletionsModel(model="openai/gpt-oss-120b", openai_client=client),
        tools=[power],
        instructions="Jesteś pomocnym agentem.",
    )

    query = "Oblicz 7^0.123"
    try:
        result: RunResult = await Runner.run(agent, query)
    except openai.PermissionDeniedError as e:
        print(e)
        sys.exit(1)
    print_run(result)


def print_run(response: RunResult) -> None:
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
