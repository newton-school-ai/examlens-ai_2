"""Question-Topic association table."""

from sqlalchemy import Table, Column, ForeignKey, Integer
from src.models.base import Base

question_topic_association = Table(
    "question_topic",
    Base.metadata,
    Column("question_id", Integer, ForeignKey("questions.id", ondelete="CASCADE"), primary_key=True),
    Column("topic_id", Integer, ForeignKey("topics.id", ondelete="CASCADE"), primary_key=True),
)
