from models.complaint import Complaint
from app.database import SessionLocal

db = SessionLocal()

complaints = db.query(Complaint).all()

for complaint in complaints:
    print(f"""
ID          : {complaint.id}
Category    : {complaint.category}
Description : {complaint.description}
Latitude    : {complaint.latitude}
Longitude   : {complaint.longitude}
Status      : {complaint.status}
Created At  : {complaint.created_at}
""")

db.close()