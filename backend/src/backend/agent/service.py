import openai
import litellm
from .tool_registry import ALL_TOOLS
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

    def _debug_print_run(response: RunResult) -> None:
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
