"""Resilient LLM model with automatic retries and fallback models."""

from collections.abc import AsyncGenerator
import logging
from typing import Optional

from google.adk.models import BaseLlm, Gemini, LlmRequest, LlmResponse
from google.genai import types
from pydantic import ConfigDict, Field, model_validator

logger = logging.getLogger(__name__)

# TODO (Section 3): Define default primary model, fallback models, fallback message, and retryable HTTP status codes.
DEFAULT_PRIMARY_MODEL: str = ""
DEFAULT_FALLBACK_MODELS: list[str] = []
DEFAULT_FALLBACK_MESSAGE: str = ""
DEFAULT_RETRY_HTTP_STATUS_CODES: list[int] = []


class ResilientModel(BaseLlm):
    """A resilient LLM implementation that wraps multiple candidate models.

    It sequentially attempts each model in order. If a model encounters an error
    prior to producing any output chunks, it logs a warning and falls back to
    the next model in the chain. If an error occurs after output streaming has
    commenced, the exception is re-raised. If all models fail, a friendly
    fallback response is returned.
    """

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
    )

    model: str = "resilient-model"
    models: list[BaseLlm] = Field(default_factory=list)
    fallback_message: str = DEFAULT_FALLBACK_MESSAGE

    @model_validator(mode="after")
    def _sync_model_name(self) -> "ResilientModel":
        """Synchronize the model name with the primary candidate model if default."""
        # TODO (Section 3): Sync self.model with self.models[0].model when using the default name.
        return self

    async def generate_content_async(
        self, llm_request: LlmRequest, stream: bool = False
    ) -> AsyncGenerator[LlmResponse, None]:
        """Generates content for a single model turn, falling back to secondary models if needed."""
        # TODO (Section 3): Iterate over self.models, deep-copy llm_request, handle pre-yield vs mid-stream errors,
        # and yield a final fallback LlmResponse if all candidate models fail.
        raise NotImplementedError("TODO (Section 3): Implement ResilientModel.generate_content_async")
        if False:  # pragma: no cover - keeps method as an async generator
            yield


def get_resilient_model(
    primary_model: str = DEFAULT_PRIMARY_MODEL,
    fallback_models: Optional[list[str]] = None,
    fallback_message: Optional[str] = None,
) -> ResilientModel:
    """Factory function creating a ResilientModel with retries and fallback models."""
    # TODO (Section 3): Build candidate model list, configure types.HttpRetryOptions,
    # instantiate Gemini models, and return ResilientModel.
    raise NotImplementedError("TODO (Section 3): Implement get_resilient_model")
