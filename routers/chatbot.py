import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import httpx

router = APIRouter()

analyzer = SentimentIntensityAnalyzer()

# Load OpenRouter API key and URL from the environment variables
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_URL = "https://openrouter.ai/api/v1/chat/completions"  # OpenRouter endpoint

# Define a Pydantic model for the request and response
class WellBeingRequest(BaseModel):
    user_id: str
    message: str
    severity: str  # The user's severity, which impacts the responses

class WellBeingResponse(BaseModel):
    reply: str
    sentiment_score: float
    timestamp: datetime

@router.post("/wellbeing", response_model=WellBeingResponse)
async def wellbeing_response(request: WellBeingRequest):
    sentiment = analyzer.polarity_scores(request.message)
    sentiment_score = sentiment["compound"]

    # Construct the message for OpenRouter API
    prompt_base = {
        "Minimal depression": "You're doing great! Keep up the positive thoughts. Would you like some tips on maintaining this well-being?",
        "Moderate depression": "It seems you're going through a rough patch. I’m here to support you. Would you like some advice on handling it?",
        "Moderately severe depression": "I'm really sorry you're feeling this way. Please talk to a professional, but I’m here to help. Would you like resources?",
        "Severe depression": "I'm very concerned for you. Please reach out to a professional. I can help you find one or a helpline if you need it.",
        "None": "You're doing fantastic! Keep going and let's make sure you maintain your positive mindset.",
    }

    # Use severity to get the appropriate prompt for the user
    user_prompt = prompt_base.get(request.severity, "I'm here to support your well-being.")

    messages = [
        {"role": "system", "content": user_prompt},
        {"role": "user", "content": request.message}
    ]

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                DEEPSEEK_API_URL,
                headers={
                    "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "deepseek/deepseek-r1-0528:free",  # Correct model ID
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 150
                }
            )
            response.raise_for_status()  # Raise an error for bad responses
            reply = response.json()['choices'][0]['message']['content'].strip()

    except httpx.RequestError as e:
        reply = "Sorry, I'm having trouble responding right now. Please try again later."
    except httpx.HTTPStatusError as e:
        reply = f"Error: {e.response.status_code} - {e.response.text}"

    return WellBeingResponse(
        reply=reply,
        sentiment_score=sentiment_score,
        timestamp=datetime.utcnow()
    )
