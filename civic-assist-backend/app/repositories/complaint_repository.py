from sqlalchemy.orm import Session

from models.complaint import Complaint


class ComplaintRepository:
    """
    Repository responsible for Complaint database operations.
    """

    def __init__(self, db: Session):
        self.db = db

    # ---------------------------------------------------------
    # Create
    # ---------------------------------------------------------

    def create(self, complaint: Complaint) -> Complaint:

        self.db.add(complaint)
        self.db.commit()
        self.db.refresh(complaint)

        return complaint

    # ---------------------------------------------------------
    # Get by ID
    # ---------------------------------------------------------

    def get_by_id(self, complaint_id: int) -> Complaint | None:

        return (
            self.db.query(Complaint)
            .filter(Complaint.id == complaint_id)
            .first()
        )

    # ---------------------------------------------------------
    # Get All
    # ---------------------------------------------------------

    def get_all(self) -> list[Complaint]:

        return self.db.query(Complaint).all()