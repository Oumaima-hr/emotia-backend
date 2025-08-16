from datetime import datetime
from models.database import SessionLocal
from models.schemas import BurnoutChallenge

# Full 30-day scientifically-based challenges for each burnout severity level
burnout_challenges = {
    "minimal_burnout": [
        {"day": 1, "title": "Set Boundaries", "description": "Practice saying no to non-essential tasks to protect your energy."},
        {"day": 2, "title": "Take Mini Breaks", "description": "Take 5-minute breaks every hour during work to refresh."},
        {"day": 3, "title": "Practice Deep Breathing", "description": "Spend 5 minutes doing diaphragmatic breathing exercises."},
        {"day": 4, "title": "Write a Gratitude List", "description": "List three positive things about your day."},
        {"day": 5, "title": "Engage in Light Exercise", "description": "Go for a 15-minute walk or do gentle stretches."},
        {"day": 6, "title": "Limit Social Media", "description": "Reduce your social media use by 30% today."},
        {"day": 7, "title": "Practice Mindfulness", "description": "Spend 5 minutes focusing on your breath or senses."},
        {"day": 8, "title": "Connect with a Friend", "description": "Reach out to a friend for a short chat."},
        {"day": 9, "title": "Avoid Multitasking", "description": "Focus on one task at a time to improve efficiency."},
        {"day": 10, "title": "Organize Your Workspace", "description": "Spend 10 minutes tidying your work area."},
        {"day": 11, "title": "Eat a Nutritious Meal", "description": "Prepare and eat a balanced meal with protein and veggies."},
        {"day": 12, "title": "Get Adequate Sleep", "description": "Aim for 7-8 hours of quality sleep tonight."},
        {"day": 13, "title": "Practice Positive Affirmations", "description": "Repeat 5 affirmations to boost confidence."},
        {"day": 14, "title": "Limit Caffeine", "description": "Avoid caffeine after noon."},
        {"day": 15, "title": "Listen to Relaxing Music", "description": "Spend 10 minutes listening to calming music."},
        {"day": 16, "title": "Take a Digital Detox", "description": "Avoid screens for 1 hour this evening."},
        {"day": 17, "title": "Practice Journaling", "description": "Write about your feelings and thoughts for 10 minutes."},
        {"day": 18, "title": "Try Aromatherapy", "description": "Use lavender or eucalyptus oils to relax."},
        {"day": 19, "title": "Engage in a Hobby", "description": "Spend 20 minutes doing something you enjoy."},
        {"day": 20, "title": "Set a Realistic Goal", "description": "Identify one achievable goal for today."},
        {"day": 21, "title": "Drink Water Regularly", "description": "Stay hydrated by drinking at least 8 glasses of water."},
        {"day": 22, "title": "Practice Gentle Yoga", "description": "Follow a 15-minute gentle yoga routine."},
        {"day": 23, "title": "Avoid Negative News", "description": "Limit exposure to stressful news today."},
        {"day": 24, "title": "Laugh More", "description": "Watch a funny video or read jokes."},
        {"day": 25, "title": "Practice Grounding", "description": "Use the 5-4-3-2-1 technique to stay present."},
        {"day": 26, "title": "Practice Time Management", "description": "Use a planner to schedule your tasks."},
        {"day": 27, "title": "Declutter a Small Space", "description": "Organize one small area to feel more in control."},
        {"day": 28, "title": "Spend Time in Nature", "description": "Spend 20 minutes outside in a natural setting."},
        {"day": 29, "title": "Practice Self-Compassion", "description": "Be kind to yourself throughout the day."},
        {"day": 30, "title": "Avoid Overcommitment", "description": "Say no to additional obligations."},
    ],
    
    "moderate_burnout": [
        {"day": 1, "title": "Progressive Muscle Relaxation", "description": "Spend 10 minutes tensing and relaxing muscle groups."},
        {"day": 2, "title": "Plan a Fun Activity", "description": "Schedule a leisure activity this week."},
        {"day": 3, "title": "Practice Deep Breathing", "description": "Use box breathing for 5 minutes to calm anxiety."},
        {"day": 4, "title": "Connect with Support", "description": "Talk to a trusted friend or counselor."},
        {"day": 5, "title": "Establish a Sleep Routine", "description": "Go to bed and wake up at the same time daily."},
        {"day": 6, "title": "Limit Social Media Use", "description": "Reduce social media time to 30 minutes."},
        {"day": 7, "title": "Practice Mindfulness Meditation", "description": "Try a 10-minute guided meditation."},
        {"day": 8, "title": "Take Regular Breaks", "description": "Take a 5-minute break every hour."},
        {"day": 9, "title": "Practice Positive Self-Talk", "description": "Replace negative thoughts with positive ones."},
        {"day": 10, "title": "Engage in Moderate Exercise", "description": "Do 20 minutes of moderate-intensity exercise."},
        {"day": 11, "title": "Avoid Alcohol", "description": "Avoid alcohol consumption today."},
        {"day": 12, "title": "Practice Journaling", "description": "Write about your feelings and progress."},
        {"day": 13, "title": "Set Realistic Expectations", "description": "Adjust your goals to be achievable."},
        {"day": 14, "title": "Seek Feedback", "description": "Ask for feedback to improve work-life balance."},
        {"day": 15, "title": "Limit Caffeine", "description": "Avoid caffeine after 2 PM."},
        {"day": 16, "title": "Declutter Work Area", "description": "Organize your workspace for better focus."},
        {"day": 17, "title": "Practice Visualization", "description": "Visualize a peaceful place for 10 minutes."},
        {"day": 18, "title": "Engage in Creative Activities", "description": "Try drawing, painting, or writing."},
        {"day": 19, "title": "Practice Assertiveness", "description": "Express your needs respectfully."},
        {"day": 20, "title": "Limit Negative Influences", "description": "Avoid negative people or situations."},
        {"day": 21, "title": "Use Relaxation Apps", "description": "Try apps for stress management."},
        {"day": 22, "title": "Practice Time Management", "description": "Prioritize tasks and deadlines."},
        {"day": 23, "title": "Spend Time Outdoors", "description": "Go outside for fresh air daily."},
        {"day": 24, "title": "Eat Balanced Meals", "description": "Focus on nutritious meals."},
        {"day": 25, "title": "Practice Self-Care", "description": "Do something nice for yourself daily."},
        {"day": 26, "title": "Limit Work Hours", "description": "Stick to your planned work hours."},
        {"day": 27, "title": "Avoid Overworking", "description": "Take breaks before feeling overwhelmed."},
        {"day": 28, "title": "Practice Gratitude", "description": "Write down things you are thankful for."},
        {"day": 29, "title": "Set Boundaries", "description": "Protect your personal time."},
        {"day": 30, "title": "Seek Professional Help", "description": "Consider counseling if stress worsens."},
    ],
    
    "severe_burnout": [
        {"day": 1, "title": "Seek Professional Counseling", "description": "Make an appointment with a mental health professional."},
        {"day": 2, "title": "Take a Mental Health Day", "description": "Take a day off work to rest and recharge."},
        {"day": 3, "title": "Practice Mindfulness Meditation", "description": "Engage in a 15-minute mindfulness meditation session."},
        {"day": 4, "title": "Create a Self-Care Plan", "description": "List daily activities to care for yourself."},
        {"day": 5, "title": "Avoid Overcommitment", "description": "Say no to extra responsibilities."},
        {"day": 6, "title": "Practice Deep Breathing", "description": "Use breathing techniques to reduce stress."},
        {"day": 7, "title": "Set Work Boundaries", "description": "Limit work hours and avoid overtime."},
        {"day": 8, "title": "Engage in Physical Activity", "description": "Do light exercise like walking or yoga."},
        {"day": 9, "title": "Connect with Support Network", "description": "Reach out to trusted friends or family."},
        {"day": 10, "title": "Limit Screen Time", "description": "Reduce screen exposure especially before bed."},
        {"day": 11, "title": "Prioritize Sleep", "description": "Maintain a consistent sleep schedule."},
        {"day": 12, "title": "Use Grounding Techniques", "description": "Practice 5-4-3-2-1 sensory grounding."},
        {"day": 13, "title": "Avoid Substance Use", "description": "Limit alcohol and avoid drugs."},
        {"day": 14, "title": "Practice Relaxation Exercises", "description": "Try progressive muscle relaxation."},
        {"day": 15, "title": "Journal Your Thoughts", "description": "Write about your feelings daily."},
        {"day": 16, "title": "Practice Self-Compassion", "description": "Be gentle with yourself."},
        {"day": 17, "title": "Seek Social Support", "description": "Talk with supportive people."},
        {"day": 18, "title": "Limit Noise", "description": "Create a quiet environment."},
        {"day": 19, "title": "Eat a Healthy Diet", "description": "Focus on balanced nutrition."},
        {"day": 20, "title": "Engage in Creative Outlets", "description": "Try painting, writing, or music."},
        {"day": 21, "title": "Practice Time Management", "description": "Organize your day effectively."},
        {"day": 22, "title": "Limit Negative Self-Talk", "description": "Challenge and replace negative thoughts."},
        {"day": 23, "title": "Avoid Perfectionism", "description": "Set realistic expectations."},
        {"day": 24, "title": "Take Time for Hobbies", "description": "Engage in activities you love."},
        {"day": 25, "title": "Use Relaxation Apps", "description": "Try apps designed for stress relief."},
        {"day": 26, "title": "Seek Feedback", "description": "Ask trusted individuals for advice."},
        {"day": 27, "title": "Practice Assertiveness", "description": "Express your needs clearly."},
        {"day": 28, "title": "Avoid Burnout Triggers", "description": "Identify and minimize stressors."},
        {"day": 29, "title": "Prioritize Self-Care", "description": "Make self-care a daily habit."},
        {"day": 30, "title": "Connect with Nature", "description": "Spend time outdoors daily."},
    ]
}

def seed_burnout_challenges():
    db = SessionLocal()
    try:
        for level, challenges in burnout_challenges.items():
            for challenge in challenges:
                db_challenge = BurnoutChallenge(
                    level=level,
                    title=challenge["title"],
                    description=challenge["description"]
                )
                db.add(db_challenge)
        db.commit()
        print("✅ Burnout challenges seeded successfully.")
    except Exception as e:
        db.rollback()
        print(f"❌ Failed to seed burnout challenges: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_burnout_challenges()