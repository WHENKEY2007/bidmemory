"""Pure message formatting for the BidMemory Band team.

Kept separate from the Band SDK code so the handoff chain can be tested
offline. Handles: Band fills an agent's handle in from its name, and an
agent is addressed as @<username>/<agent-handle>. If Band shows a
different handle when you register Pricing/Proposal, fix it here only.
"""

USER_HANDLE = "@srivenkateshnurukurthi"

HANDLES = {
    "eligibility": "@srivenkateshnurukurthi/eligibility-agent",
    "pricing": "@srivenkateshnurukurthi/pricing-agent",
    "proposal": "@srivenkateshnurukurthi/proposal-agent",
}

# Who each agent hands off to. Proposal hands back to the human, so the
# chain always terminates - no agent-to-agent loop.
NEXT_ROLE = {
    "eligibility": "pricing",
    "pricing": "proposal",
    "proposal": None,
}

RECALL_QUERIES = {
    "eligibility": (
        "Why did we lose past tenders? Missing ISO certificate, outdated "
        "turnover proof, missing documents and late EMD?"
    ),
    "pricing": (
        "At what price above base estimate did we win and lose past "
        "tenders? Winning price band and losing price gaps?"
    ),
    "proposal": (
        "When was EMD paid in past tenders, and did late EMD lose or "
        "reject a bid?"
    ),
}

HANDOFF_TEXT = {
    "pricing": "please check the price band for this tender.",
    "proposal": "please plan the deadlines and EMD date for this tender.",
}


def next_mention(role):
    """Handle to mention after this role speaks, and why."""
    nxt = NEXT_ROLE[role]
    if nxt is None:
        return USER_HANDLE, "please approve - nothing is submitted automatically."
    return HANDLES[nxt], HANDOFF_TEXT[nxt]


def format_agent_message(role, result):
    """Band message body (without the leading mention) for one agent.

    `result` is the dict from bid_agents.eligibility_agent /
    pricing_agent / proposal_agent run on real recalled memories.
    """
    lines = [f"{result['agent']} Agent: {result['verdict']}"]
    for warning in result.get("warnings", []):
        lines.append(f"- {warning}")
    if role == "eligibility":
        missing = [r["document"] for r in result["rows"]
                   if r["status"] == "missing"]
        if missing:
            lines.append("Missing: " + ", ".join(missing) + ".")
    handle, why = next_mention(role)
    lines.append(f"{handle} {why}")
    return "\n".join(lines)
