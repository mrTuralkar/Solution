
from fastapi import APIRouter, HTTPException

from solution.schemas.chat import (
    ChatRequest,
    ChatResponse,
)

from solution.services import chat_service

from solution.llm.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
    LLMOutputError,
)


router = APIRouter(
    prefix="/chat",
    tags=["AI Chat"],
)


@router.post(
    "",
    response_model=ChatResponse,
)
def chat(request: ChatRequest):

    try:

        return chat_service.chat(request)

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
            detail="AI provider returned an invalid response",
        )
