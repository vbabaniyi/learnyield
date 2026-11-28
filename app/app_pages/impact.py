import numpy as np
import pandas as pd
import streamlit as st

from learnyield import decision as Dc
from services import data
from services.ui import fmt_m

L = data.latest()
T = data.decision_table()
opts = data.country_options(L)

st.subheader("What could targeted action recover?", anchor=False)
st.markdown("Every number on this page is a **scenario** computed from data plus the assumptions you set below. "
            "Only two factors come from published sources: textbook price (US$4–6, World Bank 2008) and 2.71 kg CO₂e per printed book "
            "(Wells et al. 2012). None of these are measured intervention effects.")

tiers = sorted(T.action_tier.unique())
default_sel = list(T.index[T.action_tier <= "3 Prepare reversible action"])
mode = st.segmented_control("Countries", ["Action tiers 1–3", "Pick countries"], default="Action tiers 1–3", key="imp_mode")
if mode == "Pick countries":
    sel = st.multiselect("Countries", list(T.index), default=["NGA", "ETH", "TZA"], format_func=lambda c: opts.get(c, c), key="imp_countries")
else:
    sel = default_sel
    st.caption(f"{len(sel)} countries: " + ", ".join(opts.get(c, c) for c in sel))

with st.form("assumptions", border=True):
    st.markdown("**Scenario assumptions** (central case; low and high scale proportionally)")
    c = st.columns(3)
    q = c[0].slider("Share of the in-school learning leak closed", 1, 50, 10, format="%d%%", key="a_q",
                    help="Hypothetical. Not an estimate of what any programme achieves.")
    books = c[1].slider("Core textbooks per student", 1, 8, 4, key="a_books", help="Assumption")
    life0 = c[2].slider("Book life without reuse (years)", 1, 4, 2, key="a_life0", help="Assumption. Unmeasured in most countries: the biggest driver of the range")
    c = st.columns(3)
    life1 = c[0].slider("Book life with a reuse programme (years)", 2, 8, 5, key="a_life1", help="World Bank (2008) reports 6–8 years achievable at secondary with good book care")
    price = c[1].slider("Price per textbook (US$)", 4.0, 6.0, 5.0, 0.5, key="a_price", help="World Bank (2008) benchmark range for Sub-Saharan Africa")
    c[2].metric("CO₂e per book", "2.71 kg", help="Wells et al. (2012), paperback, cradle-to-gate. A proxy for a textbook")
    st.form_submit_button("Recalculate", icon=":material/calculate:")

if life1 <= life0:
    st.warning("Book life with reuse must exceed life without reuse; no materials savings under these settings.")
sc = Dc.Scenario(quality_leak_reduction=(q / 200, q / 100, q / 50), books_per_student=(books / 2, books, books * 1.5),
                 life_baseline=(min(life0 + 1, life1), life0, max(life0 - 1, 1)), life_reuse=(life1, life1, life1 + 1),
                 price_usd=(4.0, price, 6.0))
rows = []
for code in sel:
    i = Dc.impact(L, code, sc)
    m = i["materials"]
    rows.append({"code": code, "Country": i["entity"],
                 "Learning-years recovered per cohort": i["learning"]["learning_years_recovered_per_cohort"][1],
                 "Spending on schooling not becoming learning (US$/yr)": i["spending"]["spent_on_schooling_not_learning_usd"] if i["spending"] else np.nan,
                 "Books saved/yr": m["books_saved_per_year"][1] if m else np.nan,
                 "US$ saved/yr": m["usd_saved_per_year"][1] if m else np.nan,
                 "tCO2e avoided/yr": m["tco2e_saved_per_year"][1] if m else np.nan,
                 "low_l": i["learning"]["learning_years_recovered_per_cohort"][0], "high_l": i["learning"]["learning_years_recovered_per_cohort"][2],
                 "low_u": m["usd_saved_per_year"][0] if m else np.nan, "high_u": m["usd_saved_per_year"][2] if m else np.nan,
                 "low_c": m["tco2e_saved_per_year"][0] if m else np.nan, "high_c": m["tco2e_saved_per_year"][2] if m else np.nan})
R = pd.DataFrame(rows)
if R.empty:
    st.info("Select at least one country.")
    st.stop()

with st.container(horizontal=True):
    st.metric("Learning-years recovered per cohort", fmt_m(R["Learning-years recovered per cohort"].sum()), border=True,
              help=f"Range {fmt_m(R.low_l.sum())}–{fmt_m(R.high_l.sum())} (half to double the share you set)")
    st.metric("Public spending on schooling not becoming learning", f"US${fmt_m(R['Spending on schooling not becoming learning (US$/yr)'].sum())}/yr", border=True,
              help=f"{R['Spending on schooling not becoming learning (US$/yr)'].notna().sum()} of {len(R)} countries have spending data. Not a saving: shows what's at stake")
    st.metric("Textbook spending avoided by reuse", f"US${fmt_m(R['US$ saved/yr'].sum())}/yr", border=True,
              help=f"Range US${fmt_m(R.low_u.sum())}–{fmt_m(R.high_u.sum())}")
    st.metric("Emissions avoided by reuse", f"{fmt_m(R['tCO2e avoided/yr'].sum())} tCO₂e/yr", border=True,
              help=f"Range {fmt_m(R.low_c.sum())}–{fmt_m(R.high_c.sum())}")

st.dataframe(R.drop(columns=["code", "low_l", "high_l", "low_u", "high_u", "low_c", "high_c"]), hide_index=True, alt="Impact scenarios by country",
             column_config={c: st.column_config.NumberColumn(c, format="compact") for c in R.columns if c not in ("code", "Country")})
st.download_button("Download scenario table (CSV)", R.to_csv(index=False).encode("utf-8"), "learnyield_scenarios.csv", "text/csv",
                   icon=":material/download:")

with st.expander("How each number is computed", icon=":material/functions:"):
    st.markdown(
        "- **Learning-years recovered** = (expected years − learning-adjusted years) × share closed × one cohort (school-age population ÷ 12).\n"
        "- **Spending on schooling not becoming learning** = public spending per student (WDI, latest year from 2010) × enrolled students × share of "
        "expected schooling that doesn't become learning. Assumes spending is spread evenly across years.\n"
        "- **Textbook reuse** = enrolled students × books per student × (1 ÷ life without reuse − 1 ÷ life with reuse), × price, × 2.71 kg CO₂e.\n"
        "- **Why a planner should care:** the materials range is driven most by current book life, which is rarely measured. "
        "Measuring it is the cheapest way to narrow the estimate before buying books.")
