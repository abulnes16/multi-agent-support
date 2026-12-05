"""Technical Support Agent - specialized sub-agent for technical issues."""

from google.adk.agents import LlmAgent
from ...tools.create_ticket import create_ticket
from ...models import get_resilient_model

# TODO (Section 4): Set MODEL_NAME, AGENT_NAME, AGENT_DESCRIPTION, and AGENT_INSTRUCTION.
MODEL_NAME = ""
AGENT_NAME = ""
AGENT_DESCRIPTION = ""
AGENT_INSTRUCTION = """"""

# TODO (Section 4): Initialize technical_support_agent with LlmAgent, get_resilient_model(), and tools=[create_ticket].
technical_support_agent = None

agent = technical_support_agent
root_agent = technical_support_agent
