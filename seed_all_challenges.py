from models.database import SessionLocal
from models.schemas import Challenge

db = SessionLocal()

def add_challenge(level, title, description):
    c = Challenge(level=level, title=title, description=description)
    db.add(c)



severe = [
("Gratitude Control", "Write 3 things you can control right now."),
("Outdoor Grounding", "Sit outside and name 5 things you see/hear."),
("Safe Place Visualization", "Describe a real or imagined place that feels safe."),
("Object Focus", "Focus on a physical object (color, texture, weight)."),
("Self-Kindness Line", "Write one line of kindness to yourself."),
("Soothing Memory", "Describe a song or memory that soothes you."),
("Mood Tracker Intro", "Track your mood and reflect on one small shift you'd like."),
("Gentle Stretch Reflection", "Gently stretch for 3 minutes and write what changed."),
("Values List", "List 2 values that matter to you."),
("Emotional State Visualization", "Draw or visualize your current emotional state."),
("Missed Habit Reflection", "Recall a small habit you miss and why it mattered."),
("Breath Practice", "Do 4-7-8 breathing for 3 rounds."),
("Mindful Meal", "Eat one meal without phone/screens and observe mindfully."),
("Energy Mood Check", "Track mood and note any shift in energy."),
("Recurring Thought Journal", "Write down a recurring negative thought."),
("Thought vs. Fact", "Separate thought vs. fact in a short journal entry."),
("Compassionate Friend Talk", "Write what you'd say to a friend in your place."),
("1% Better Day", "Journal: what would a 1% better day look like?"),
("Hands-On Task Reflection", "Do a small task with your hands and reflect (cook, fold laundry)."),
("Emotional Trigger ID", "Identify top 3 emotional triggers this week."),
("Mood Log + Influence", "Track your mood and note what helped or hurt."),
("Thank You Note", "Write a thank you note (to yourself or someone else)."),
("Past Obstacle Story", "Write about a past obstacle you overcame."),
("Hopeful Goal", "Describe a dream/goal you'd pursue in a better season."),
("Try Something New", "Try something new, however small."),
("Monthly Completion List", "List 3 completions this month (including this)."),
("Week 1 Review", "Review week 1 notes: what changed?"),
("Prepare PHQ-9", "Prepare for retaking PHQ-9."),
("Retake PHQ-9", "Retake PHQ-9 assessment."),
("Letter from Future Self", "Write a note from your future self who feels stronger."),
]
for title, desc in severe:
    add_challenge("severe_depression", title, desc)



moderately_severe = [
("Feelings List", "Write 3 feelings you've had today."),
("Body Emotion Awareness", "Describe how your body feels when you're anxious or sad."),
("2-Minute Breath Observation", "Observe your breath for 2 minutes and write what changed."),
("Feeling Seen", "Write about a moment that made you feel seen."),
("Safe Person Description", "Describe a safe person or what that would feel like."),
("Grounding Ice Practice", "Hold an ice cube or grounding object for 2 minutes."),
("Unmet Need Journal", "Track mood and write one unmet need."),
("Thinking Trap ID", "Identify a thinking trap (e.g., all-or-nothing, catastrophizing)."),
("Compassionate Friend Advice", "Journal: what would I tell a friend who felt like this?"),
("Neutral Self-Rewrite", "Rewrite a harsh self-statement into a neutral one."),
("CBT Triangle", "Practice a CBT triangle: situation, thought, feeling, behavior."),
("5-Min Meditation Log", "Try a 5-minute guided meditation and log how it felt."),
("Small Win Reflection", "Reflect on one small win from the last 48 hours."),
("Helpful Belief Entry", "Track mood and write one helpful belief."),
("3 Ways You're Strong for Others", "List 3 ways you try to be strong for others."),
("Kindness to Self", "Name a way you can extend that kindness to yourself."),
("Younger Self Letter", "Write what younger you needed to hear."),
("Reflective Walk", "Take a walk with music or silence and reflect on your senses."),
("Video Journal", "Watch a calming video and journal afterward."),
("Hard but Temporary", "Practice saying 'this moment is hard, but it's temporary'."),
("Boundary List", "Track mood and list one boundary you need more of."),
("Fear Reduction", "List a fear that’s no longer as strong."),
("Ideal Routine Visualization", "Visualize your ideal routine."),
("Resilience Imagery", "Imagine what resilience would look like for you."),
("Nature Connection", "Connect to a nature element: light, water, plant, etc."),
("Affirmation Visibility", "Write 5 encouraging words and put them somewhere visible."),
("Beyond Depression Identity", "Reflect on your identity beyond depression."),
("Prepare PHQ-9", "Prepare for PHQ-9 retake and write your expectation."),
("Retake PHQ-9", "Retake PHQ-9."),
("Letter to Future Me", "Write a letter to a future version of you."),
]
for title, desc in moderately_severe:
    add_challenge("moderately_severe_depression", title, desc)



moderate = [
("Morning Routine Plan", "Write out a simple morning routine you'd like to try."),
("Sleep and Energy Log", "Track your sleep and energy."),
("Small Space Cleanup", "Clean or organize one small space."),
("In-Control Reflection", "Reflect on when you felt most in control this year."),
("Mini To-Do List", "Make a 3-task to-do list and complete one."),
("Personal Strength ID", "Identify a personal strength."),
("Mood/Task Log", "Log mood and track how tasks affect it."),
("Goal Breakdown", "Choose one goal — break it into 3 micro-steps."),
("Starting Barrier ID", "Identify what makes starting hard."),
("Reward Yourself", "Reward yourself after completing a small task."),
("Just Start Statement", "Try saying 'I don't have to feel ready — I just start'."),
("15-Min Enjoyment", "Spend 15 minutes on something mildly enjoyable."),
("Bedtime Journal", "Journal 3 lines before bed."),
("Track Mood & Task Link", "Track mood + task connection."),
("Confidence Memory", "Recall a time you felt confident — describe why."),
("Positive Word Feedback", "Ask a friend for a positive word and reflect on it."),
("Compliment Someone", "Make a compliment and write how it felt."),
("Past Self Activity", "Do something a past version of you would enjoy."),
("Self-Care Commitments", "Recommit to 3 self-care basics."),
("Proud List", "Reflect on what you're proud of this week."),
("Motivation Rating", "Track mood and rate motivation 1–10."),
("20% Better Visualization", "Imagine life at 20% better."),
("5-Min Hobby Try", "Try an old hobby, even for 5 minutes."),
("Support List", "List people who support you."),
("Mini Mission Statement", "Write a short mission for next month."),
("Program Review", "Reflect on what worked this month."),
("Pattern ID", "Identify 1 pattern you want to change."),
("Prepare PHQ-9", "Prepare to retake PHQ-9."),
("Retake PHQ-9", "Retake PHQ-9."),
("Beyond Depression Statement", "Write 'This is who I am beyond depression...'."),
]
for title, desc in moderate:
    add_challenge("moderate_depression", title, desc)



minimal = [
("Current Strengths List", "List 5 things you're managing well right now."),
("Best Self-Care Habit", "Describe your best self-care habit."),
("Balance Identifier", "Identify one thing that keeps you balanced."),
("Support Message", "Send a message of support to a friend."),
("Weekly Intention", "Set a small weekly intention."),
("Mindful Action Practice", "Be fully present during a daily task."),
("Mood & Gratitude Log", "Mood log + gratitude entry."),
("Resilience Habits ID", "Name 2 things that help your resilience."),
("Setback Plan", "Reflect on what you do when a setback happens."),
("2-Min Calm Visualization", "Visualize a calm place for 2 minutes."),
("New Challenge Try", "Identify one new challenge to try."),
("Tech Boundary", "Set boundaries around tech or stress."),
("3 Positives Log", "Log 3 positive moments from the week."),
("Mood & Stress Check", "Mood + stress score tracking."),
("Identity Beyond Productivity", "Write about your identity outside of productivity."),
("Values Reflection", "Reflect on the values that guide you."),
("Emotional Health Meaning", "Describe what emotional health means to you."),
("Social Self Journal", "How do I want to show up for others?"),
("Small Meaningful Act", "Do one small act of meaning."),
("Laughter Memory", "Write about something that made you laugh."),
("Mood + Meaning Log", "Mood + meaning reflection."),
("Wins Review", "List your wins from this month."),
("Habits to Keep", "Reflect on what habits you want to keep."),
("Others' Strength View", "Celebrate a strength someone sees in you."),
("Future Ritual Plan", "Plan a future self-care ritual."),
("Empowering Affirmation", "Create a short empowering affirmation."),
("Progress Review", "Review your logs + notice growth."),
("Prepare PHQ-9", "Prepare for PHQ-9 retake."),
("Retake PHQ-9", "Retake PHQ-9."),
("1-Year Future Letter", "Write a letter from yourself 1 year from now."),
]
for title, desc in minimal:
    add_challenge("minimal_depression", title, desc)

db.commit()
db.close()
print("✅ All challenges seeded successfully.")