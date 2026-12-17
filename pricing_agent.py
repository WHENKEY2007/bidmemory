"""Pricing Agent on Band: recalls winning/losing price levels, gives
the band, then mentions Proposal Agent. Register "Pricing Agent" in
Band and put its ID/key under `pricing:` in agent_config.yaml."""
from band_team import run_agent

if __name__ == "__main__":
    run_agent("pricing")
