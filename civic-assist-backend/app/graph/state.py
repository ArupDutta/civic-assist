from typing import Literal
from typing import TypedDict

from app.graph.steps import ConversationStep


class ChatState(TypedDict):
    """
    Represents the complete conversation state flowing
    through the LangGraph workflow.
    """

    # -------------------------------------------------
    # Session
    # -------------------------------------------------

    session_id: str

    # -------------------------------------------------
    # Current Conversation
    # -------------------------------------------------

    message: str
    response: str

    history: list[dict[str, str]]

    intent: Literal[
        "conversation",
        "complaint",
    ] | None

    # -------------------------------------------------
    # Complaint Information
    # -------------------------------------------------

    category: str | None

    description: str | None

    image_path: str | None

    # Human readable location
    text_location: str | None

    # GPS Location
    latitude: float | None

    longitude: float | None

    # -------------------------------------------------
    # Workflow
    # -------------------------------------------------

    current_step: str

    complaint_complete: bool


def create_initial_state(
    session_id: str,
    message: str,
) -> ChatState:
    """
    Create a fresh conversation state.
    """

    return {
        "session_id": session_id,
        "message": message,
        "response": "",

        "history": [],

        "intent": None,

        "category": None,
        "description": None,
        "image_path": None,

        "text_location": None,
        "latitude": None,
        "longitude": None,

        "current_step": ConversationStep.CONVERSATION.value,

        "complaint_complete": False,
    }


def has_location(state: ChatState) -> bool:
    """
    Returns True if the complaint already has
    either GPS coordinates or a textual location.
    """

    has_gps = (
        state["latitude"] is not None
        and state["longitude"] is not None
    )

    has_text_location = (
        state["text_location"] is not None
        and state["text_location"].strip() != ""
    )

    return has_gps or has_text_location


def get_next_step(state: ChatState) -> str:
    """
    Determine the next workflow step based on
    the information already collected.
    """

    # -----------------------------
    # Image
    # -----------------------------

    if not state["image_path"]:
        return ConversationStep.AWAITING_IMAGE.value

    # -----------------------------
    # Location
    # -----------------------------

    if not has_location(state):
        return ConversationStep.AWAITING_LOCATION.value

    # -----------------------------
    # Description
    # -----------------------------

    if (
        state["description"] is None
        or state["description"].strip() == ""
    ):
        return ConversationStep.AWAITING_DESCRIPTION.value

    # -----------------------------
    # Everything collected
    # -----------------------------

    return ConversationStep.COMPLETE.value