from sqlalchemy import Column, Integer, String, Text
from database.db import Base

class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    issue = Column(String, index=True)
    location = Column(String)
    authority = Column(String)
    complaint_text = Column(Text)
    status = Column(String)