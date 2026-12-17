"""Eligibility Agent on Band: recalls past losses, flags documents,
then mentions Pricing Agent. Register "Eligibility Agent" in Band and
put its ID/key under `eligibility:` in agent_config.yaml."""
from band_team import run_agent

if __name__ == "__main__":
    run_agent("eligibility")
