
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)

from solution.schemas.chat import ProviderName

class RAGRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    question: str = Field(
        min_length=3,
        max_length=4000,
    )

    provider: ProviderName | None = None

    top_k: int = Field(
        default=3,
        ge=1,
        le=5,
    )

class RAGSource(BaseModel):

    document_id: str

    title: str

    department: str

    score: int

class RAGResponse(BaseModel):

    question: str

    answer: str

    provider: ProviderName | None = None

    model: str | None = None

    sources: list[RAGSource]