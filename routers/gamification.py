from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy.orm import Session
from typing import Optional, List

from models.database import SessionLocal, get_db
from models.database import Base
from sqlalchemy import Column, String, Integer, DateTime, Text

router = APIRouter(prefix="/gamification", tags=["gamification"])

# DB model
class Gamification(Base):
    __tablename__ = "gamification"

    user_id = Column(String, primary_key=True, index=True)
    total_xp = Column(Integer, default=0)
    streak_days = Column(Integer, default=0)
    last_mood_date = Column(DateTime, nullable=True)
    last_update = Column(DateTime, nullable=True)
    badges = Column(Text, default="")  # store badges as comma-separated string


# Pydantic schemas
class XPEvent(BaseModel):
    user_id: str
    type: str  # "mood", "chat", "post"

class GamificationState(BaseModel):
    user_id: str
    total_xp: int
    streak_days: int
    badges: str

# XP values
XP_VALUES = {
    "mood": 10,
    "chat": 5,
    "post": 15,
    "minimal_depression": 5,
    "moderate_depression": 10,
    "severe_depression": 20,
    "minimal_anxiety": 5,
    "moderate_anxiety": 10,
    "severe_anxiety": 20,
    "minimal_stress": 5,
    "moderate_stress": 10,
    "severe_stress": 20,
    "minimal_burnout": 5,
    "moderate_burnout": 10,
    "severe_burnout": 20,
}

BADGE_THRESHOLDS = [50, 100, 200]

@router.post("/xp", response_model=GamificationState)
async def award_xp(event: XPEvent, db: Session = Depends(get_db)):
    gamify = db.query(Gamification).filter(Gamification.user_id == event.user_id).first()

    if not gamify:
        gamify = Gamification(user_id=event.user_id, total_xp=0, streak_days=0, badges="")
        db.add(gamify)

    # Add XP
    xp_gain = XP_VALUES.get(event.type, 0)
    gamify.total_xp += xp_gain

    # Handle streak (only for mood type)
    today = datetime.utcnow().date()
    if event.type == "mood":
        if gamify.last_mood_date:
            diff = (today - gamify.last_mood_date.date()).days
            if diff == 1:
                gamify.streak_days += 1
            elif diff > 1:
                gamify.streak_days = 1
        else:
            gamify.streak_days = 1
        gamify.last_mood_date = datetime.utcnow()

    gamify.last_update = datetime.utcnow()

    # Badge handling
    current_badges = set(gamify.badges.split(",")) if gamify.badges else set()
    # Add badges by XP thresholds
    for threshold in BADGE_THRESHOLDS:
        badge_name = f"XP_{threshold}"
        if gamify.total_xp >= threshold and badge_name not in current_badges:
            current_badges.add(badge_name)

    # Specific badges based on event type
    if event.type == "mood":
        current_badges.add("first_mood")
        if gamify.total_xp >= 30:
            current_badges.add("three_moods")
    if event.type == "post":
        current_badges.add("first_post")

    gamify.badges = ",".join(current_badges)

    db.commit()
    db.refresh(gamify)
    db.close()

    return GamificationState(
        user_id=gamify.user_id,
        total_xp=gamify.total_xp,
        streak_days=gamify.streak_days,
        badges=gamify.badges
    )


@router.get("/{user_id}", response_model=GamificationState)
async def get_xp(user_id: str, db: Session = Depends(get_db)):
    gamify = db.query(Gamification).filter(Gamification.user_id == user_id).first()
    if gamify:
        return gamify
    else:
        return GamificationState(user_id=user_id, total_xp=0, streak_days=0, badges="")
