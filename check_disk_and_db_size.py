from models.database import SessionLocal
from models.schemas import BurnoutChallenge

def check_burnout_challenges(level="moderate_burnout"):
    """Check and display burnout challenges for a specific level"""
    db = SessionLocal()

    try:
        # Query challenges for the specified level
        challenges = db.query(BurnoutChallenge)\
                      .filter(BurnoutChallenge.level == level)\
                      .order_by(BurnoutChallenge.id)\
                      .all()
        
        if challenges:
            print(f"✅ Found {len(challenges)} {level} challenges:")
            print("-" * 80)
            print(f"| {'ID':<5} | {'Title':<30} | {'Description':<40} |")
            print("-" * 80)
            
            for challenge in challenges:
                # Truncate description if too long for display
                desc = (challenge.description[:37] + '...') if len(challenge.description) > 40 else challenge.description
                print(f"| {challenge.id:<5} | {challenge.title:<30} | {desc:<40} |")
            
            print("-" * 80)
        else:
            print(f"❌ No challenges found for {level}")
            
        # Show available levels if requested level not found
        if not challenges:
            levels = db.query(BurnoutChallenge.level)\
                      .distinct()\
                      .all()
            if levels:
                print("\nAvailable burnout levels in database:")
                for lvl in levels:
                    print(f"- {lvl[0]}")
    
    except Exception as e:
        print(f"⚠️ Error checking burnout challenges: {str(e)}")
    finally:
        db.close()

if __name__ == "__main__":
    # Check moderate_burnout by default, but can specify any level
    check_burnout_challenges("moderate_burnout")