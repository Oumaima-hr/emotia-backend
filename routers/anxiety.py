from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.schemas import (
    AnxietyPostResponse,
    AnxietyChallengeResponse,
    UserAnxietyChallengeResponse,
    AnxietyPost,
    AnxietyChallenge,
    UserAnxietyChallenge,
)
from models.database import get_db
from typing import List
from datetime import datetime

router = APIRouter(prefix="/anxiety", tags=["anxiety"])

# Posts endpoints
@router.get("/posts/{room}", response_model=List[AnxietyPostResponse])
def get_posts(room: str, db: Session = Depends(get_db)):
    try:
        print(f"🔵 Fetching posts for room: {room}")  # Debug logging
        posts = db.query(AnxietyPost).filter(
            AnxietyPost.room == room,
            AnxietyPost.is_approved == True
        ).all()
        print(f"🟢 Found {len(posts)} posts")  # Debug logging
        return posts
    except Exception as e:
        print(f"🔴 Error fetching posts: {str(e)}")  # Error logging
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/posts/{room}", response_model=AnxietyPostResponse)
def create_post(room: str, post: AnxietyPostResponse, db: Session = Depends(get_db)):
    try:
        print(f"🔵 Creating post in room: {room}")  # Debug logging
        db_post = AnxietyPost(
            user_id=post.user_id,
            room=room,
            content=post.content,
            sentiment_score=post.sentiment_score,
            is_approved=False,  # New posts require moderation
            is_from_team=post.is_from_team,
            timestamp=datetime.utcnow()
        )
        db.add(db_post)
        db.commit()
        db.refresh(db_post)
        print(f"🟢 Created post with ID: {db_post.id}")  # Debug logging
        return db_post
    except Exception as e:
        db.rollback()
        print(f"🔴 Error creating post: {str(e)}")  # Error logging
        raise HTTPException(status_code=500, detail=str(e))

# Challenges endpoints
@router.get("/challenges/{level}/{user_id}", response_model=List[AnxietyChallengeResponse])
def get_challenges(level: str, user_id: str, db: Session = Depends(get_db)):
    try:
        print(f"🔵 Fetching challenges for {user_id} in {level}")  # Debug logging
        
        # Get challenges with explicit limit and ordering
        challenges = db.query(AnxietyChallenge)\
                      .filter(AnxietyChallenge.level == level)\
                      .order_by(AnxietyChallenge.id)\
                      .limit(30)\
                      .all()
        
        print(f"🟢 Found {len(challenges)} base challenges")  # Debug logging
        
        response = []
        today = datetime.utcnow().date()

        for c in challenges:
            # Check for existing user challenge record
            user_challenge = db.query(UserAnxietyChallenge)\
                              .filter_by(user_id=user_id, challenge_id=c.id)\
                              .first()

            # Create new user challenge if doesn't exist
            if not user_challenge:
                user_challenge = UserAnxietyChallenge(
                    user_id=user_id,
                    challenge_id=c.id,
                    completed=False,
                    start_date=today
                )
                db.add(user_challenge)
                db.commit()
                print(f"🟡 Created new user challenge record for challenge {c.id}")  # Debug logging

            # Calculate unlock status
            days_since_start = (today - user_challenge.start_date.date()).days
            is_unlocked = c.id <= (days_since_start + 1)

            response.append({
                "id": c.id,
                "level": c.level,
                "title": c.title,
                "description": c.description,
                "completed": user_challenge.completed,
                "unlocked": is_unlocked
            })

        print(f"🟢 Returning {len(response)} formatted challenges")  # Debug logging
        return response
        
    except Exception as e:
        print(f"🔴 Error fetching challenges: {str(e)}")  # Error logging
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/challenges/complete")
def complete_challenge(user_id: str, challenge_id: int, db: Session = Depends(get_db)):
    try:
        print(f"🔵 Marking challenge {challenge_id} complete for user {user_id}")  # Debug logging
        
        user_challenge = db.query(UserAnxietyChallenge)\
                          .filter_by(user_id=user_id, challenge_id=challenge_id)\
                          .first()
        
        if not user_challenge:
            user_challenge = UserAnxietyChallenge(
                user_id=user_id,
                challenge_id=challenge_id,
                completed=True,
                start_date=datetime.utcnow()
            )
            db.add(user_challenge)
            print(f"🟡 Created new completed challenge record")  # Debug logging
        else:
            user_challenge.completed = True
            print(f"🟡 Updated existing challenge record")  # Debug logging
        
        db.commit()
        print(f"🟢 Successfully marked challenge complete")  # Debug logging
        return {"message": "Challenge marked as completed."}
        
    except Exception as e:
        db.rollback()
        print(f"🔴 Error completing challenge: {str(e)}")  # Error logging
        raise HTTPException(status_code=500, detail=str(e))