"""Offline checks for bid_agents.py - no keys, no network.
Run: python test_bid_agents.py
"""
from bid_agents import NEW_TENDER, reflect_lessons, run_bid_team

# Texts shaped like the seeded memories from Step 2 (demo data).
RECALLED = [
    "Bid outcome (demo data): Municipal IT services tender was LOST. "
    "ISO certificate copy missing, priced 12% above winner, EMD paid on last day.",
    "Bid outcome (demo data): School computer supply was LOST. "
    "Turnover proof outdated, priced +9%.",
    "Bid outcome (demo data): Railway catering contract was LOST. "
    "EMD paid late, bid rejected outright.",
    "Bid outcome (demo data): Hospital AMC services was WON. "
    "Complete docs, priced +2%, EMD 4 days early.",
]

off = run_bid_team(NEW_TENDER, [])
assert off[0]["warnings"] == [] and "Generic" in off[0]["verdict"]
assert off[1]["band_pct"] is None
assert off[2]["emd_internal_day"] == NEW_TENDER["emd_deadline_days"]

on = run_bid_team(NEW_TENDER, RECALLED)
assert any("ISO" in w for w in on[0]["warnings"]), on[0]
assert any("Turnover" in w for w in on[0]["warnings"]), on[0]
assert on[1]["band_pct"] == (1, 3) and on[1]["warnings"], on[1]
assert on[2]["emd_internal_day"] == NEW_TENDER["emd_deadline_days"] - 3
assert len(reflect_lessons(RECALLED)) == 4

print("OFF:", [r["verdict"] for r in off])
print("ON: ", [r["verdict"] for r in on])
print("All Step 3-4 checks passed.")
