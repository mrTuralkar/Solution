
from fastapi import FastAPI

from solution.api.v1.documents import router as documents_router

from solution.api.v1.chat import (
    router as chat_router,
)

from solution.api.v1.ticket_analysis import (
    router as ticket_analysis_router,
)

from solution.api.v1.rag import (
    router as rag_router,
)

app = FastAPI(
    title="Solution AI Platform",
    description="Enterprise AI Knowledge and Workflow Copilot",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check():

    return {
        "status": "healthy",
        "service": "ai-platform",
    }


app.include_router(
    documents_router,
    prefix="/api/v1",
)

app.include_router(
    chat_router,
    prefix="/api/v1",
)

app.include_router(
    ticket_analysis_router,
    prefix="/api/v1",
)

app.include_router(
    rag_router,
    prefix="/api/v1",
)