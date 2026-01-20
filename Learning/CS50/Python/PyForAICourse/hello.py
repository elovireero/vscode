import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("API_KEY")
database = os.environ.get("DATABASE_NAME")

print(f"Using database: {api_key}")

# set API_KEY=sk-1234567890abcdef
