from dotenv import load_dotenv
import os

load_dotenv()
print("Your OpenAI API Key is:")
print(os.getenv("OPENAI_API_KEY"))
