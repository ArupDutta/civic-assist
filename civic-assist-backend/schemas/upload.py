from pydantic import BaseModel, Field


class UploadResponse(BaseModel):
    """
    Response returned after successfully uploading an image.
    """

    message: str = Field(
        ...,
        description="Status message."
    )

    file_name: str = Field(
        ...,
        description="Stored image filename."
    )

    file_path: str = Field(
        ...,
        description="Relative path of the uploaded image."
    )

    next_step: str = Field(
        ...,
        description="Next workflow step."
    )

    chat_response: str = Field(
        ...,
        description="Next chatbot response."
    )