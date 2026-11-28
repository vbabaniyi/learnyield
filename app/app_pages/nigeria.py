import pandas as pd
import streamlit as st

from learnyield import decision as Dc
from learnyield import viz as V
from learnyield.nigeria import ESTIMATES, WHY_THEY_DIFFER
from services import data
from services.ui import chart, fmt_range

L = data.latest()
D = data.decomposition()
T = data.decision_table()
n = L.loc["NGA"]
d = D.loc["NGA"]
t = T.loc["NGA"]

st.subheader("Nigeria: the country the standard dataset can't see", anchor=False)
st.markdown(
    "Nigeria has **no rows at all** in the supplied global out-of-school dataset, yet published estimates put it among the world's largest "
    "out-of-school populations. **You can't target resources at children you can't count.** LearnYield therefore diagnoses Nigeria from what "
    "*is* measured, and shows the out-of-school estimates side by side instead of choosing one."
)

with st.container(horizontal=True):
    st.metric("Learning-adjusted years", f"{d.learn:.1f} of 14", border=True, help="LAYS 2018 (the 2020 value repeats 2018)")
    st.metric("Years lost to low learning", f"{d.quality:.1f}", border=True, help="Shortfall from the HCI benchmark (625)")
    st.metric("Years not enrolled", f"{d.enrol:.1f}", border=True)
    st.metric("Priority rank", f"{int(t['rank'])}", border=True, help=f"Range {int(t.p05)}–{int(t.p95)} across random weightings; top 20 in {t.share_top20:.0%}")

st.markdown("#### How many children are out of school? It depends who you ask, and what they count")
est = pd.DataFrame(ESTIMATES)
st.dataframe(est[["estimate", "covers", "year", "method", "source", "url"]], hide_index=True, alt="Nigeria out-of-school estimates by source",
             column_config={"estimate": "Estimate", "covers": "Who is counted", "year": "Year", "method": "Method", "source": "Source",
                            "url": st.column_config.LinkColumn("Link", display_text="open")})
for w in WHY_THEY_DIFFER:
    st.markdown(f"- {w}")
st.caption("Only the 20 million figure matches the supplied file's scope (primary + secondary school age). On that basis Nigeria would be about a fifth of "
           "the 102.4 million in Sub-Saharan Africa (UIS 2019 aggregate), but years and methods differ, so treat this as indicative. "
           "The government figure is reported via a newspaper quoting the ministry (secondary source).")

st.markdown("#### Nigeria against its peers")
peers = D.loc[["NGA", "ETH", "NER", "TCD", "CIV", "GHA", "PAK"]].sort_values("learn", ascending=False)
chart(V.fig_decomp_countries(peers, "Nigeria loses years to both leaks: 5.2 to low learning and 3.8 to non-enrolment",
                             "The 14 possible school years, HCI 2020 wave. Nigeria: 2018 values carried forward; with its 2017 HCI enrolment estimate, non-enrolment would be the larger leak", height=420),
      alt="Stacked bars for Nigeria and six peers")
pt = L.loc[peers.index, ["entity", "no_edu_2015", "no_edu_2020", "pri_gpi", "pri_year", "ter_gpi"]]
st.dataframe(pt, hide_index=True, alt="Peer comparison table",
             column_config={"entity": "Country", "no_edu_2015": st.column_config.NumberColumn("No formal education 2015 %", format="%.0f"),
                            "no_edu_2020": st.column_config.NumberColumn("2020 %", format="%.0f"),
                            "pri_gpi": st.column_config.NumberColumn("Primary parity (F÷M)", format="%.2f"),
                            "pri_year": st.column_config.NumberColumn("Year", format="%d"),
                            "ter_gpi": st.column_config.NumberColumn("Tertiary parity (F÷M)", format="%.2f")})

st.markdown("#### What the data says, and what it can't")
c1, c2 = st.columns(2)
with c1.container(border=True, height="stretch"):
    st.markdown("**Measured**")
    st.markdown(f"- Learning-adjusted years: 4.25 (2017) → **{n.lays_2018:.2f} (2018)**. Much of that jump reflects a revised enrolment estimate (expected years 8.2 → 10.2), not measured learning gains\n"
                f"- Half of expected schooling ({d.quality / (d.quality + d.learn):.0%}) falls below the HCI learning benchmark\n"
                f"- No formal education: **{n.no_edu_2015:.0f}% → {n.no_edu_2020:.0f}%** (2015 → 2020)\n"
                f"- Primary net enrolment, girls vs boys: **{n.pri_f:.1f}% vs {n.pri_m:.1f}%** (2010)\n"
                f"- Tertiary enrolment, women vs men: **{n.ter_f:.1f}% vs {n.ter_m:.1f}%** ({int(n.ter_year)})")
with c2.container(border=True, height="stretch"):
    st.markdown("**Not measurable from these sources**")
    st.markdown("- Out-of-school counts in the supplied dataset (absent)\n"
                "- Secondary net enrolment, so the primary → secondary retention leak can't be sized\n"
                "- Government spending per student (absent in World Bank WDI), so spending waste can't be estimated\n"
                "- A 2020 learning measurement (the 2020 value repeats 2018)\n"
                "- Anything below national level")

st.markdown("#### Recommended mix and payoff")
st.markdown("**Diagnosis: both leaks are large and close in size**, and which one is larger depends on the HCI vintage and the learning standard. "
            "So Nigeria needs **foundational learning and access together**, not one or the other.")
st.markdown(f"Rule-based primary intervention: **{t.primary}**. Also indicated: " +
            ", ".join(n_ for k, n_ in (("access", "access"), ("materials", "reusable learning materials"), ("sustainability", "sustainability curricula (fast-growing school-age population)")) if t[k]) +
            (". **Girls' focus**: primary parity 0.83." if t.girls_focus else "."))
imp = Dc.impact(L, "NGA")
st.markdown("- Learning-years at stake per cohort if 5 / 10 / 20% of the learning shortfall were closed: " + fmt_range(imp["learning"]["learning_years_recovered_per_cohort"]))
st.markdown("- Textbook reuse (gross, before programme costs), books saved per year: " + fmt_range(imp["materials"]["books_saved_per_year"]) +
            "; US$ " + fmt_range(imp["materials"]["usd_saved_per_year"], "$") + "; tCO₂e " + fmt_range(imp["materials"]["tco2e_saved_per_year"]))
st.caption("Scenarios, not forecasts of intervention effects. The materials range is wide mostly because current book life in Nigerian schools is "
           "unmeasured. Measuring it is the cheapest way to narrow the estimate.")
