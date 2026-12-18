import openai
import litellm

from agents import (
    Agent,
    AsyncOpenAI,
    RunResult,
    function_tool,
    OpenAIChatCompletionsModel,
    Runner,
    ModelSettings,
    set_tracing_disabled,
)
from dotenv import load_dotenv


agent = Agent(
    name="agent",
    model="litellm/groq/openai/gpt-oss-20b",
    model_settings=ModelSettings(
        extra_args={"fallbacks": ["openrouter/openai/gpt-oss-20b"], "reasoning_effort": "low"}
    ),
    tools=[power, get_weather],
    instructions="Obsługuj wyłącznie potęgowanie i pogodę w Polsce.",
)


set_tracing_disabled(disabled=True)


async def query_agent(prompt: str) -> RunResult:
    return await Runner.run(agent, prompt)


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
