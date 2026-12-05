import os
import requests
from typing import Dict, Any
from .provider import TicketProvider


class GitHubTicketProvider(TicketProvider):
    """Ticket provider that creates GitHub Issues for technical support."""

    def create_ticket(
        self, ticket_id: str, subject: str, description: str, priority: str
    ) -> Dict[str, Any]:
        # TODO (Section 6): Read GITHUB_TOKEN and GITHUB_REPO from env, POST to GitHub Issues API,
        # and return {"success": True/False, "message": ..., "url": ...}.
        raise NotImplementedError("TODO (Section 6): Implement GitHubTicketProvider.create_ticket")
