from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey, Date
from .database import Base
from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional

# ===== SQLAlchemy ORM Models =====

class Interaction(Base):
    __tablename__ = "interactions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    type = Column(String)  # e.g., 'mood', 'chat', 'journal'
    content = Column(Text)
    sentiment_score = Column(Float, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Challenge(Base):
    __tablename__ = "challenges"
    id = Column(Integer, primary_key=True, index=True)
    level = Column(String, index=True)  # e.g., "severe_depression"
    title = Column(String)
    description = Column(String)

class UserChallenge(Base):
    __tablename__ = "user_challenges"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    challenge_id = Column(Integer)
    completed = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    start_date = Column(Date, default=datetime.utcnow().date)

class AssessmentHistory(Base):
    __tablename__ = "assessment_history"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    score = Column(Integer)
    severity = Column(String)
    room_assigned = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

# Anxiety Models
class AnxietyPost(Base):
    __tablename__ = "anxiety_posts"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    room = Column(String, index=True)
    content = Column(String)
    sentiment_score = Column(Integer, default=0)
    is_approved = Column(Boolean, default=False)
    is_from_team = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class AnxietyChallenge(Base):
    __tablename__ = "anxiety_challenges"
    id = Column(Integer, primary_key=True, index=True)
    level = Column(String, index=True)
    title = Column(String)
    description = Column(String)

class UserAnxietyChallenge(Base):
    __tablename__ = "user_anxiety_challenges"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    challenge_id = Column(Integer, ForeignKey("anxiety_challenges.id"))
    completed = Column(Boolean, default=False)
    start_date = Column(DateTime, default=datetime.utcnow)

# Stress Models
class StressPost(Base):
    __tablename__ = "stress_posts"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    room = Column(String, index=True)
    content = Column(String)
    sentiment_score = Column(Integer, default=0)
    is_approved = Column(Boolean, default=False)
    is_from_team = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class StressChallenge(Base):
    __tablename__ = "stress_challenges"
    id = Column(Integer, primary_key=True, index=True)
    level = Column(String, index=True)
    title = Column(String)
    description = Column(String)

class UserStressChallenge(Base):
    __tablename__ = "user_stress_challenges"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    challenge_id = Column(Integer, ForeignKey("stress_challenges.id"))
    completed = Column(Boolean, default=False)
    start_date = Column(DateTime, default=datetime.utcnow)

# Burnout Models
class BurnoutPost(Base):
    __tablename__ = "burnout_posts"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    room = Column(String, index=True)
    content = Column(String)
    sentiment_score = Column(Integer, default=0)
    is_approved = Column(Boolean, default=False)
    is_from_team = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class BurnoutChallenge(Base):
    __tablename__ = "burnout_challenges"
    id = Column(Integer, primary_key=True, index=True)
    level = Column(String, index=True)
    title = Column(String)
    description = Column(String)

class UserBurnoutChallenge(Base):
    __tablename__ = "user_burnout_challenges"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    challenge_id = Column(Integer, ForeignKey("burnout_challenges.id"))
    completed = Column(Boolean, default=False)
    start_date = Column(DateTime, default=datetime.utcnow)


# ===== Pydantic Schemas =====

# --- GAD7 ---
class GAD7Answer(BaseModel):
    question_id: int
    score: int  # 0-3 scale

class GAD7Response(BaseModel):
    total_score: int
    interpretation: str
    room: str


# --- Anxiety ---
class AnxietyPostBase(BaseModel):
    user_id: str
    room: str
    content: str
    sentiment_score: int = 0
    is_approved: bool = False
    is_from_team: bool = False

class AnxietyPostCreate(AnxietyPostBase):
    pass

class AnxietyPostResponse(AnxietyPostBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True

class AnxietyChallengeBase(BaseModel):
    level: str
    title: str
    description: str

class AnxietyChallengeResponse(AnxietyChallengeBase):
    id: int

    class Config:
        from_attributes = True

class UserAnxietyChallengeBase(BaseModel):
    user_id: str
    challenge_id: int
    completed: bool
    start_date: datetime

class UserAnxietyChallengeResponse(UserAnxietyChallengeBase):
    id: int

    class Config:
        from_attributes = True


# --- Stress ---
class StressPostBase(BaseModel):
    user_id: str
    room: str
    content: str
    sentiment_score: int = 0
    is_approved: bool = False
    is_from_team: bool = False

class StressPostCreate(StressPostBase):
    pass

class StressPostResponse(StressPostBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True

class StressChallengeBase(BaseModel):
    level: str
    title: str
    description: str

class StressChallengeResponse(StressChallengeBase):
    id: int
    completed: bool
    unlocked: bool

    class Config:
        from_attributes = True

class UserStressChallengeBase(BaseModel):
    user_id: str
    challenge_id: int
    completed: bool
    start_date: datetime

    class Config:
        from_attributes = True

class UserStressChallengeCreate(BaseModel):
    user_id: str
    challenge_id: int

class UserStressChallengeResponse(UserStressChallengeBase):
    id: int


# --- Burnout ---
class BurnoutPostBase(BaseModel):
    user_id: str
    room: str
    content: str
    sentiment_score: int = 0
    is_approved: bool = False
    is_from_team: bool = False

class BurnoutPostCreate(BurnoutPostBase):
    pass

class BurnoutPostResponse(BurnoutPostBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True

class BurnoutChallengeBase(BaseModel):
    level: str
    title: str
    description: str

class BurnoutChallengeResponse(BurnoutChallengeBase):
    id: int
    completed: bool
    unlocked: bool

    class Config:
        from_attributes = True

class UserBurnoutChallengeBase(BaseModel):
    user_id: str
    challenge_id: int
    completed: bool
    start_date: datetime

    class Config:
        from_attributes = True

class UserBurnoutChallengeCreate(BaseModel):
    user_id: str
    challenge_id: int

class UserBurnoutChallengeResponse(UserBurnoutChallengeBase):
    id: int


# --- Assessment ---
class AssessmentResult(BaseModel):
    score: int
    severity: str
    room_assigned: str

# Common Response
class MessageResponse(BaseModel):
    message: str

class MyModel(BaseModel):
    class Config:
        from_attributes = True
