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

    # Construct message for OpenRouter API (DeepSeek)
    messages = [
        {"role": "system", "content": "You are a compassionate assistant helping a user to improve their well-being. If they feel good, encourage them to maintain it. If they are struggling, provide emotional support and suggestions."},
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
                    "model": "deepseek/deepseek-r1-0528:free",
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 150
                }
            )
            response.raise_for_status()  # Raise an error for bad responses
            reply = response.json()['choices'][0]['message']['content'].strip()

    except httpx.RequestError as e:
        reply = "Sorry, I'm having trouble responding right now."
    except httpx.HTTPStatusError as e:
        reply = f"Error: {e.response.status_code} - {e.response.text}"

    return WellBeingResponse(
        reply=reply,
        sentiment_score=sentiment_score,
        timestamp=datetime.utcnow()
    )
