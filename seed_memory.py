"""Step 2: seed Hindsight with past bid outcomes, then prove recall/reflect.

Run once: python seed_memory.py
Running it again adds duplicate memories, so do not re-run casually.
Success: recalled lessons mention the ISO copy, turnover proof and late
EMD, and the reflect summary names the winning price pattern.
"""

from bid_data import NEW_TENDER, PAST_BIDS
from memory import BANK_ID, get_client, recall_lessons, reflect_lessons


def main() -> None:
    client = get_client()

    items = [{"content": bid["memory"]} for bid in PAST_BIDS]
    client.retain_batch(bank_id=BANK_ID, items=items)
    print(f"Retained {len(items)} past bid outcomes (demo data).")

    query = (
        f"We are preparing a bid for {NEW_TENDER['tender']}. "
        "Which documents caused past rejections, what price pattern won "
        "or lost, and what deadline mistakes must we avoid?"
    )

    print("\nRecalled lessons:")
    for text in recall_lessons(client, query):
        print("-", text)

    print("\nReflect summary:")
    print(
        reflect_lessons(
            client,
            "Summarise the lessons from our past bids: most-missed "
            "documents, winning price band, and deadline/EMD pattern.",
        )
    )


if __name__ == "__main__":
    main()
