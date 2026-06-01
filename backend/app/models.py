from sqlalchemy import Column, Integer, String
from .database import Base

class MathHistory(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(String)
    answer = Column(String)