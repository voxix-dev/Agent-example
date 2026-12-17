import openai
import logging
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

from .tools import power, get_weather

agent = Agent(
    name="agent",
    model="litellm/groq/openai/gpt-oss-20b",
    model_settings=ModelSettings(
        extra_args={"fallbacks": ["openrouter/openai/gpt-oss-20b"], "reasoning_effort": "low"}
    ),
    tools=[power, get_weather],
    instructions="Obsługuj wyłącznie potęgowanie i pogodę w Polsce.",
)

load_dotenv()

litellm.suppress_debug_info = True
logging.getLogger("LiteLLM").setLevel(logging.ERROR)

set_tracing_disabled(disabled=True)


async def query_agent(prompt: str) -> RunResult:
    return await Runner.run(agent, prompt)
