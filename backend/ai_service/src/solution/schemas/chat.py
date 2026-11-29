
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


ProviderName = Literal["openai", "gemini"]


class ChatRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    message: str = Field(
        min_length=1,
        max_length=4000,
    )

    provider: ProviderName | None = None


class ChatResponse(BaseModel):

    provider: ProviderName

    model: str

    answer: str
