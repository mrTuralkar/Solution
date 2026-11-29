
from solution.schemas.chat import (
    ChatRequest,
    ChatResponse,
)

from solution.prompts.chat_prompts import (
    get_chat_system_prompt,
)

from solution.llm.provider_router import (
    generate_response,
)


def chat(request: ChatRequest) -> ChatResponse:

    system_prompt = get_chat_system_prompt()

    result = generate_response(
        system_prompt=system_prompt,
        user_message=request.message,
        provider=request.provider,
    )

    return ChatResponse(
        provider=result["provider"],
        model=result["model"],
        answer=result["output"],
    )
