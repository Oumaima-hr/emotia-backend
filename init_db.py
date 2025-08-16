from models.database import Base, engine
from models.schemas import Interaction
from routers.group import GroupPost
from routers.gamification import Gamification
from models.schemas import Challenge, UserChallenge
from models.schemas import *


Base.metadata.create_all(bind=engine)
print("✅ Database and tables created.")
