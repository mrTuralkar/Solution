
import logging

from openai import OpenAI, OpenAIError

from pydantic import BaseModel, ValidationError

from solution.core.config import (
    get_api_key,
    get_model_name,
    get_llm_timeout,
    get_max_output_tokens,
)

from solution.llm.exceptions import (
    LLMConfigurationError,
    LLMProviderError,
    LLMOutputError,
)


logger = logging.getLogger(__name__)


def get_openai_client():

    try:

        return OpenAI(
            api_key=get_api_key("openai"),
            timeout=get_llm_timeout(),
            max_retries=2,
        )

    except (RuntimeError, ValueError) as exc:

        raise LLMConfigurationError(
            "OpenAI configuration is invalid"
        ) from exc


def generate_openai_response(
    system_prompt: str,
    user_message: str,
    output_schema: type[BaseModel] | None = None,
):

    try:

        model_name = get_model_name("openai")
        max_tokens = get_max_output_tokens()

    except (RuntimeError, ValueError) as exc:

        raise LLMConfigurationError(
            "OpenAI model configuration is invalid"
        ) from exc

    try:

        with get_openai_client() as client:

            request_parameters = {
                "model": model_name,
                "instructions": system_prompt,
                "input": user_message,
                "max_output_tokens": max_tokens,
                "store": False,
            }

            if output_schema is None:

                response = client.responses.create(
                    **request_parameters
                )

                result = response.output_text

            else:

                response = client.responses.parse(
                    **request_parameters,
                    text_format=output_schema,
                )

                result = response.output_parsed

            if response.status != "completed" or not result:
                logger.warning(
                    "OpenAI returned unusable output: model=%s status=%s incomplete_reason=%s",
                    model_name,
                    response.status,
                    getattr(response.incomplete_details, "reason", None),
                )
                raise LLMOutputError(
                    "OpenAI did not return a complete response"
                )

            return {
                "provider": "openai",
                "model": model_name,
                "output": result,
            }

    except ValidationError as exc:
        logger.warning("OpenAI returned invalid structured data: model=%s", model_name)
        raise LLMOutputError(
            "OpenAI returned invalid structured data"
        ) from exc

    except OpenAIError as exc:
        logger.warning(
            "OpenAI request failed: model=%s error=%s status=%s code=%s request_id=%s",
            model_name,
            type(exc).__name__,
            getattr(exc, "status_code", None),
            getattr(exc, "code", None),
            getattr(exc, "request_id", None),
        )
        raise LLMProviderError(
            "OpenAI request failed"
        ) from exc
