"""Seed database with sample data."""

import os
import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

# Add the project root to sys.path so we can import src
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.models import (
    Base, User, RoleEnum, Exam, Paper, Question, QuestionTypeEnum, 
    Solution, ConfidenceEnum, Topic
)

def seed_data():
    engine = create_engine('postgresql://postgres:postgres@localhost:5432/examlens_dev')
    
    with Session(engine) as session:
        # Check if users already exist to make it idempotent
        if session.query(User).first() is not None:
            print("Database already seeded. Skipping.")
            return

        print("Seeding database...")
        
        # 1. Users
        student = User(email="student@example.com", role=RoleEnum.student)
        contributor = User(email="contributor@example.com", role=RoleEnum.contributor)
        session.add_all([student, contributor])
        session.commit()

        # 2. Exams
        jee = Exam(name="JEE Advanced", type="competitive", year=2024)
        cbse = Exam(name="CBSE Class 12", type="board", year=2024)
        session.add_all([jee, cbse])
        session.commit()

        # 3. Topics with hierarchy
        physics = Topic(name="Physics", exam_id=jee.id)
        session.add(physics)
        session.commit()

        mechanics = Topic(name="Mechanics", parent_id=physics.id, exam_id=jee.id)
        session.add(mechanics)
        session.commit()
        
        kinematics = Topic(name="Kinematics", parent_id=mechanics.id, exam_id=jee.id)
        session.add(kinematics)
        session.commit()

        # 4. Papers
        paper1 = Paper(pdf_path="/data/sample_papers/jee_2024.pdf", page_count=12, exam_id=jee.id)
        session.add(paper1)
        session.commit()

        # 5. Questions
        q1 = Question(
            text="A particle moves along x-axis...",
            marks=4,
            question_type=QuestionTypeEnum.MCQ,
            number="1",
            sub_parts={"part_a": "Find velocity", "part_b": "Find acceleration"},
            year=2024,
            paper_id=paper1.id
        )
        # Add topics to question
        q1.topics.append(kinematics)
        session.add(q1)
        session.commit()

        # 6. Solutions
        sol1 = Solution(
            steps=[{"step": 1, "desc": "Use v = u + at"}, {"step": 2, "desc": "Substitute values"}],
            final_answer="v = 10 m/s",
            confidence=ConfidenceEnum.high,
            latex_content="v = u + at = 0 + 2(5) = 10",
            question_id=q1.id
        )
        session.add(sol1)
        session.commit()

        print("Database seeding completed successfully.")

if __name__ == "__main__":
    seed_data()
