from models.complaint import Complaint
from app.database import SessionLocal

db = SessionLocal()

complaint = Complaint(
    category="Litter",
    description="Garbage dumped near City Park.",
    latitude=22.5726,
    longitude=88.3639,
)

db.add(complaint)
db.commit()

print("Complaint saved successfully!")

db.close()