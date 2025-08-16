from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from typing import Optional, List

from utils.logging_utils import log_interaction

router = APIRouter()
analyzer = SentimentIntensityAnalyzer()

mood_entries = []

class MoodEntry(BaseModel):
    user_id: str
    mood_score: int
    journal_text: Optional[str] = None
    timestamp: Optional[datetime] = None
    sentiment_score: Optional[float] = None

@router.post("/mood")
async def add_mood_entry(entry: MoodEntry):
    if entry.timestamp is None:
        entry.timestamp = datetime.utcnow()

    if entry.journal_text:
        sentiment = analyzer.polarity_scores(entry.journal_text)
        entry.sentiment_score = sentiment["compound"]
        # ⏺️ Log journal entry
        log_interaction(
            user_id=entry.user_id,
            type_="journal",
            content=entry.journal_text,
            sentiment=entry.sentiment_score
        )
    else:
        entry.sentiment_score = None

    # ⏺️ Log mood entry
    log_interaction(
        user_id=entry.user_id,
        type_="mood",
        content=str(entry.mood_score),
        sentiment=None
    )

    mood_entries.append(entry)
    return {"message": "Mood entry saved", "entry": entry}

@router.get("/mood/{user_id}", response_model=List[MoodEntry])
async def get_mood_entries(user_id: str):
    return [entry for entry in mood_entries if entry.user_id == user_id]
