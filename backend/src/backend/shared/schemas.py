from dataclasses import dataclass
from pydantic import BaseModel, ConfigDict, Field, field_validator
from agents import RunResult


@dataclass(frozen=True)
class RunContext:
    enabled_tool_ids: frozenset[str]


class AskRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=8000)
    tools: list[str] = Field(default_factory=list)


class AskResponse(BaseModel):
    answer: str
