from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey,Table
from sqlalchemy.orm import relationship

from database import Base

question_voter = Table(
    'question_voter',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('user.id'), primary_key=True),
    Column('question_id', Integer, ForeignKey('question.id'), primary_key=True)
)

answer_voter = Table(
    'answer_voter',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('user.id'), primary_key=True),
    Column('answer_id', Integer, ForeignKey('answer.id'), primary_key=True)
)

class Question(Base):
    __tablename__ = "question"

    id = Column(Integer, primary_key=True)
    subject = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    create_date = Column(DateTime, nullable=False)
    user_id =Column(Integer,ForeignKey("user.id"), nullable=True)
    user = relationship("User",back_populates="questions")
    answers = relationship("Answer", back_populates="question")
    modify_date = Column(DateTime, nullable=True)
    voter = relationship("User", secondary=question_voter, backref="voted_questions")


class Answer(Base):
    __tablename__ = "answer"

    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    create_date = Column(DateTime, nullable=False)
    question_id = Column(Integer, ForeignKey("question.id"))
    question = relationship("Question", back_populates="answers")
    user_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    user = relationship("User", back_populates="answers")
    modify_date = Column(DateTime, nullable=True)
    voter = relationship("User", secondary=answer_voter, backref="voted_answers")   

class User(Base):
    __tablename__ = "user"

    id = Column(Integer,primary_key=True)
    username =Column(String, unique=True, nullable=False)
    password =Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    questions = relationship("Question", back_populates="user")
    answers = relationship("Answer", back_populates="user")

