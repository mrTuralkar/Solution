
from pydantic import BaseModel

from solution.core.config import get_default_provider

from solution.llm.exceptions import LLMConfigurationError

from solution.llm.providers.openai_provider import (
    generate_openai_response,
)

from solution.llm.providers.gemini_provider import (
    generate_gemini_response,
)


PROVIDERS = {
    "openai": generate_openai_response,
    "gemini": generate_gemini_response,
}


def generate_response(
    system_prompt: str,
    user_message: str,
    provider: str | None = None,
    output_schema: type[BaseModel] | None = None,
):

    selected_provider = (
        provider or get_default_provider()
    )

    provider_function = PROVIDERS.get(
        selected_provider
    )

    if provider_function is None:

        raise LLMConfigurationError(
            "Unsupported LLM provider"
        )

    return provider_function(
        system_prompt=system_prompt,
        user_message=user_message,
        output_schema=output_schema,
    )
