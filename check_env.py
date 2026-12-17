"""Check .env keys exist WITHOUT printing them.

Run: python check_env.py
Prints only whether each key is present and its length.
"""

import os

from dotenv import load_dotenv

load_dotenv()

for name in ("HINDSIGHT_API_KEY", "GROQ_API_KEY"):
    value = os.environ.get(name, "").strip()
    if value:
        print(f"{name}: present (length {len(value)})")
    else:
        print(f"{name}: MISSING or empty")
