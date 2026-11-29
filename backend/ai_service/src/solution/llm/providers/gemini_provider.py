
import httpx

from google import genai
from google.genai import types, errors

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


def get_gemini_client():

    try:

        return genai.Client(
            api_key=get_api_key("gemini"),
            http_options=types.HttpOptions(
                timeout=get_llm_timeout() * 1000
            ),
        )

    except (RuntimeError, ValueError) as exc:

        raise LLMConfigurationError(
            "Gemini configuration is invalid"
        ) from exc


def generate_gemini_response(
    system_prompt: str,
    user_message: str,
    output_schema: type[BaseModel] | None = None,
):

    try:

        model_name = get_model_name("gemini")

        config_parameters = {
            "system_instruction": system_prompt,
            "max_output_tokens": get_max_output_tokens(),
        }

        if output_schema is not None:

            config_parameters.update({
                "response_mime_type": "application/json",
                "response_json_schema": (
                    output_schema.model_json_schema()
                ),
            })

    except (RuntimeError, ValueError) as exc:

        raise LLMConfigurationError(
            "Gemini model configuration is invalid"
        ) from exc

    try:

        with get_gemini_client() as client:

            response = client.models.generate_content(
                model=model_name,
                contents=user_message,
                config=types.GenerateContentConfig(
                    **config_parameters
                ),
            )

            if not response.candidates:

                raise LLMOutputError(
                    "Gemini returned no response candidates"
                )

            finish_reason = response.candidates[0].finish_reason

            if finish_reason != types.FinishReason.STOP:

                raise LLMOutputError(
                    "Gemini did not return a complete response"
                )

            if not response.text or not response.text.strip():

                raise LLMOutputError(
                    "Gemini returned an empty response"
                )

            if output_schema is None:

                result = response.text

            else:

                result = output_schema.model_validate_json(
                    response.text
                )

            return {
                "provider": "gemini",
                "model": model_name,
                "output": result,
            }

    except ValidationError as exc:

        raise LLMOutputError(
            "Gemini returned invalid structured data"
        ) from exc

    except (errors.APIError, httpx.RequestError) as exc:

        raise LLMProviderError(
            "Gemini request failed"
        ) from exc
