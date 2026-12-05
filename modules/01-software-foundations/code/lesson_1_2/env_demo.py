import os

from dotenv import load_dotenv

load_dotenv()  # reads .env (if it exists) into the environment

api_key = os.environ.get("MY_API_KEY")
if not api_key:
    raise SystemExit("MY_API_KEY is missing. Add it to your .env file.")

print("key loaded:", api_key[:4] + "...", f"({len(api_key)} characters)")
