"""Topic model."""

from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base
from src.models.question_topic import question_topic_association

class Topic(Base):
    __tablename__ = "topics"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, index=True)
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("topics.id"), nullable=True)
    exam_id: Mapped[int] = mapped_column(ForeignKey("exams.id"))

    parent = relationship("Topic", remote_side=[id], back_populates="children")
    children = relationship("Topic", back_populates="parent", cascade="all, delete-orphan")
    exam = relationship("Exam", back_populates="topics")
    questions = relationship("Question", secondary=question_topic_association, back_populates="topics")
