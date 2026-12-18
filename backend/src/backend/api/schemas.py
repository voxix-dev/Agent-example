from pydantic import BaseModel, ConfigDict, Field


class AskRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    prompt: str = Field(min_length=1, max_length=8000)
    tools: [str] = Field(default_factory=list)


class AskResponse(BaseModel):
    answer: str
