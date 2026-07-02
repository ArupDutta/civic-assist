from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """
    Incoming chat request from the client.
    """

    session_id: str = Field(
        ...,
        min_length=1,
        description="Unique identifier for the conversation session.",
    )

    message: str = Field(
        ...,
        min_length=1,
        description="Message sent by the citizen.",
    )


class ChatResponse(BaseModel):
    """
    Structured chatbot response.
    """

    response: str
    current_step: str
    complaint_complete: bool
    category: str | None = None
    complaint_id: int | None = None