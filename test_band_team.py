"""Offline check of the Band handoff chain (no Band/Hindsight needed).
Run: python test_band_team.py"""
import sys
sys.path.insert(0, ".")
from bid_agents import NEW_TENDER, eligibility_agent, pricing_agent, proposal_agent
from bid_band_messages import format_agent_message, next_mention

RECALLED = [
    "Municipal IT tender LOST: ISO certificate copy missing, priced 12% "
    "above winner, EMD paid on last day.",
    "School tender LOST: turnover proof outdated, priced 9% above winner.",
    "Hospital tender WON: documents complete, +2% over base, EMD 4 days early.",
]

msgs = {
    "eligibility": format_agent_message(
        "eligibility", eligibility_agent(NEW_TENDER, RECALLED)),
    "pricing": format_agent_message(
        "pricing", pricing_agent(NEW_TENDER, RECALLED)),
    "proposal": format_agent_message(
        "proposal", proposal_agent(NEW_TENDER, RECALLED)),
}
for role, msg in msgs.items():
    print(msg, "\n---")
assert "ISO certificate copy is missing" in msgs["eligibility"]
assert "@srivenkateshnurukurthi/pricing-agent" in msgs["eligibility"]
assert "+1% and +3%" in msgs["pricing"]
assert "@srivenkateshnurukurthi/proposal-agent" in msgs["pricing"]
assert "day 3" in msgs["proposal"]
# Chain terminates at the human - no agent loop.
assert next_mention("proposal")[0] == "@srivenkateshnurukurthi"
print("All Band team checks passed.")
