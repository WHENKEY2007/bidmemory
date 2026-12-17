"""Hindsight memory wrapper for BidMemory.

One place for retain / recall / reflect so agents and the dashboard all
talk to the same memory bank: "bidmemory".
"""

import os

from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

BANK_ID = "bidmemory"


def get_client() -> Hindsight:
    api_key = os.environ.get("HINDSIGHT_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError(
            "HINDSIGHT_API_KEY is empty. Fill it in .env (never commit .env)."
        )
    return Hindsight(base_url="https://api.hindsight.ai", api_key=api_key)


def retain_outcome(client: Hindsight, content: str) -> None:
    """Store one bid outcome or lesson in long-term memory."""
    client.retain(bank_id=BANK_ID, content=content)


def recall_lessons(client: Hindsight, query: str) -> list[str]:
    """Recall past bid memories relevant to a query, as plain text."""
    result = client.recall(bank_id=BANK_ID, query=query)
    return [memory.text for memory in result.results]


def reflect_lessons(client: Hindsight, query: str) -> str:
    """Ask Hindsight to reason over stored memories and summarise lessons."""
    response = client.reflect(bank_id=BANK_ID, query=query)
    return response.text
