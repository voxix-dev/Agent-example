import openai
import litellm
from .tools import ALL_TOOLS
from agents import (
    Agent,
    AsyncOpenAI,
    RunResult,
    OpenAIChatCompletionsModel,
    Runner,
    ModelSettings,
)
from backend.shared.schemas import RunContext


class AgentService:
    def __init__(self) -> None:
        self.agent = Agent(
            name="agent",
            model="litellm/groq/openai/gpt-oss-20b",
            model_settings=ModelSettings(
                extra_args={"fallbacks": ["openrouter/openai/gpt-oss-20b"], "reasoning_effort": "low"}
            ),
            tools=ALL_TOOLS,
            instructions="Obsługuj wyłącznie potęgowanie i pogodę w Polsce.",
        )

    async def ask(self, prompt: str, ctx: RunContext) -> RunResult:
        result = await Runner.run(
            starting_agent=self.agent,
            input=prompt,
            context=ctx,
        )
        return result
