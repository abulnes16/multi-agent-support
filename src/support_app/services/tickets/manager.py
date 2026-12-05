from typing import Dict, Any
from .provider import TicketProvider
from .github_provider import GitHubTicketProvider
from .sheets_provider import GoogleSheetsTicketProvider


class TicketManager:
    """Strategy manager that selects the ticket provider by category."""

    def __init__(self):
        # TODO (Section 6): Register "technical" -> GitHubTicketProvider() and "billing" -> GoogleSheetsTicketProvider().
        self._providers: Dict[str, TicketProvider] = {}

    def get_provider(self, category: str) -> TicketProvider:
        """Get the appropriate provider for the category, defaulting to GitHub."""
        # TODO (Section 6): Return provider matching category or default to "technical".
        raise NotImplementedError("TODO (Section 6): Implement TicketManager.get_provider")

    def create_ticket(
        self, ticket_id: str, subject: str, description: str, priority: str, category: str
    ) -> Dict[str, Any]:
        # TODO (Section 6): Resolve provider via get_provider(category) and delegate create_ticket.
        raise NotImplementedError("TODO (Section 6): Implement TicketManager.create_ticket")
