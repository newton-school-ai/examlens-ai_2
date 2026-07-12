"""Paper model."""

from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base

class Paper(Base):
    __tablename__ = "papers"

    id: Mapped[int] = mapped_column(primary_key=True)
    pdf_path: Mapped[str] = mapped_column(String)
    page_count: Mapped[int] = mapped_column(Integer)
    exam_id: Mapped[int] = mapped_column(ForeignKey("exams.id"))

    exam = relationship("Exam", back_populates="papers")
    questions = relationship("Question", back_populates="paper", cascade="all, delete-orphan")
