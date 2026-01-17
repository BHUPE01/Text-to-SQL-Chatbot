import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE_PATH = os.path.join(BASE_DIR, "app", "db", "sample.db")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
