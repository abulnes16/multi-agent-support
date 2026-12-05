"""Root agent that connects all components of the multi-agent system."""

from google.adk.agents import LlmAgent
from .triage_agent.agent import triage_agent
from ..tools.create_ticket import create_ticket
from ..models import get_resilient_model

# TODO (Section 5): Set MODEL_NAME, ROOT_AGENT_NAME, ROOT_AGENT_DESCRIPTION, and ROOT_AGENT_INSTRUCTION.
MODEL_NAME = ""
ROOT_AGENT_NAME = ""
ROOT_AGENT_DESCRIPTION = ""
ROOT_AGENT_INSTRUCTION = """"""

# TODO (Section 5): Initialize root_agent with LlmAgent, get_resilient_model(),
# sub_agents=[triage_agent], and tools=[create_ticket].
root_agent = None

agent = root_agent
