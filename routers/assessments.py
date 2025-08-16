from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models.database import get_db
from models.schemas import AssessmentHistory
from datetime import datetime
from pydantic import BaseModel
from typing import List

router = APIRouter()

@router.get("/assessments/{user_id}")
def get_assessment_history(user_id: str, db: Session = Depends(get_db)):
    records = (
        db.query(AssessmentHistory)
        .filter_by(user_id=user_id)
        .order_by(AssessmentHistory.timestamp.asc())
        .all()
    )
    return [
        {
            "score": r.score,
            "severity": r.severity,
            "room_assigned": r.room_assigned,
            "timestamp": r.timestamp.strftime("%Y-%m-%d %H:%M")
        }
        for r in records
    ]



class GAD7Answer(BaseModel):
    question_id: int
    score: int  # 0-3 scale per GAD-7 standard

class AssessmentResponse(BaseModel):
    total_score: int
    interpretation: str
    room: str

@router.post("/assessment/gad7", response_model=AssessmentResponse)
async def submit_gad7(answers: List[GAD7Answer]):
    total_score = sum(answer.score for answer in answers)

    if total_score == 0:
        interp = "None"
        room = "none"
    elif total_score <= 4:
        interp = "Minimal anxiety"
        room = "minimal_anxiety"
    elif 5 <= total_score <= 9:
        interp = "Mild anxiety"
        room = "mild_anxiety"
    elif 10 <= total_score <= 14:
        interp = "Moderate anxiety"
        room = "moderate_anxiety"
    else:
        interp = "Severe anxiety"
        room = "severe_anxiety"

    return AssessmentResponse(total_score=total_score, interpretation=interp, room=room)