from fastapi import APIRouter
from typing import List
from models.schemas import GAD7Answer, GAD7Response

router = APIRouter()

@router.post("/assessment/gad7", response_model=GAD7Response)
async def submit_gad7_assessment(answers: List[GAD7Answer]):
    total_score = sum(answer.score for answer in answers)

    if total_score <= 4:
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

    return GAD7Response(total_score=total_score, interpretation=interp, room=room)
