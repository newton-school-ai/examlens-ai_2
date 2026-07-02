"""Tests for SQLAlchemy models."""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError
from src.models import Base, User, RoleEnum, Exam, Topic, Paper, Question, QuestionTypeEnum

@pytest.fixture(scope="module")
def engine():
    # Use SQLite in-memory for fast testing
    return create_engine("sqlite:///:memory:")

@pytest.fixture(scope="module")
def tables(engine):
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)

@pytest.fixture
def db_session(engine, tables):
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.rollback()
    session.close()

def test_model_creation(db_session):
    """Test creating instances of models."""
    user = User(email="test@example.com", role=RoleEnum.student)
    db_session.add(user)
    db_session.commit()
    
    assert user.id is not None
    assert user.email == "test@example.com"
    assert user.role == RoleEnum.student

def test_relationships(db_session):
    """Test Topic hierarchy and Question-Topic M2M relations."""
    exam = Exam(name="Test Exam", type="test", year=2024)
    db_session.add(exam)
    db_session.commit()
    
    # Hierarchy
    physics = Topic(name="Physics", exam_id=exam.id)
    db_session.add(physics)
    db_session.commit()
    
    mechanics = Topic(name="Mechanics", parent_id=physics.id, exam_id=exam.id)
    db_session.add(mechanics)
    db_session.commit()
    
    assert mechanics.parent.name == "Physics"
    assert physics.children[0].name == "Mechanics"
    
    # Paper and Question
    paper = Paper(pdf_path="test.pdf", page_count=5, exam_id=exam.id)
    db_session.add(paper)
    db_session.commit()
    
    q1 = Question(
        text="What is velocity?", marks=2, 
        question_type=QuestionTypeEnum.subjective, 
        number="1", paper_id=paper.id
    )
    
    # M2M association
    q1.topics.append(mechanics)
    db_session.add(q1)
    db_session.commit()
    
    assert q1.topics[0].name == "Mechanics"
    assert mechanics.questions[0].text == "What is velocity?"

def test_constraints(db_session):
    """Test unique constraint on User email."""
    user1 = User(email="unique@example.com", role=RoleEnum.student)
    db_session.add(user1)
    db_session.commit()
    
    user2 = User(email="unique@example.com", role=RoleEnum.contributor)
    db_session.add(user2)
    
    with pytest.raises(IntegrityError):
        db_session.commit()
