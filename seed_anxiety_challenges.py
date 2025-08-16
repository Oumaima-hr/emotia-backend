# seed_anxiety_challenges.py

from datetime import datetime
from models.database import SessionLocal
from models.schemas import AnxietyChallenge

# Full 30-day scientifically-based challenges for each anxiety severity level
anxiety_challenges = {
    "minimal_anxiety": [
        {"day": 1, "title": "Practice diaphragmatic breathing", "description": "Spend 5 minutes practicing deep belly breathing to calm your nervous system."},
        {"day": 2, "title": "Mindful observation", "description": "Observe your surroundings mindfully for 10 minutes without judgment."},
        {"day": 3, "title": "Gentle stretching", "description": "Engage in 10 minutes of gentle stretching exercises."},
        {"day": 4, "title": "Gratitude journaling", "description": "Write down three things you are grateful for today."},
        {"day": 5, "title": "Take a nature walk", "description": "Walk outdoors and focus on the natural sights and sounds."},
        {"day": 6, "title": "Limit caffeine intake", "description": "Reduce or avoid caffeine to lessen anxiety symptoms."},
        {"day": 7, "title": "Body scan meditation", "description": "Perform a 10-minute body scan meditation focusing on relaxation."},
        {"day": 8, "title": "Connect with a friend", "description": "Reach out to someone you trust and have a positive conversation."},
        {"day": 9, "title": "Set small achievable goals", "description": "Write down one small goal to accomplish today."},
        {"day": 10, "title": "Listen to calming music", "description": "Spend time listening to music that relaxes you."},
        {"day": 11, "title": "Limit screen time before bed", "description": "Avoid screens for at least one hour before sleep."},
        {"day": 12, "title": "Practice positive affirmations", "description": "Repeat three positive statements about yourself."},
        {"day": 13, "title": "Engage in a hobby", "description": "Spend 20 minutes doing an activity you enjoy."},
        {"day": 14, "title": "Practice progressive muscle relaxation", "description": "Tense and relax muscle groups progressively for 10 minutes."},
        {"day": 15, "title": "Focus on your breath", "description": "Take 10 deep, slow breaths when feeling anxious."},
        {"day": 16, "title": "Write down your worries", "description": "Spend 10 minutes writing your worries and letting them go."},
        {"day": 17, "title": "Visualization of safe place", "description": "Visualize a place where you feel safe and calm for 10 minutes."},
        {"day": 18, "title": "Avoid alcohol and nicotine", "description": "Avoid substances that can increase anxiety symptoms."},
        {"day": 19, "title": "Practice grounding with 5 senses", "description": "Name 5 things you see, 4 you feel, 3 you hear, 2 you smell, 1 you taste."},
        {"day": 20, "title": "Plan a healthy meal", "description": "Prepare or plan to eat a nutritious meal."},
        {"day": 21, "title": "Take breaks throughout the day", "description": "Schedule short breaks to relax during your day."},
        {"day": 22, "title": "Set boundaries on work", "description": "Limit work hours and respect your downtime."},
        {"day": 23, "title": "Practice mindful eating", "description": "Eat slowly and focus on the tastes and textures."},
        {"day": 24, "title": "Engage in light physical activity", "description": "Walk or stretch for 15 minutes."},
        {"day": 25, "title": "Reflect on achievements", "description": "Write down three things you did well recently."},
        {"day": 26, "title": "Practice self-compassion", "description": "Be kind to yourself as you would to a friend."},
        {"day": 27, "title": "Create a relaxing bedtime routine", "description": "Establish habits that help you wind down."},
        {"day": 28, "title": "Avoid stimulants late in the day", "description": "No caffeine or energy drinks after noon."},
        {"day": 29, "title": "Practice gentle yoga", "description": "Do 15 minutes of gentle yoga stretches."},
        {"day": 30, "title": "Review your progress", "description": "Look back at your 30-day journey and note improvements."},
    ],

    "mild_anxiety": [
        {"day": 1, "title": "Identify anxious thoughts", "description": "Write down anxious thoughts and their triggers."},
        {"day": 2, "title": "Challenge negative thoughts", "description": "Practice questioning and reframing anxious thoughts."},
        {"day": 3, "title": "Set realistic goals", "description": "Break down tasks into small, manageable steps."},
        {"day": 4, "title": "Practice mindfulness meditation", "description": "Spend 10 minutes meditating mindfully."},
        {"day": 5, "title": "Keep a worry journal", "description": "Write your worries and then set them aside."},
        {"day": 6, "title": "Practice progressive muscle relaxation", "description": "Tense and release muscle groups systematically."},
        {"day": 7, "title": "Limit avoidance behaviors", "description": "Gradually face situations you usually avoid."},
        {"day": 8, "title": "Exercise regularly", "description": "Engage in moderate exercise at least 3 times a week."},
        {"day": 9, "title": "Learn grounding techniques", "description": "Use 5-4-3-2-1 grounding to manage panic."},
        {"day": 10, "title": "Improve sleep hygiene", "description": "Set consistent sleep times and create a restful environment."},
        {"day": 11, "title": "Practice diaphragmatic breathing", "description": "Use deep belly breathing to reduce anxiety."},
        {"day": 12, "title": "Engage in social support", "description": "Reach out to friends or family for support."},
        {"day": 13, "title": "Limit caffeine and alcohol", "description": "Reduce intake to minimize anxiety triggers."},
        {"day": 14, "title": "Practice visualization", "description": "Visualize calming scenes or positive outcomes."},
        {"day": 15, "title": "Use positive self-talk", "description": "Replace negative thoughts with affirming ones."},
        {"day": 16, "title": "Plan enjoyable activities", "description": "Schedule activities that make you feel good."},
        {"day": 17, "title": "Practice assertiveness skills", "description": "Express your needs and feelings confidently."},
        {"day": 18, "title": "Limit exposure to stressors", "description": "Identify and reduce sources of stress."},
        {"day": 19, "title": "Use problem-solving strategies", "description": "Break down problems and find actionable solutions."},
        {"day": 20, "title": "Practice acceptance", "description": "Learn to accept things beyond your control."},
        {"day": 21, "title": "Monitor physical symptoms", "description": "Keep track of symptoms and discuss with a professional if needed."},
        {"day": 22, "title": "Practice relaxation exercises", "description": "Use techniques like yoga or tai chi."},
        {"day": 23, "title": "Stay connected socially", "description": "Maintain relationships and social activities."},
        {"day": 24, "title": "Practice time management", "description": "Organize your day to reduce overwhelm."},
        {"day": 25, "title": "Use distraction techniques", "description": "Engage in activities to divert anxious thoughts."},
        {"day": 26, "title": "Create a calm environment", "description": "Use calming colors, scents, or sounds."},
        {"day": 27, "title": "Practice journaling", "description": "Write about feelings and progress regularly."},
        {"day": 28, "title": "Set boundaries", "description": "Learn to say no and protect your energy."},
        {"day": 29, "title": "Use humor", "description": "Find laughter and joy in daily life."},
        {"day": 30, "title": "Review progress and adjust", "description": "Reflect on what worked and plan next steps."},
    ],

    "moderate_anxiety": [
        {"day": 1, "title": "Progressive muscle relaxation", "description": "Systematically tense and relax muscles to reduce anxiety."},
        {"day": 2, "title": "Practice controlled breathing", "description": "Use slow, deep breaths to calm your nervous system."},
        {"day": 3, "title": "Schedule pleasant activities", "description": "Plan and engage in enjoyable, relaxing activities."},
        {"day": 4, "title": "Identify triggers", "description": "Track situations that increase your anxiety."},
        {"day": 5, "title": "Cognitive restructuring", "description": "Challenge and change negative thought patterns."},
        {"day": 6, "title": "Exposure to feared situations", "description": "Gradually face anxiety-provoking situations with support."},
        {"day": 7, "title": "Practice mindfulness meditation", "description": "Spend 15 minutes on focused meditation."},
        {"day": 8, "title": "Limit stimulants", "description": "Avoid caffeine, nicotine, and other stimulants."},
        {"day": 9, "title": "Engage in moderate exercise", "description": "Aim for 30 minutes most days of the week."},
        {"day": 10, "title": "Improve sleep hygiene", "description": "Maintain consistent bedtimes and calming pre-sleep routines."},
        {"day": 11, "title": "Use grounding techniques", "description": "Focus on sensory awareness to stay present."},
        {"day": 12, "title": "Journaling", "description": "Record thoughts and feelings to increase awareness."},
        {"day": 13, "title": "Practice self-compassion", "description": "Be kind to yourself during difficult times."},
        {"day": 14, "title": "Seek social support", "description": "Talk to friends, family, or support groups."},
        {"day": 15, "title": "Limit avoidance", "description": "Gradually confront anxiety-provoking situations."},
        {"day": 16, "title": "Plan balanced meals", "description": "Eat nutritious food to support brain health."},
        {"day": 17, "title": "Use relaxation imagery", "description": "Visualize calming scenes regularly."},
        {"day": 18, "title": "Set achievable goals", "description": "Break tasks into manageable steps."},
        {"day": 19, "title": "Practice assertiveness", "description": "Communicate needs clearly and respectfully."},
        {"day": 20, "title": "Monitor anxiety levels", "description": "Track your anxiety and note improvements."},
        {"day": 21, "title": "Practice diaphragmatic breathing", "description": "Use deep belly breaths to reduce tension."},
        {"day": 22, "title": "Engage in hobbies", "description": "Spend time doing activities you enjoy."},
        {"day": 23, "title": "Avoid procrastination", "description": "Tackle tasks early to reduce stress."},
        {"day": 24, "title": "Practice gratitude", "description": "Write down things you appreciate daily."},
        {"day": 25, "title": "Use positive self-talk", "description": "Replace negative thoughts with positive affirmations."},
        {"day": 26, "title": "Stay hydrated", "description": "Drink enough water throughout the day."},
        {"day": 27, "title": "Limit screen time", "description": "Reduce exposure to news and social media."},
        {"day": 28, "title": "Practice relaxation exercises", "description": "Use yoga or tai chi to relax."},
        {"day": 29, "title": "Prepare for setbacks", "description": "Develop a plan for managing anxiety flare-ups."},
        {"day": 30, "title": "Reflect and plan next steps", "description": "Review progress and adjust goals."},
    ],

    "severe_anxiety": [
        {"day": 1, "title": "Grounding technique: 5-4-3-2-1", "description": "Use your five senses to ground yourself in the present moment."},
        {"day": 2, "title": "Seek immediate support", "description": "Contact a trusted friend, family member, or professional."},
        {"day": 3, "title": "Practice paced breathing", "description": "Slow, rhythmic breathing to reduce panic symptoms."},
        {"day": 4, "title": "Use a safety plan", "description": "Develop a list of coping strategies and emergency contacts."},
        {"day": 5, "title": "Practice progressive muscle relaxation", "description": "Tense and relax muscles to reduce physical tension."},
        {"day": 6, "title": "Limit caffeine and stimulants", "description": "Avoid substances that may worsen anxiety."},
        {"day": 7, "title": "Engage in grounding exercises", "description": "Focus on sensory experiences to stay present."},
        {"day": 8, "title": "Use positive coping statements", "description": "Repeat affirmations that reduce anxiety."},
        {"day": 9, "title": "Attend professional therapy", "description": "Seek help from a mental health professional."},
        {"day": 10, "title": "Develop relaxation routine", "description": "Incorporate relaxation techniques daily."},
        {"day": 11, "title": "Limit avoidance behaviors", "description": "Face feared situations gradually with support."},
        {"day": 12, "title": "Practice mindfulness meditation", "description": "Spend 20 minutes focusing on breathing and awareness."},
        {"day": 13, "title": "Establish healthy sleep habits", "description": "Create a consistent and relaxing bedtime routine."},
        {"day": 14, "title": "Practice cognitive restructuring", "description": "Challenge and reframe unhelpful thoughts."},
        {"day": 15, "title": "Use distraction techniques", "description": "Engage in activities to divert anxious thoughts."},
        {"day": 16, "title": "Maintain social connections", "description": "Stay connected with supportive people."},
        {"day": 17, "title": "Monitor symptoms", "description": "Track anxiety levels and triggers daily."},
        {"day": 18, "title": "Practice self-compassion", "description": "Treat yourself with kindness and patience."},
        {"day": 19, "title": "Avoid substance misuse", "description": "Steer clear of alcohol and drugs as coping mechanisms."},
        {"day": 20, "title": "Stay physically active", "description": "Engage in light to moderate exercise regularly."},
        {"day": 21, "title": "Create a calming environment", "description": "Use soothing colors, lighting, and sounds."},
        {"day": 22, "title": "Plan enjoyable activities", "description": "Schedule pleasurable events to boost mood."},
        {"day": 23, "title": "Practice relaxation imagery", "description": "Visualize peaceful places and scenarios."},
        {"day": 24, "title": "Establish a daily routine", "description": "Structure your day with predictable activities."},
        {"day": 25, "title": "Use assertiveness training", "description": "Learn to express needs respectfully."},
        {"day": 26, "title": "Engage in creative outlets", "description": "Try art, music, or writing to express yourself."},
        {"day": 27, "title": "Prepare for setbacks", "description": "Develop strategies to manage difficult moments."},
        {"day": 28, "title": "Practice deep relaxation", "description": "Use techniques such as yoga nidra or autogenic training."},
        {"day": 29, "title": "Focus on nutrition", "description": "Eat balanced meals to support mental health."},
        {"day": 30, "title": "Celebrate progress", "description": "Acknowledge your efforts and successes."},
    ]
}

def seed_anxiety_challenges():
    db = SessionLocal()
    try:
        for level, challenges in anxiety_challenges.items():
            for challenge in challenges:
                db_challenge = AnxietyChallenge(
                    level=level,
                    title=challenge["title"],
                    description=challenge["description"]
                )
                db.add(db_challenge)
        db.commit()
        print("✅ Anxiety challenges seeded successfully.")
    except Exception as e:
        db.rollback()
        print(f"❌ Failed to seed anxiety challenges: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_anxiety_challenges()



