from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from models.database import Base
from models.database import SessionLocal
from models.schemas import Base
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean



router = APIRouter()
analyzer = SentimentIntensityAnalyzer()

# SQLAlchemy Post model
class GroupPost(Base):
    __tablename__ = "group_posts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    room = Column(String, index=True)
    content = Column(String)
    sentiment_score = Column(Float, nullable=True)
    is_approved = Column(Boolean, default=False)
    is_from_team = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

class PostRequest(BaseModel):
    user_id: str
    room: str
    content: str
    is_from_team: Optional[bool] = False  # if team posts directly

class PostResponse(BaseModel):
    id: int
    user_id: str
    room: str
    content: str
    sentiment_score: Optional[float]
    is_approved: bool
    is_from_team: bool
    timestamp: datetime

# Create post (requires review unless is_from_team=True)
@router.post("/groups/{room}/posts", response_model=PostResponse)
async def create_post(room: str, request: PostRequest):
    db = SessionLocal()
    sentiment = analyzer.polarity_scores(request.content)
    sentiment_score = sentiment["compound"]

    post = GroupPost(
        user_id=request.user_id,
        room=room,
        content=request.content,
        sentiment_score=sentiment_score,
        is_approved=request.is_from_team,  # auto-approve team content
        is_from_team=request.is_from_team,
    )

    db.add(post)
    db.commit()
    db.refresh(post)
    db.close()
    return post

# Get approved posts for room
@router.get("/groups/{room}/posts", response_model=List[PostResponse])
async def get_approved_posts(room: str):
    db = SessionLocal()
    posts = db.query(GroupPost).filter(
        GroupPost.room == room,
        GroupPost.is_approved == True
    ).order_by(GroupPost.timestamp.desc()).all()
    db.close()
    return posts
