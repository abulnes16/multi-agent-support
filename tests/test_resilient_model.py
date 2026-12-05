"""Unit tests for ResilientModel and get_resilient_model."""

from collections.abc import AsyncGenerator
import unittest

from google.adk.models import BaseLlm, LlmRequest, LlmResponse

from support_app.agents.billing_support.agent import billing_support_agent
from support_app.agents.root_agent import root_agent
from support_app.agents.technical_support.agent import technical_support_agent
from support_app.agents.triage_agent.agent import triage_agent
from support_app.models import ResilientModel, get_resilient_model


class MockLlm(BaseLlm):
    """Mock LLM implementation for testing fallback behavior."""

    responses_to_yield: list[LlmResponse] = []
    fail_before_yield: bool = False
    fail_after_yield: bool = False
    failure_exception: Exception = RuntimeError("API connection failure")
    generate_calls: list[LlmRequest] = []

    def __init__(
        self,
        model: str,
        responses: list[LlmResponse] | None = None,
        fail_before_yield: bool = False,
        fail_after_yield: bool = False,
        failure_exception: Exception | None = None,
    ):
        super().__init__(model=model)
        self.responses_to_yield = responses or []
        self.fail_before_yield = fail_before_yield
        self.fail_after_yield = fail_after_yield
        if failure_exception:
            self.failure_exception = failure_exception
        self.generate_calls = []

    async def generate_content_async(
        self, llm_request: LlmRequest, stream: bool = False
    ) -> AsyncGenerator[LlmResponse, None]:
        self.generate_calls.append(llm_request)
        if self.fail_before_yield:
            raise self.failure_exception

        for resp in self.responses_to_yield:
            yield resp
            if self.fail_after_yield:
                raise self.failure_exception


class TestResilientModel(unittest.IsolatedAsyncioTestCase):
    """Workshop test skeletons for ResilientModel and agent wiring (Section 8)."""

    def test_get_resilient_model_defaults(self):
        """TODO (Section 8): Verify default primary model, fallbacks, and retry options."""
        self.skipTest("TODO (Section 8): Implement after completing Section 3")

    def test_get_resilient_model_custom(self):
        """TODO (Section 8): Verify custom primary model and deduplicated fallback models."""
        self.skipTest("TODO (Section 8): Implement after completing Section 3")

    async def test_primary_model_success(self):
        """TODO (Section 8): Verify primary model succeeds without triggering fallbacks."""
        self.skipTest("TODO (Section 8): Implement after completing Section 3")

    async def test_fallback_on_initial_error(self):
        """TODO (Section 8): Verify fallback when primary model raises before yielding."""
        self.skipTest("TODO (Section 8): Implement after completing Section 3")

    async def test_streaming_error_reraised(self):
        """TODO (Section 8): Verify mid-stream errors are re-raised without calling fallback."""
        self.skipTest("TODO (Section 8): Implement after completing Section 3")

    async def test_all_models_fail_yields_friendly_message(self):
        """TODO (Section 8): Verify friendly fallback LlmResponse when all models fail."""
        self.skipTest("TODO (Section 8): Implement after completing Section 3")

    def test_agents_use_resilient_model(self):
        """TODO (Section 8): Verify all 4 agents are initialized with ResilientModel."""
        self.skipTest("TODO (Section 8): Implement after completing Sections 4 & 5")


if __name__ == "__main__":
    unittest.main()
