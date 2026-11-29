
from fastapi import APIRouter, HTTPException

from solution.schemas.rag import (
    RAGRequest,
    RAGResponse,
)

from solution.services import rag_service

from solution.llm.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
    LLMOutputError,
)

router = APIRouter(
    prefix="/rag",
    tags=["Knowledge Assistant"],
)

@router.post(
    "/query",
    response_model=RAGResponse,
)
def query_knowledge(request: RAGRequest):

    try:

        return rag_service.query_knowledge(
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
            detail="AI provider returned invalid output",
        )