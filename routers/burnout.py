from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.database import get_db
from models.schemas import (
    BurnoutPost,
    BurnoutPostCreate,
    BurnoutPostResponse,
    BurnoutChallenge,
    UserBurnoutChallenge,
    BurnoutChallengeResponse
)
from datetime import datetime
from typing import List

router = APIRouter(prefix="/burnout", tags=["burnout"])

# Posts endpoints (unchanged from your original)
@router.get("/posts/{room}", response_model=List[BurnoutPostResponse])
def get_posts(room: str, db: Session = Depends(get_db)):
    try:
        posts = db.query(BurnoutPost).filter(
            BurnoutPost.room == room,
            BurnoutPost.is_approved == True
        ).order_by(BurnoutPost.timestamp.desc()).all()
        return posts if posts else []
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching posts: {str(e)}"
        )

@router.post("/posts/{room}", response_model=BurnoutPostResponse)
def create_post(room: str, post: BurnoutPostCreate, db: Session = Depends(get_db)):
    try:
        db_post = BurnoutPost(
            room=room,
            user_id=post.user_id,
            content=post.content,
            sentiment_score=post.sentiment_score,
            is_approved=post.is_approved,
            is_from_team=post.is_from_team,
            timestamp=datetime.utcnow()
        )
        db.add(db_post)
        db.commit()
        db.refresh(db_post)
        return db_post
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error creating post: {str(e)}"
        )

# Challenges endpoints (aligned with stress.py structure)
@router.get("/challenges/{level}/{user_id}", response_model=List[BurnoutChallengeResponse])
def get_challenges(level: str, user_id: str, db: Session = Depends(get_db)):
    try:
        today = datetime.utcnow().date()

        # Debug: Print the request parameters
        print(f"Fetching challenges for level: {level}, user: {user_id}")

        # Fetch all challenges for the level with ordering
        challenges = db.query(BurnoutChallenge).filter(
            BurnoutChallenge.level == level
        ).order_by(BurnoutChallenge.id).all()

        # Debug: Print the challenges fetched
        print(f"Fetched challenges for level {level}: {len(challenges)} challenges found")
        for c in challenges:
            print(f"Challenge ID: {c.id}, Title: {c.title}, Level: {c.level}")

        if not challenges:
            return []  # Return empty list if none found

        response = []
        for challenge in challenges:
            # Find or create user challenge progress
            user_challenge = db.query(UserBurnoutChallenge).filter_by(
                user_id=user_id,
                challenge_id=challenge.id
            ).first()

            if not user_challenge:
                user_challenge = UserBurnoutChallenge(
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

            response.append(BurnoutChallengeResponse(
                id=challenge.id,
                level=challenge.level,  # Added level to response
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

@router.post("/challenges/complete")
def complete_challenge(user_id: str, challenge_id: int, db: Session = Depends(get_db)):
    try:
        # Debug: Print completion attempt
        print(f"Marking challenge {challenge_id} as complete for user {user_id}")

        uc = db.query(UserBurnoutChallenge).filter_by(
            user_id=user_id, 
            challenge_id=challenge_id
        ).first()

        if not uc:
            uc = UserBurnoutChallenge(
                user_id=user_id,
                challenge_id=challenge_id,
                completed=True,
                start_date=datetime.utcnow()
            )
            db.add(uc)
        else:
            uc.completed = True

        db.commit()
        
        # Debug: Print success
        print(f"Successfully marked challenge {challenge_id} as complete")
        
        return {
            "status": "success",
            "message": "Challenge marked as completed.",
            "challenge_id": challenge_id,
            "completed": True
        }
    except Exception as e:
        db.rollback()
        # Debug: Print error
        print(f"Error completing challenge: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error completing challenge: {str(e)}"
        )