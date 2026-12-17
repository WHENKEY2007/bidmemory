"""Proposal Agent on Band: recalls EMD failures, sets an early internal
EMD date, then mentions the human bid manager for approval. Register
"Proposal Agent" in Band and put its ID/key under `proposal:` in
agent_config.yaml."""
from band_team import run_agent

if __name__ == "__main__":
    run_agent("proposal")
