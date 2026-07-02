"""
Conversation repository.

Responsible for managing conversation sessions.
Currently uses the in-memory conversation store.

Future implementations can replace this with
Redis or a database without changing the API layer.
"""

from app.graph.conversation_store import conversation_store, ChatState


class ConversationRepository:
    """
    Repository responsible for conversation session management.
    """

    def get(self, session_id: str):
        """
        Retrieve a conversation session.
        """

        return conversation_store.get(session_id)

    def save(
        self,
        session_id: str,
        session: ChatState,
    ) -> None:
        """
        Save or update a conversation session.
        """

        conversation_store[session_id] = session

    def delete(self, session_id: str) -> None:
        """
        Delete a conversation session.
        """

        conversation_store.pop(
            session_id,
            None,
        )