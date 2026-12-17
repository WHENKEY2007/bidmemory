"""Step 1 spike: prove the Groq API key and model work.

Run: python spike_groq.py
Success: prints OK
Note: qwen/qwen3-32b is retired on Groq; openai/gpt-oss-120b replaces it.
"""

import os
import sys

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.environ.get("GROQ_API_KEY", "").strip()
if not api_key:
    sys.exit("GROQ_API_KEY is empty. Fill it in .env first (never commit .env).")

client = Groq(api_key=api_key)
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": "Reply with only: OK"}],
)
print(response.choices[0].message.content)
