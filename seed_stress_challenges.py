from datetime import datetime
from models.database import SessionLocal
from models.schemas import StressChallenge

# Full 30-day scientifically-based challenges for each stress severity level
stress_challenges = {
    "minimal_stress": [
        {"day": 1, "title": "Morning breathing exercise", "description": "Start your day with 5 minutes of deep breathing."},
        {"day": 2, "title": "Take a tech break", "description": "Disconnect from digital devices for 1 hour."},
        {"day": 3, "title": "Gentle stretching", "description": "Do 10 minutes of light stretching."},
        {"day": 4, "title": "Express gratitude", "description": "Write down three things you're thankful for."},
        {"day": 5, "title": "Nature walk", "description": "Spend 15 minutes walking in nature."},
        {"day": 6, "title": "Hydration check", "description": "Drink at least 8 glasses of water today."},
        {"day": 7, "title": "Digital sunset", "description": "Avoid screens 1 hour before bedtime."},
        {"day": 8, "title": "Positive affirmation", "description": "Repeat a positive statement about yourself."},
        {"day": 9, "title": "Declutter space", "description": "Organize one small area of your living space."},
        {"day": 10, "title": "Mindful eating", "description": "Eat one meal slowly and without distractions."},
        {"day": 11, "title": "Laughter therapy", "description": "Watch something funny or recall a humorous memory."},
        {"day": 12, "title": "Evening wind-down", "description": "Create a relaxing pre-sleep routine."},
        {"day": 13, "title": "Social connection", "description": "Reach out to a friend or family member."},
        {"day": 14, "title": "Progressive muscle relaxation", "description": "Practice tensing and relaxing muscle groups."},
        {"day": 15, "title": "Aromatherapy", "description": "Use calming scents like lavender or chamomile."},
        {"day": 16, "title": "Digital declutter", "description": "Organize your digital files or emails."},
        {"day": 17, "title": "Creative expression", "description": "Engage in a creative activity for 15 minutes."},
        {"day": 18, "title": "Gratitude reflection", "description": "Reflect on positive aspects of your day."},
        {"day": 19, "title": "Posture check", "description": "Practice good posture for 30 minutes."},
        {"day": 20, "title": "Compliment someone", "description": "Give a genuine compliment to another person."},
        {"day": 21, "title": "Herbal tea break", "description": "Enjoy a cup of caffeine-free herbal tea."},
        {"day": 22, "title": "Light exercise", "description": "Engage in 20 minutes of gentle movement."},
        {"day": 23, "title": "Digital boundaries", "description": "Set specific times for checking emails/social media."},
        {"day": 24, "title": "Mindful shower", "description": "Pay attention to the sensory experience of showering."},
        {"day": 25, "title": "Stress journal", "description": "Write about what's causing you stress."},
        {"day": 26, "title": "Comfort activity", "description": "Do something that makes you feel safe and content."},
        {"day": 27, "title": "Deep breathing", "description": "Practice 4-7-8 breathing technique."},
        {"day": 28, "title": "Positive media", "description": "Consume uplifting content."},
        {"day": 29, "title": "Self-massage", "description": "Massage your hands, feet, or neck for 5 minutes."},
        {"day": 30, "title": "Progress review", "description": "Reflect on your stress management improvements."},
    ],
    
    "moderate_stress": [
        {"day": 1, "title": "Identify stress triggers", "description": "List situations that increase your stress."},
        {"day": 2, "title": "Breath focus", "description": "Practice 10 minutes of diaphragmatic breathing."},
        {"day": 3, "title": "Time management", "description": "Prioritize and schedule your tasks for the day."},
        {"day": 4, "title": "Cognitive restructuring", "description": "Challenge one negative thought today."},
        {"day": 5, "title": "Physical activity", "description": "Engage in 30 minutes of moderate exercise."},
        {"day": 6, "title": "Relaxation techniques", "description": "Try progressive muscle relaxation."},
        {"day": 7, "title": "Social support", "description": "Connect with someone about your stress."},
        {"day": 8, "title": "Mindfulness practice", "description": "Spend 15 minutes in mindful meditation."},
        {"day": 9, "title": "Healthy boundaries", "description": "Say no to one unnecessary demand today."},
        {"day": 10, "title": "Sleep hygiene", "description": "Improve your bedtime routine."},
        {"day": 11, "title": "Problem-solving", "description": "Break down a stressor into manageable steps."},
        {"day": 12, "title": "Gratitude practice", "description": "List five things you appreciate."},
        {"day": 13, "title": "Digital detox", "description": "Take a 2-hour break from screens."},
        {"day": 14, "title": "Self-compassion", "description": "Write a kind letter to yourself."},
        {"day": 15, "title": "Stress journaling", "description": "Write about your stress responses."},
        {"day": 16, "title": "Nature therapy", "description": "Spend 30 minutes in a natural setting."},
        {"day": 17, "title": "Assertiveness practice", "description": "Express a need clearly today."},
        {"day": 18, "title": "Relaxing imagery", "description": "Visualize a peaceful scene for 10 minutes."},
        {"day": 19, "title": "Body scan", "description": "Perform a 15-minute body scan meditation."},
        {"day": 20, "title": "Hobby time", "description": "Engage in a favorite activity for 30 minutes."},
        {"day": 21, "title": "Nutrition focus", "description": "Eat balanced, stress-reducing foods."},
        {"day": 22, "title": "Laughter break", "description": "Watch a comedy or funny videos."},
        {"day": 23, "title": "Stress monitoring", "description": "Track your stress levels throughout the day."},
        {"day": 24, "title": "Mini vacation", "description": "Take a mental break with guided imagery."},
        {"day": 25, "title": "Decluttering", "description": "Organize one stressful area of your environment."},
        {"day": 26, "title": "Positive affirmations", "description": "Repeat empowering statements."},
        {"day": 27, "title": "Music therapy", "description": "Listen to calming music for 20 minutes."},
        {"day": 28, "title": "Volunteer work", "description": "Help someone else to gain perspective."},
        {"day": 29, "title": "Yoga practice", "description": "Do 30 minutes of gentle yoga."},
        {"day": 30, "title": "Reflection", "description": "Review what stress management tools worked best."},
    ],
    
    # Add severe_stress if needed
}

def seed_stress_challenges():
    db = SessionLocal()
    try:
        for level, challenges in stress_challenges.items():
            for challenge in challenges:
                db_challenge = StressChallenge(
                    level=level,
                    title=challenge["title"],
                    description=challenge["description"]
                )
                db.add(db_challenge)
        db.commit()
        print("✅ Stress challenges seeded successfully.")
    except Exception as e:
        db.rollback()
        print(f"❌ Failed to seed stress challenges: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_stress_challenges()