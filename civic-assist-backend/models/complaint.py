from sqlalchemy import Column, DateTime, Float, Integer, String, Text

from datetime import datetime

from app.database import Base



class Complaint(Base):
    __tablename__ = "complaints"

    id              = Column(Integer, primary_key=True, index=True)
    category        = Column(String(100), nullable=False)
    description     = Column(Text, nullable=False)
    image_path      = Column(String(255), nullable=True)
    latitude        = Column(Float, nullable=True)
    longitude       = Column(Float, nullable=True)
    status          = Column(String(50), default="Open")
    created_at      = Column(DateTime, default=datetime.now())