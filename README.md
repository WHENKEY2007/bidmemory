# BidMemory

**The AI bid team that learns why you lost.**

[![Demo video](https://img.shields.io/badge/Demo-YouTube-red)](https://youtu.be/WbIuCn83Ksk)
[![Memory](https://img.shields.io/badge/Memory-Hindsight-blue)](https://hindsight.vectorize.io/)
[![Agents](https://img.shields.io/badge/Agents-Band-purple)](https://www.band.ai)

> Same tender. Same agents. One switch. Memory OFF repeats three past
> mistakes; memory ON flags every one of them, citing the bid that taught it.

| Memory OFF | Memory ON |
|---|---|
| Generic checklist, 3 documents quietly missing | ISO copy + turnover proof flagged — past bids lost for exactly those gaps |
| Draft price +11%, no warning | Warns +11% repeats a losing pattern; recommends the +1% to +3% winning band |
| EMD on the official deadline day | Internal EMD deadline moved 3 days early — late EMD rejected a bid before |

```mermaid
flowchart LR
    H[Human bid manager] -->|mentions| E[Eligibility Agent]
    E -->|recall: document rejections| M[(Hindsight memory bank)]
    E -->|handoff| P[Pricing Agent]
    P -->|recall: win/loss price bands| M
    P -->|handoff| R[Proposal Agent]
    R -->|recall: late-EMD failures| M
    R -->|approval mention| H
    M -->|reflect: lessons view| D[Dashboard OFF/ON]
```

**The AI bid team that learns why you lost.**

Small companies bid for government and corporate tenders and keep losing
for repeat reasons: a missing document, EMD paid late, price too high.
BidMemory remembers every bid outcome with
[Hindsight](https://hindsight.vectorize.io/) memory and makes the next
bid smarter. Three specialist agents collaborate in a
[Band](https://www.band.ai) room with the human bid manager:

- **Eligibility Agent** — checks documents against remembered rejection
  reasons, then mentions the Pricing Agent.
- **Pricing Agent** — recommends a price band from past wins/losses, then
  mentions the Proposal Agent.
- **Proposal Agent** — sets early deadlines (EMD first), then mentions the
  human bid manager for approval. Nothing is submitted automatically.

## How Hindsight memory is used

- **Retain:** every bid outcome (win/loss, reason, price gap, documents
  missed) is stored in the `bidmemory` memory bank (`seed_memory.py`).
- **Recall:** before planning a new bid, agents recall similar past bids
  and surface the exact mistakes to avoid, with the past bid cited.
- **Reflect:** a lessons view summarises patterns across past bids —
  most-missed documents, winning price band (+1% to +3% over base in the
  demo data), and the late-EMD pattern.

The dashboard has a memory OFF/ON toggle: OFF gives a generic checklist
with no warnings; ON flags the missing ISO copy and turnover proof,
warns the draft price repeats a losing pattern, and moves EMD early.
That visible before/after is the point of the project.

Seeded bids are demo data, labelled as such. No real win-rate claims.

## Run it

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
# create .env with HINDSIGHT_API_KEY and GROQ_API_KEY (see .env.example)
# create agent_config.yaml with Band agent IDs/keys (see agent_config.example.yaml)
.\.venv\Scripts\python.exe seed_memory.py        # retain + recall + reflect
.\.venv\Scripts\python.exe test_bid_agents.py    # offline agent checks
.\.venv\Scripts\python.exe test_band_team.py     # offline handoff checks
.\.venv\Scripts\python.exe eligibility_agent.py  # Band agents, one terminal each
.\.venv\Scripts\python.exe pricing_agent.py
.\.venv\Scripts\python.exe proposal_agent.py
.\.venv\Scripts\python.exe -m streamlit run dashboard.py
```

In Band, create a room with all three agents and mention
`@Eligibility Agent` once — the handoff chain runs to the human approval
mention.

## Layout

- `bid_data.py` — seeded past bids (demo data) + the new live tender
- `memory.py` — Hindsight retain/recall/reflect wrapper
- `bid_agents.py` — deterministic agent logic over recalled facts
- `band_team.py`, `*_agent.py` — Band room agents and handoffs
- `dashboard.py` — Streamlit memory OFF/ON demo
- `spike_*.py`, `check_env.py` — setup verification

## Demo

- Video: https://youtu.be/WbIuCn83Ksk
