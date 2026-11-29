
from solution.schemas.ticket import (
    TicketAnalysisRequest,
    TicketAnalysis,
    TicketAnalysisResponse,
)

from solution.prompts.ticket_prompts import (
    get_ticket_analysis_prompt,
)

from solution.llm.provider_router import (
    generate_response,
)


def analyze_ticket(
    request: TicketAnalysisRequest,
) -> TicketAnalysisResponse:

    result = generate_response(
        system_prompt=get_ticket_analysis_prompt(),
        user_message=request.message,
        provider=request.provider,
        output_schema=TicketAnalysis,
    )

    return TicketAnalysisResponse(
        provider=result["provider"],
        model=result["model"],
        analysis=result["output"],
    )
