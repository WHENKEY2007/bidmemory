"""Step 1 spike: prove Hindsight retain -> recall works.

Run: python spike_hindsight.py
Success: the municipal tender loss reason prints back.
"""

import os
import sys

from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

api_key = os.environ.get("HINDSIGHT_API_KEY", "").strip()
if not api_key:
    sys.exit("HINDSIGHT_API_KEY is empty. Fill it in .env first (never commit .env).")

client = Hindsight(base_url="https://api.hindsight.ai", api_key=api_key)

client.retain(
    bank_id="bidmemory",
    content=(
        "Municipal IT tender lost: ISO certificate copy missing, "
        "priced 12% above winner, EMD paid on last day."
    ),
)

result = client.recall(
    bank_id="bidmemory",
    query="Why did we lose the municipal IT tender?",
)

print("Recalled memories:")
for memory in result.results:
    print("-", memory.text)

if not result.results:
    print("No memories recalled yet. Wait a few seconds and run recall again.")
