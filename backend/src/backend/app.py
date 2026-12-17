import os
import sys
import asyncio
from .client import query_agent
from agents import RunResult


def main() -> None:
    asyncio.run(app())


async def app() -> None:
    query = "Oblicz 7^0.123"
    debug_print_run(await query_agent(query))


def debug_print_run(response: RunResult) -> None:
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
