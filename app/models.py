from pydantic import BaseModel, Field


class Source(BaseModel):
    source: str
    content: str


class AssistantResponse(BaseModel):
    answer: str = Field(description="Final answer to the user")
    confidence: float = Field(
        description="Confidence score between 0 and 1"
    )
    sources: list[Source] = Field(
        default_factory=list
    )
    action_taken: str | None = None