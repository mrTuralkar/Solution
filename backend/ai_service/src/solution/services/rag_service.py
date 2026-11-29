
from solution.schemas.rag import (
    RAGRequest,
    RAGResponse,
    RAGSource,
)

from solution.rag.retrieval.keyword_retriever import (
    retrieve_documents,
)


from solution.rag.generation.context_builder import (
    build_context,
)

from solution.prompts.rag_prompts import (
    get_rag_system_prompt,
    build_rag_user_prompt,
)

from solution.llm.provider_router import (
    generate_response,
)

def query_knowledge(
    request: RAGRequest,
) -> RAGResponse:

    documents = retrieve_documents(
        question=request.question,
        top_k=request.top_k,
    )

    if not documents:

        return RAGResponse(
            question=request.question,
            answer=(
                "The requested information is not "
                "available in the knowledge base."
            ),
            sources=[],
        )

    context = build_context(documents)

    user_prompt = build_rag_user_prompt(
        question=request.question,
        context=context,
    )

    result = generate_response(
        system_prompt=get_rag_system_prompt(),
        user_message=user_prompt,
        provider=request.provider,
    )

    sources = [
        RAGSource(
            document_id=document["id"],
            title=document["title"],
            department=document["department"],
            score=document["score"],
        )
        for document in documents
    ]

    return RAGResponse(
        question=request.question,
        answer=result["output"],
        provider=result["provider"],
        model=result["model"],
        sources=sources,
    )