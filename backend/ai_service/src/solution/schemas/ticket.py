
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from solution.schemas.chat import ProviderName


class TicketAnalysisRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    message: str = Field(
        min_length=5,
        max_length=4000,
    )

    provider: ProviderName | None = None


class TicketAnalysis(BaseModel):

    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "IT",
        "HR",
        "Finance",
        "Other",
    ]

    priority: Literal[
        "low",
        "medium",
        "high",
    ]

    summary: str


class TicketAnalysisResponse(BaseModel):

    provider: ProviderName

    model: str

    analysis: TicketAnalysis
