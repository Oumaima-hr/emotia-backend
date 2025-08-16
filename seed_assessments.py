from models.database import SessionLocal
from models.schemas import AssessmentHistory
from datetime import datetime, timedelta

db = SessionLocal()

def seed_assessments(user_id):
    base_date = datetime.utcnow() - timedelta(days=30)  # 30 days ago
    scores = [24, 18, 14, 10, 6, 2, 0]  # Sample PHQ-9 scores showing improvement
    severities = [
        "Severe depression",
        "Moderately severe depression",
        "Moderately severe depression",
        "Moderate depression",
        "Minimal depression",
        "Minimal depression",
        "None"
    ]
    rooms = [
        "severe_depression",
        "moderately_severe_depression",
        "moderately_severe_depression",
        "moderate_depression",
        "minimal_depression",
        "minimal_depression",
        "none"
    ]

    for i in range(len(scores)):
        assessment = AssessmentHistory(
            user_id=user_id,
            score=scores[i],
            severity=severities[i],
            room_assigned=rooms[i],
            timestamp=base_date + timedelta(days=i * 4)  # every 4 days
        )
        db.add(assessment)
    db.commit()
    print(f"✅ Seeded {len(scores)} assessments for user {user_id}")

if __name__ == "__main__":
    seed_assessments("user_d502ixsk6")
    db.close()
