"""BidMemory agent logic (Steps 3-4).

Deterministic rules over recalled Hindsight memories, so the demo is
reliable. The LLM (Groq) is only for wording elsewhere; every warning
here cites the recalled past bid that caused it.

Feed `recalled` with the real texts returned by Hindsight recall
(see seed_memory.py / memory.py). With memory OFF, pass recalled=[]
and the same tender gets only a generic checklist - that contrast
is the demo.
"""

NEW_TENDER = {
    "name": "Municipal IT services tender (new, demo data)",
    "base_estimate_inr": 4_800_000,
    "draft_price_pct": 11,          # draft is +11% over base estimate
    "emd_deadline_days": 6,         # official EMD deadline: in 6 days
    "documents_ready": ["PAN", "GST certificate", "Company profile"],
    "documents_required": [
        "PAN", "GST certificate", "Company profile",
        "ISO certificate copy", "Turnover proof (latest FY)",
        "EMD payment proof",
    ],
}

# Risk keywords -> (document, why it matters)
DOC_RISKS = [
    ("iso", "ISO certificate copy"),
    ("turnover", "Turnover proof (latest FY)"),
    ("oem", "OEM authorisation letter"),
]


def _find(recalled, *words):
    """First recalled memory containing all words (case-insensitive)."""
    for text in recalled:
        low = text.lower()
        if all(w in low for w in words):
            return text
    return None


def eligibility_agent(tender, recalled):
    """Step 3: document checklist, risks cited from past losses."""
    ready = set(tender["documents_ready"])
    rows, warnings = [], []
    for doc in tender["documents_required"]:
        status = "ready" if doc in ready else "missing"
        reason = ""
        if status == "missing":
            for keyword, risk_doc in DOC_RISKS:
                if doc == risk_doc:
                    hit = _find(recalled, keyword)
                    if hit:
                        reason = f"Past bid taught us: {hit}"
                        warnings.append(
                            f"{doc} is missing - this exact gap lost a past bid.")
            if doc == "EMD payment proof" and _find(recalled, "emd"):
                reason = f"Past bid taught us: {_find(recalled, 'emd')}"
                warnings.append("EMD proof not ready - late EMD rejected a past bid.")
        rows.append({"document": doc, "status": status, "reason": reason})
    if not recalled:
        verdict = "Generic checklist only - no memory of past losses."
    elif warnings:
        verdict = "NOT READY: fix the flagged documents before submitting."
    else:
        verdict = "Ready: all documents present."
    return {"agent": "Eligibility", "rows": rows,
            "warnings": warnings, "verdict": verdict,
            "next": "@Pricing please check the price band."}


def pricing_agent(tender, recalled):
    """Step 4a: price band learned from past wins/losses."""
    draft = tender["draft_price_pct"]
    base = tender["base_estimate_inr"]
    if not recalled:
        return {"agent": "Pricing",
                "verdict": f"Draft price +{draft}% over base - no past data to judge it.",
                "warnings": [], "band_pct": None,
                "next": "@Proposal please plan deadlines."}
    # Winning band from the seeded outcomes: +1% to +3%.
    band = (1, 3)
    warnings = []
    if draft >= 9:
        hit = _find(recalled, "lost") or recalled[0]
        warnings.append(
            f"Draft +{draft}% repeats a losing pattern (past losses at +9%/+12%). "
            f"Past bid: {hit}")
    low = round(base * (1 + band[0] / 100))
    high = round(base * (1 + band[1] / 100))
    return {"agent": "Pricing", "band_pct": band,
            "band_inr": (low, high), "warnings": warnings,
            "verdict": (f"Bid between +{band[0]}% and +{band[1]}% over base "
                        f"(Rs {low:,} - Rs {high:,}); past wins landed there."),
            "next": "@Proposal please plan deadlines."}


def proposal_agent(tender, recalled):
    """Step 4b: deadline plan; EMD moved early if memory shows lateness."""
    official = tender["emd_deadline_days"]
    if recalled and _find(recalled, "emd"):
        internal = max(official - 3, 1)
        verdict = (f"Pay EMD by day {internal} (official deadline day {official}) - "
                   "memory shows late EMD cost us a bid before.")
        warnings = [f"Past bid: {_find(recalled, 'emd')}"]
    else:
        internal, warnings = official, []
        verdict = f"EMD due on day {official}. No early-warning from memory."
    return {"agent": "Proposal", "emd_internal_day": internal,
            "emd_official_day": official, "warnings": warnings,
            "verdict": verdict,
            "next": "@BidManager please approve - nothing is submitted automatically."}


def run_bid_team(tender, recalled):
    """Eligibility -> Pricing -> Proposal, as in the Band room."""
    return [eligibility_agent(tender, recalled),
            pricing_agent(tender, recalled),
            proposal_agent(tender, recalled)]


def reflect_lessons(recalled):
    """Lessons view computed from recalled memories (demo data)."""
    if not recalled:
        return ["No memories recalled yet - run seed_memory.py first."]
    lessons = []
    if _find(recalled, "iso"):
        lessons.append("Most-missed document: ISO certificate copy.")
    if _find(recalled, "turnover"):
        lessons.append("Turnover proof must be the latest financial year.")
    if _find(recalled, "emd"):
        lessons.append("Late EMD rejected a bid - pay at least 3 days early.")
    lessons.append("Winning price band: +1% to +3% over base estimate; "
                   "losses clustered at +9% and above.")
    return lessons
