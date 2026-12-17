"""Seeded demo data for BidMemory.

All bids below are DEMO DATA created for the hackathon demo.
They are not real company records and support no real win-rate claims.
"""

PAST_BIDS = [
    {
        "tender": "Municipal IT services",
        "result": "lost",
        "price_vs_winner_pct": 12,
        "memory": (
            "Bid outcome (demo data): Municipal IT services tender was LOST. "
            "ISO certificate copy was missing, bid was priced 12% above the "
            "winner, and EMD was paid on the last day."
        ),
    },
    {
        "tender": "School computer supply",
        "result": "lost",
        "price_vs_winner_pct": 9,
        "memory": (
            "Bid outcome (demo data): School computer supply tender was LOST. "
            "Turnover proof submitted was outdated and the bid was priced "
            "9% above the winner."
        ),
    },
    {
        "tender": "Hospital AMC services",
        "result": "won",
        "price_vs_winner_pct": 2,
        "memory": (
            "Bid outcome (demo data): Hospital AMC services tender was WON. "
            "All documents were complete, price was 2% above base estimate, "
            "and EMD was paid 4 days before the deadline."
        ),
    },
    {
        "tender": "Smart-city CCTV",
        "result": "lost",
        "price_vs_winner_pct": None,
        "memory": (
            "Bid outcome (demo data): Smart-city CCTV tender was LOST "
            "because the OEM authorisation letter was missing."
        ),
    },
    {
        "tender": "University lab equipment",
        "result": "won",
        "price_vs_winner_pct": 3,
        "memory": (
            "Bid outcome (demo data): University lab equipment tender was "
            "WON. All documents were complete and price was 3% above base "
            "estimate."
        ),
    },
    {
        "tender": "Railway catering contract",
        "result": "lost",
        "price_vs_winner_pct": None,
        "memory": (
            "Bid outcome (demo data): Railway catering contract bid was "
            "REJECTED outright because EMD was paid late."
        ),
    },
    {
        "tender": "State data-entry services",
        "result": "won",
        "price_vs_winner_pct": 1,
        "memory": (
            "Bid outcome (demo data): State data-entry services tender was "
            "WON. ISO certificate and turnover proof were attached and "
            "price was 1% above base estimate."
        ),
    },
]

# The live demo tender: deliberately similar to past bid #1, so agents must
# recall the ISO, turnover and late-EMD lessons before planning.
NEW_TENDER = {
    "tender": "Municipal IT services (new)",
    "buyer": "Municipal corporation",
    "base_estimate_inr": 4_800_000,
    "draft_price_inr": 5_376_000,  # +12% over base: repeats the losing pattern
    "required_documents": [
        "ISO certificate copy",
        "Turnover proof (latest financial year)",
        "OEM authorisation letter",
        "EMD payment proof",
    ],
    "documents_ready": ["OEM authorisation letter"],
    "emd_deadline": "2026-12-24",
    "submission_deadline": "2026-12-26",
}

# Deterministic lessons from the seeded data. Agents use rules over
# recalled facts for decisions and the LLM only for wording, so the demo
# behaves reliably.
WINNING_PRICE_BAND_PCT = (1, 3)
LOSING_PRICE_THRESHOLD_PCT = 9
