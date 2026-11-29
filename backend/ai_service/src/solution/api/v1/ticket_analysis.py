
from fastapi import APIRouter, HTTPException

from solution.schemas.ticket import (
    TicketAnalysisRequest,
    TicketAnalysisResponse,
)

from solution.services import (
    ticket_analysis_service,
)

from solution.llm.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
    LLMOutputError,
)


router = APIRouter(
    prefix="/tickets",
    tags=["AI Ticket Analysis"],
)


@router.post(
    "/analyze",
    response_model=TicketAnalysisResponse,
)
def analyze_ticket(
    request: TicketAnalysisRequest,
):

    try:

        return ticket_analysis_service.analyze_ticket(
            request
        )

    except LLMConfigurationError:

        raise HTTPException(
            status_code=503,
            detail="AI provider is not configured",
        )

    except LLMProviderError:

        raise HTTPException(
            status_code=502,
            detail="AI provider request failed",
        )

    except LLMOutputError:

        raise HTTPException(
            status_code=502,
            detail="Ticket analysis response was invalid",
        )
