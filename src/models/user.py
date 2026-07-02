"""User model."""

import enum
from datetime import datetime
from sqlalchemy import String, Enum, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base

class RoleEnum(str, enum.Enum):
    student = "student"
    contributor = "contributor"

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    role: Mapped[RoleEnum] = mapped_column(Enum(RoleEnum))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())

    mock_tests = relationship("MockTest", back_populates="user", cascade="all, delete-orphan")
    study_plans = relationship("StudyPlan", back_populates="user", cascade="all, delete-orphan")
