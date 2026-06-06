from sqlalchemy import Column, Integer, String, Text
from .database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    status = Column(String, default="queued")
    input_data = Column(Text)
    result = Column(Text, nullable=True)
