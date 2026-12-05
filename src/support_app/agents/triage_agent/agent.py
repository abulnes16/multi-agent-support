"""Triage and Filter Agent - routes user queries to the appropriate specialized agent."""

from google.adk.agents import LlmAgent
from ..technical_support.agent import technical_support_agent
from ..billing_support.agent import billing_support_agent
from ...tools.create_ticket import create_ticket
from ...models import get_resilient_model

# TODO (Section 5): Set MODEL_NAME, AGENT_NAME, AGENT_DESCRIPTION, and AGENT_INSTRUCTION with routing rules.
MODEL_NAME = ""
AGENT_NAME = ""
AGENT_DESCRIPTION = ""
AGENT_INSTRUCTION = """"""

# TODO (Section 5): Initialize triage_agent with LlmAgent, get_resilient_model(),
# sub_agents=[technical_support_agent, billing_support_agent], and tools=[create_ticket].
triage_agent = None

agent = triage_agent
root_agent = triage_agent
