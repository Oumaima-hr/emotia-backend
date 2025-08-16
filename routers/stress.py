from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.database import get_db
from models.schemas import StressChallenge, UserStressChallenge, StressChallengeResponse
from datetime import datetime
from typing import List

router = APIRouter(prefix="/stress", tags=["stress"])

@router.get("/challenges/{level}/{user_id}", response_model=List[StressChallengeResponse])
def get_challenges(level: str, user_id: str, db: Session = Depends(get_db)):
    try:
        today = datetime.utcnow().date()

        # Fetch all challenges for the level with ordering
        challenges = db.query(StressChallenge).filter(
            StressChallenge.level == level
        ).order_by(StressChallenge.id).all()

        # Debug: Print the challenges fetched
        print(f"Fetched challenges for level {level}: {len(challenges)} challenges found")
        for c in challenges:
            print(f"Challenge ID: {c.id}, Title: {c.title}, Level: {c.level}")

        if not challenges:
            return []  # Return empty list if none found

        response = []
        for challenge in challenges:
            # Find or create user challenge progress
            user_challenge = db.query(UserStressChallenge).filter_by(
                user_id=user_id,
                challenge_id=challenge.id
            ).first()

            if not user_challenge:
                user_challenge = UserStressChallenge(
                    user_id=user_id,
                    challenge_id=challenge.id,
                    completed=False,
                    start_date=today
                )
                db.add(user_challenge)
                db.commit()

            # Calculate days since start and unlock logic
            days_since_start = (today - user_challenge.start_date.date()).days
            is_unlocked = challenge.id <= (days_since_start + 1)

            response.append(StressChallengeResponse(
                id=challenge.id,
                level=challenge.level,
                title=challenge.title,
                description=challenge.description,
                completed=user_challenge.completed,
                unlocked=is_unlocked
            ))

        return response

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching challenges: {str(e)}"
        )



    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching challenges: {str(e)}"
        )

@router.post("/challenges/complete")
def complete_challenge(user_id: str, challenge_id: int, db: Session = Depends(get_db)):
    try:
        uc = db.query(UserStressChallenge).filter_by(
            user_id=user_id, 
            challenge_id=challenge_id
        ).first()

        if not uc:
            uc = UserStressChallenge(
                user_id=user_id,
                challenge_id=challenge_id,
                completed=True,
                start_date=datetime.utcnow()
            )
            db.add(uc)
        else:
            uc.completed = True

        db.commit()
        return {
            "status": "success",
            "message": "Challenge marked as completed.",
            "challenge_id": challenge_id
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error completing challenge: {str(e)}"
        )