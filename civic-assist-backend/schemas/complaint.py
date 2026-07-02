from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class ComplaintCreate(BaseModel):
    category: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=10)
    image_path: str | None = None
    latitude: float | None = None
    longitude: float | None = None


class ComplaintResponse(BaseModel):
    id: int
    category: str
    description: str
    image_path: str | None
    latitude: float | None
    longitude: float | None
    status: str
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )