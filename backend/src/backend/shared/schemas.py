from dataclasses import dataclass
from pydantic import BaseModel, ConfigDict, Field, field_validator
from backend.agent.tool_registry import TOOL_REGISTRY
from agents import RunResult


@dataclass(frozen=True)
class RunContext:
    enabled_tool_ids: frozenset[str]

    @classmethod
    def from_requested_tool_ids(
        cls,
        requested_ids: frozenset[str] | list[str],
    ) -> "RunContext":
        unknown = requested_ids - TOOL_REGISTRY.keys()
        if unknown:
            raise ValueError(f"Unknown tool IDs: {', '.join(sorted(unknown))}")

        return cls(enabled_tool_ids=frozenset(requested_ids))


class AskRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=8000)
    tools: list[str] = Field(default_factory=list)

    @field_validator("tools")
    @classmethod
    def validate_tool_ids(cls, ids: frozenset[str]) -> frozenset[str]:
        RunContext.from_requested_tool_ids(ids)
        return ids


class AskResponse(BaseModel):
    answer: str
