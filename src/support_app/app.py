"""Application entrypoint for the Support Multi-Agent system.

This module wires the ADK Runner with the correct services so that memory
is properly shared across all agent conversations within a session.
Run with: adk web src/support_app/agents
"""

from google.adk.apps import App
from google.adk.memory import InMemoryMemoryService
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService

from .agents.root_agent import root_agent

# TODO (Section 7): Initialize InMemoryMemoryService, InMemorySessionService, App, and Runner.
memory_service = None
session_service = None
app = None
runner = None
