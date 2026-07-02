"""Solution model."""

import enum
from sqlalchemy import Text, ForeignKey, Enum, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base

class ConfidenceEnum(str, enum.Enum):
    high = "high"
    medium = "medium"
    low = "low"

class Solution(Base):
    __tablename__ = "solutions"

    id: Mapped[int] = mapped_column(primary_key=True)
    steps: Mapped[list] = mapped_column(JSON)
    final_answer: Mapped[str] = mapped_column(Text)
    confidence: Mapped[ConfidenceEnum] = mapped_column(Enum(ConfidenceEnum))
    latex_content: Mapped[str | None] = mapped_column(Text, nullable=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id"))

    question = relationship("Question", back_populates="solutions")
