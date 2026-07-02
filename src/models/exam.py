"""Exam model."""

from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base

class Exam(Base):
    __tablename__ = "exams"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, index=True)
    type: Mapped[str] = mapped_column(String)  # e.g., competitive, board
    year: Mapped[int | None] = mapped_column(Integer, nullable=True)

    papers = relationship("Paper", back_populates="exam", cascade="all, delete-orphan")
    topics = relationship("Topic", back_populates="exam", cascade="all, delete-orphan")
