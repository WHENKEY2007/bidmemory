"""BidMemory dashboard (Step 5, pulled forward): memory OFF vs ON.

Run:  streamlit run dashboard.py
Needs .env with HINDSIGHT_API_KEY for the real recall. If the key is
missing it says so plainly instead of faking memory.
"""
import os

import streamlit as st
from dotenv import load_dotenv

from bid_agents import NEW_TENDER, reflect_lessons, run_bid_team

load_dotenv()
st.title("BidMemory - the bid team that learns why it lost")
st.caption("Seeded past bids are demo data. Warnings cite real recalled memories.")

memory_on = st.toggle("Memory (Hindsight recall)", value=True)

recalled = []
if memory_on:
    key = os.environ.get("HINDSIGHT_API_KEY", "").strip()
    if not key:
        st.error("HINDSIGHT_API_KEY is empty in .env - add your key, "
                 "run seed_memory.py once, then refresh.")
    else:
        from hindsight_client import Hindsight
        client = Hindsight(base_url="https://api.hindsight.ai", api_key=key)
        result = client.recall(
            bank_id="bidmemory",
            query="Why did we lose past tenders? Missing documents, "
                  "pricing, and EMD problems?")
        recalled = [m.text for m in result.results]
        with st.expander(f"Recalled memories ({len(recalled)})"):
            for text in recalled:
                st.write("-", text)

tender = NEW_TENDER
st.subheader(tender["name"])
st.write(f"Base estimate: Rs {tender['base_estimate_inr']:,} | "
         f"Draft price: +{tender['draft_price_pct']}% | "
         f"EMD official deadline: day {tender['emd_deadline_days']}")

for result in run_bid_team(tender, recalled):
    st.markdown(f"### {result['agent']} Agent")
    st.write(result["verdict"])
    for warning in result["warnings"]:
        st.warning(warning)
    if result["agent"] == "Eligibility":
        st.table(result["rows"])
    st.caption(result["next"])

st.subheader("Lessons from past bids (reflect)")
for lesson in reflect_lessons(recalled):
    st.write("-", lesson)
st.info("Human bid manager approves the final bid. Nothing is auto-submitted.")
