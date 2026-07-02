from enum import Enum


class ConversationStep(str, Enum):
    """
    Defines each stage of the complaint reporting workflow.
    """

    # Normal conversation with the citizen.
    # The chatbot stays in this state until it detects
    # that the user is reporting a civic complaint.
    CONVERSATION = "conversation"

    # Complaint workflow begins
    AWAITING_IMAGE = "awaiting_image"

    AWAITING_LOCATION = "awaiting_location"

    AWAITING_DESCRIPTION = "awaiting_description"

    # Complaint has been collected and is ready
    # to be persisted to the database.
    COMPLETE = "complete"