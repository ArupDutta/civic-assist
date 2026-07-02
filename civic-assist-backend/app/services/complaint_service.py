from sqlalchemy.orm import Session

from models.complaint import Complaint
from app.graph.state import ChatState
from app.repositories.complaint_repository import ComplaintRepository


def create_complaint(
    db: Session,
    state: ChatState
) -> Complaint:
    """
    Create a complaint from the completed chat state.
    """

    complaint = Complaint(
        category=state["category"],
        description=state["description"],
        image_path=state["image_path"],
        latitude=state["latitude"],
        longitude=state["longitude"],
        status="Open"
    )

    repository = ComplaintRepository(db)

    return repository.create(complaint)