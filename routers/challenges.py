from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List
from sqlalchemy.orm import Session
from models.database import SessionLocal
from models.schemas import Challenge, UserChallenge
from datetime import datetime

router = APIRouter()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic models
class ChallengeOut(BaseModel):
    id: int
    title: str
    description: str
    completed: bool

    class Config:
        orm_mode = True

class CompletionRequest(BaseModel):
    user_id: str
    challenge_id: int

# Get challenges for a specific level and user
from datetime import datetime
from fastapi import Depends
from sqlalchemy.orm import Session
from models.schemas import Challenge, UserChallenge
from models.database import get_db

@router.get("/{level}/{user_id}")
def get_challenges(level: str, user_id: str, db: Session = Depends(get_db)):
    print(f"Fetching challenges for level: {level} and user: {user_id}")
    challenges = db.query(Challenge).filter(Challenge.level == level).all()
    print(f"Found {len(challenges)} challenges")

    today = datetime.utcnow().date()
    response = []

    challenges = db.query(Challenge).filter_by(level=level).all()

    for c in challenges:
        user_challenge = db.query(UserChallenge).filter_by(user_id=user_id, challenge_id=c.id).first()

        if not user_challenge:
            user_challenge = UserChallenge(
                user_id=user_id,
                challenge_id=c.id,
                completed=False,
                start_date=today
            )
            db.add(user_challenge)
            db.commit()

        days_since_start = (today - user_challenge.start_date).days
        is_unlocked = c.id <= (days_since_start + 1)

        response.append({
            "id": c.id,
            "title": c.title,
            "description": c.description,
            "completed": user_challenge.completed,
            "unlocked": is_unlocked
        })

    return response


# Mark a challenge as completed
@router.post("/complete")
def complete_challenge(data: CompletionRequest, db: Session = Depends(get_db)):
    uc = db.query(UserChallenge).filter_by(user_id=data.user_id, challenge_id=data.challenge_id).first()

    if uc:
        uc.completed = True
        uc.timestamp = datetime.utcnow()
    else:
        uc = UserChallenge(
            user_id=data.user_id,
            challenge_id=data.challenge_id,
            completed=True,
            timestamp=datetime.utcnow()
        )
        db.add(uc)

    db.commit()
    return {"message": "Challenge marked as completed."}
