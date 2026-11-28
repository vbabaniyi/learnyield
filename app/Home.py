"""LearnYield: entry point. Run from the repository root: streamlit run app/Home.py"""
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))

from services import data  # noqa: E402

st.set_page_config(page_title="LearnYield", page_icon=":material/school:", layout="wide")

missing = data.check_artifacts()
if missing:
    st.error(f"Precomputed artifacts are missing: {', '.join(missing)}. Run `python scripts/run_pipeline.py` first.",
             title="LearnYield can't start")
    st.stop()


page = st.navigation(
    [
        st.Page("app_pages/overview.py", title="Overview", icon=":material/insights:", default=True,
                help="The main finding in one screen: where the 14 possible school years go, and why the fix differs by country."),
        st.Page("app_pages/country.py", title="Country explorer", icon=":material/travel_explore:",
                help="Pick a country: its leak, priority rank and range, recommended intervention, and scenario payoffs."),
        st.Page("app_pages/priorities.py", title="Where to act first", icon=":material/format_list_numbered:",
                help="The priority ranking with adjustable weights, action tiers, and the countries the data cannot rank."),
        st.Page("app_pages/nigeria.py", title="Nigeria spotlight", icon=":material/flag:",
                help="Nigeria's leak, the out-of-school estimate range and why the estimates differ, peers and payoffs."),
        st.Page("app_pages/impact.py", title="Impact scenarios", icon=":material/eco:",
                help="Learning, money and materials recovered under adjustable, clearly labelled scenario assumptions."),
        st.Page("app_pages/evidence.py", title="Evidence and methods", icon=":material/science:",
                help="Required analyses A–E, robustness tests, model checks, limitations and sources."),
    ],
    position="top",
)
st.title("LearnYield", anchor=False)
st.caption("Turn school years into learning, not waste · Team Snickers · Education track, SDG 12")
page.run()
