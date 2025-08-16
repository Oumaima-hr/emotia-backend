from dotenv import load_dotenv
import os
load_dotenv()
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from routers import chatbot
from routers import mood
from routers import group
from routers import gamification
from routers import challenges
from routers import assessments
from routers import gad7
from routers import anxiety

from routers import stress
from routers import burnout


app = FastAPI()


app.include_router(chatbot)
app.include_router(mood)
app.include_router(group)
app.include_router(gamification)
app.include_router(challenges.router, prefix="/challenges", tags=["challenges"])
app.include_router(assessments.router)
app.include_router(gad7.router)
app.include_router(anxiety)
app.include_router(assessments.router)
app.include_router(stress.router)
app.include_router(burnout.router)

# CORS setup
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # React frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----- Assessment Models and Endpoint -----

class AssessmentAnswer(BaseModel):
    question_id: int
    score: int  # 0-3 scale per PHQ-9 standard

class AssessmentResponse(BaseModel):
    total_score: int
    interpretation: str
    room: str  # ✅ Add this line


from models.schemas import AssessmentHistory
from models.database import SessionLocal

@app.post("/assessment", response_model=AssessmentResponse)
async def submit_assessment(answers: List[AssessmentAnswer]):
    total_score = sum(answer.score for answer in answers)

    if total_score == 0:
        interp = "None"
        room = "none"
    elif total_score <= 4:
        interp = "Minimal depression"
        room = "minimal_depression"
    elif 5 <= total_score <= 9:
        interp = "Moderate depression"
        room = "moderate_depression"
    elif 10 <= total_score <= 14:
        interp = "Moderately severe depression"
        room = "moderately_severe_depression"
    else:
        interp = "Severe depression"
        room = "severe_depression"

    # Save to assessment history table
    db = SessionLocal()
    new_record = AssessmentHistory(
        user_id="user_d502ixsk6",  # replace with real user_id logic
        score=total_score,
        severity=interp,
        room_assigned=room
    )
    db.add(new_record)
    db.commit()
    db.close()

    return AssessmentResponse(total_score=total_score, interpretation=interp, room=room)



# ----- Chatbot Models and Endpoint -----

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

@app.post("/chatbot", response_model=ChatResponse)
async def chatbot_response(chat: ChatRequest):
    # Simple echo chatbot placeholder
    reply = f"You said: {chat.message}"
    return ChatResponse(reply=reply)

# ----- Mood and Journal Models and Endpoints -----

class MoodEntry(BaseModel):
    date: Optional[datetime] = None
    mood_score: int  # e.g., 1-10 scale
    journal_text: Optional[str] = None

mood_entries: List[MoodEntry] = []

@app.post("/mood")
async def add_mood_entry(entry: MoodEntry):
    if entry.date is None:
        entry.date = datetime.utcnow()
    mood_entries.append(entry)
    return {"message": "Mood entry added", "entry": entry}

@app.get("/mood", response_model=List[MoodEntry])
async def get_mood_entries():
    return mood_entries
