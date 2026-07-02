"""Question model."""

import enum
from sqlalchemy import String, Integer, Text, ForeignKey, Enum, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base
from src.models.question_topic import question_topic_association

class QuestionTypeEnum(str, enum.Enum):
    MCQ = "MCQ"
    subjective = "subjective"
    numerical = "numerical"

class Question(Base):
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(Text)
    marks: Mapped[int] = mapped_column(Integer)
    question_type: Mapped[QuestionTypeEnum] = mapped_column(Enum(QuestionTypeEnum))
    number: Mapped[str] = mapped_column(String)  # string since could be '1a'
    sub_parts: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    year: Mapped[int | None] = mapped_column(Integer, nullable=True)
    paper_id: Mapped[int] = mapped_column(ForeignKey("papers.id"))

    paper = relationship("Paper", back_populates="questions")
    solutions = relationship("Solution", back_populates="question", cascade="all, delete-orphan")
    topics = relationship("Topic", secondary=question_topic_association, back_populates="questions")
