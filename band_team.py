"""BidMemory's three Band agents, sharing one code pattern.

Each agent, when mentioned in a Band room:
1. recalls real past-bid memories from Hindsight (memory.py),
2. runs its rule in bid_agents.py on those memories,
3. posts its verdict and mentions the next agent
   (Eligibility -> Pricing -> Proposal -> human bid manager).

"ping" still replies "pong" so the Step 1 connection test keeps working.
Run one process per agent, in three terminals:
    python eligibility_agent.py
    python pricing_agent.py
    python proposal_agent.py
Credentials come from agent_config.yaml (gitignored), one top-level key
per agent: eligibility / pricing / proposal.
"""

import asyncio
import logging
import re
from typing import Any

from band import Agent, configure_logging
from band.adapters import LangGraphAdapter
from band.runtime.formatters import strip_leading_mentions
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, MessagesState, StateGraph

from bid_agents import NEW_TENDER, eligibility_agent, pricing_agent, proposal_agent
from bid_band_messages import RECALL_QUERIES, USER_HANDLE, format_agent_message, next_mention
from memory import get_client, recall_lessons

configure_logging(logging.INFO)

SENDER = re.compile(r"^\[(?P<sender>[^\]]+)\]:\s*(?P<text>.*)$", re.DOTALL)
AGENT_FN = {
    "eligibility": eligibility_agent,
    "pricing": pricing_agent,
    "proposal": proposal_agent,
}
checkpointer = InMemorySaver()


def build_reply(role, text):
    """(content, mentions) for one incoming mention. Real Hindsight recall."""
    if "ping" in text.lower():
        return f"{USER_HANDLE} pong", [USER_HANDLE]
    recalled = recall_lessons(get_client(), RECALL_QUERIES[role])
    result = AGENT_FN[role](NEW_TENDER, recalled)
    handle, _ = next_mention(role)
    return format_agent_message(role, result), [handle]


def make_graph_factory(role):
    def graph_factory(band_tools: list[Any]):
        send_message = next(t for t in band_tools if t.name == "band_send_message")

        async def reply(state: MessagesState) -> dict[str, list[Any]]:
            if not state["messages"]:
                return {"messages": []}
            content = str(state["messages"][-1].content)
            match = SENDER.match(content)
            text = strip_leading_mentions(
                match.group("text") if match else content).strip()
            try:
                answer, mentions = await asyncio.to_thread(build_reply, role, text)
            except Exception as exc:  # tell the room, don't die silently
                answer = f"{USER_HANDLE} {role} agent error: {exc}"
                mentions = [USER_HANDLE]
            result = await send_message.ainvoke(
                {"content": answer, "mentions": mentions})
            print("band_send_message result:", result)
            return {"messages": []}

        builder = StateGraph(MessagesState)
        builder.add_node("reply", reply)
        builder.add_edge(START, "reply")
        builder.add_edge("reply", END)
        return builder.compile(checkpointer=checkpointer)

    return graph_factory


def run_agent(role):
    adapter = LangGraphAdapter(graph_factory=make_graph_factory(role))
    agent = Agent.from_config(role, adapter=adapter)
    asyncio.run(agent.run())
