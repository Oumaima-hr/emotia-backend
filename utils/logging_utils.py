from models.database import SessionLocal
from models.schemas import Interaction

def log_interaction(user_id: str, type_: str, content: str, sentiment: float = None):
    db = SessionLocal()
    new_log = Interaction(
        user_id=user_id,
        type=type_,
        content=content,
        sentiment_score=sentiment,
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    db.close()
    return new_log
