"""Support ticket creation tool."""

import uuid
from typing import Any
from dotenv import load_dotenv
from google.adk.tools import ToolContext

load_dotenv()

from ..services.tickets.manager import TicketManager

ticket_manager = TicketManager()


def create_ticket(
    subject: str,
    description: str,
    tool_context: ToolContext,
    priority: str = "media",
    category: str = "general",
) -> dict[str, Any]:
    """Creates a support ticket in the system.

    Args:
        subject: Short title of the issue.
        description: Detailed description of the issue.
        priority: Priority level (baja=low, media=medium, alta=high).
        category: The category of the ticket ('technical' or 'billing').

    Returns:
        Dict with the created ticket ID, status, and a message for the agent
        to relay to the user (success URL or error reason).
    """
    # TODO (Section 7): Generate ticket_id, call ticket_manager.create_ticket(...),
    # build ticket_data dict, persist latest_ticket & created_tickets in tool_context.state,
    # and return ticket_data.
    raise NotImplementedError("TODO (Section 7): Implement create_ticket tool")
