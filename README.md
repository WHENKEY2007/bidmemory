# BidMemory

An AI bid team that remembers why past tenders were won or lost, and uses
that memory to stop the same mistakes on the next bid.

Three agents collaborate in a Band room — Eligibility (documents), Pricing
(price band), Proposal (deadlines) — with a human bid manager approving.
Nothing is submitted automatically.

## How Hindsight memory is used

- **Retain**: each past bid outcome (won/lost + concrete reason) is retained
  in a Hindsight bank named `bidmemory` (`seed_memory.py`, `memory.py`).
  Demo bids are seeded and labelled as demo data.
- **Recall**: before advising on a new tender, agents recall relevant past
  outcomes; every warning cites the recalled bid that caused it
  (`bid_agents.py`). With memory off (empty recall) the same tender gets
  only a generic checklist — that contrast is the demo.
- **Reflect**: the dashboard shows a reflect summary of lessons across all
  retained outcomes.

Hindsight: https://hindsight.vectorize.io/ ·
https://github.com/vectorize-io/hindsight ·
https://vectorize.io/what-is-agent-memory

## Run it

1. Copy `.env.example` to `.env`, add your Hindsight and Groq keys.
2. Register the agents in Band, copy `agent_config.example.yaml` to
   `agent_config.yaml`, add agent IDs/keys. Never commit either file.
3. `pip install -r requirements.txt`
4. `python seed_memory.py`  (once — re-running duplicates memories)
5. `streamlit run dashboard.py`  (toggle memory OFF/ON)

## Layout

- `bid_data.py` — seeded past bids (demo data) + the new tender
- `memory.py` — Hindsight retain/recall/reflect wrapper
- `bid_agents.py` — Eligibility / Pricing / Proposal logic
- `dashboard.py` — Streamlit memory OFF/ON demo
- `eligibility_agent.py` — Band remote agent

Article: [FILL link] · Demo video: [FILL link]
