import numpy as np
import pandas as pd
import streamlit as st

from learnyield import decision as Dc
from learnyield import viz as V
from services import data
from services.ui import chart, fmt_m, fmt_range

L = data.latest()
T = data.decision_table()
D = data.decomposition()
opts = data.country_options(L)
codes = list(opts)

code = st.selectbox("Country", codes, index=codes.index("NGA"), format_func=lambda c: opts[c], key="country", bind="query-params",
                    help="The URL updates, so you can share a link to this country.")
r = L.loc[code]
st.subheader(r.entity, anchor=False)
st.caption(f"{r.region if isinstance(r.region, str) else 'Region n/a'} · {r.income if isinstance(r.income, str) else 'Income group n/a'}")

if code not in D.index:
    st.warning("LearnYield can't rank this country: there is no Human Capital Index learning data (LAYS) for it. "
               "That is a measurement gap, not evidence of low need. Assess it with national and humanitarian data sources.",
               title="Unranked: no learning data", icon=":material/visibility_off:")
    cols = st.columns(3)
    cols[0].metric("Out-of-school rate", f"{r.oos_rate:.0%}" if pd.notna(r.oos_rate) else "n/a", help=f"Latest year: {int(r.oos_year) if pd.notna(r.oos_year) else 'n/a'}")
    cols[1].metric("Primary net enrolment", f"{r.pri:.0f}%" if pd.notna(r.pri) else "n/a")
    cols[2].metric("No formal education (2020)", f"{r.no_edu_2020:.0f}%" if pd.notna(r.no_edu_2020) else "n/a")
    st.stop()

d = D.loc[code]
t = T.loc[code] if code in T.index else None

# --- 1. The leak --------------------------------------------------------------------------------
with st.container(horizontal=True):
    st.metric("Learning-adjusted years", f"{d.learn:.1f} of 14", border=True)
    st.metric("Years lost to low learning", f"{d.quality:.1f}", border=True, help="Shortfall from the HCI benchmark (test score 625, TIMSS advanced)")
    st.metric("Years not enrolled", f"{d.enrol:.1f}", border=True)
    close = abs(d.quality - d.enrol) < 1.5
    st.metric("Larger leak", "Both (close)" if close else ("Low learning" if d.dominant_leak == "Quality" else "Not enrolled"), border=True,
              help="Leaks within 1.5 years of each other count as close: the order can flip with the HCI vintage or learning standard, so treat both as priorities")
row = pd.DataFrame([{"entity": r.entity, "learn": d.learn, "quality": d.quality, "enrol": d.enrol}])
chart(V.fig_decomp_countries(row, f"{r.entity}: where the 14 possible school years go",
                             "HCI 2020 wave" + (" (values carried forward from 2018)" if r.lays_carried_forward else ""), height=260),
      alt=f"One stacked bar for {r.entity}")

# --- 2. Rank and confidence ------------------------------------------------------------------------
st.markdown("#### Priority and confidence")
if t is not None:
    c = st.columns(4)
    c[0].metric("Priority rank", f"{int(t['rank'])} of {len(T)}", border=True, help="Default weights. See 'Where to act first' to change them.")
    c[1].metric("Rank range", f"{int(t.p05)}–{int(t.p95)}", border=True, help="5th–95th percentile across 2,000 random weightings of the index components.")
    c[2].metric("In the top 20 under", f"{t.share_top20:.0%} of weightings", border=True)
    c[3].metric("Action tier", t.action_tier[2:], border=True,
                help="Act now: top-20 in ≥80% of weightings, no data gaps · Act and fill data gaps · Prepare reversible action: 30–80% · Monitor: <30% · Not a priority: never top 20.")
    gaps = [n for n, ok in (("LAYS trend 2017→2020", t.has_trend), ("gender parity", t.has_gender), ("primary→secondary drop-off", pd.notna(r.dropoff))) if not ok]
    if gaps:
        st.info("Missing for this country: " + ", ".join(gaps) + ". Missing index components are treated as neutral; collect them before committing funds.",
                icon=":material/database:")

# --- 3. What to do -----------------------------------------------------------------------------------
st.markdown("#### Recommended intervention mix")
prim = t.primary if t is not None else None
rows = []
for key, name in (("access", "Access"), ("retention", "Retention"), ("foundational", "Foundational learning"),
                  ("materials", "Reusable learning materials"), ("sustainability", "Sustainability curricula")):
    if t is not None and bool(t[key]):
        rows.append({"Intervention": ("★ " if name == prim else "") + name, "Why it fits": Dc.INTERVENTIONS[name]})
if rows:
    st.dataframe(pd.DataFrame(rows), hide_index=True, alt="Recommended interventions and their rationale")
st.caption(f"★ = primary intervention, from the {'leak typology' if t is not None and t.primary_source == 'typology' else 'larger leak in years'}. "
           "Rules are listed on the 'Evidence and methods' page.")
if t is not None and t.girls_focus:
    st.markdown(":material/female: **Girls' focus:** girls' enrolment is below parity (GPI < 0.97) at primary or secondary.")
if t is not None and t.boys_focus:
    st.markdown(":material/male: **Boys' focus:** boys drop off more between primary and secondary.")
if t is not None and isinstance(t.get("type"), str):
    st.markdown(f"Leak type (clustering of access, retention and quality leaks): **{t['type']}**")
else:
    st.caption("Leak type (clustering) not available: needs same-year primary and secondary enrolment.")

# --- 4. Payoff scenarios -----------------------------------------------------------------------------
st.markdown("#### What is at stake (scenarios, not forecasts)")
imp = Dc.impact(L, code)
c = st.columns(3)
with c[0].container(border=True, height="stretch"):
    st.markdown("**Learning**")
    st.markdown(f"{imp['learning']['share_of_schooling_not_learning']:.0%} of expected schooling falls below the HCI learning benchmark.")
    st.markdown("Learning-years at stake per cohort if 5–20% of the shortfall were closed: " + fmt_range(imp["learning"]["learning_years_recovered_per_cohort"]))
    st.caption(imp["learning"]["assumption"])
with c[1].container(border=True, height="stretch"):
    st.markdown("**Money**")
    if imp["spending"]:
        st.markdown(f"Indicative public spending associated with the learning shortfall: **US${fmt_m(imp['spending']['spent_on_schooling_not_learning_usd'])} a year** "
                    f"(of US${fmt_m(imp['spending']['public_spend_usd_per_year'])}, {imp['spending']['year']}).")
        st.caption(imp["spending"]["assumption"])
    else:
        st.markdown("Not estimated: no spending-per-student data.")
    if imp["retention"]:
        st.markdown(f"Primary investment in students who don't continue: **US${fmt_m(imp['retention']['primary_investment_without_continuation_usd'])}** per cohort.")
with c[2].container(border=True, height="stretch"):
    st.markdown("**Materials (reuse, gross)**")
    if imp["materials"]:
        st.markdown("Books saved per year: " + fmt_range(imp["materials"]["books_saved_per_year"]))
        st.markdown("US$ saved per year: " + fmt_range(imp["materials"]["usd_saved_per_year"], "$"))
        st.markdown("tCO₂e avoided per year: " + fmt_range(imp["materials"]["tco2e_saved_per_year"]))
        st.caption(imp["materials"]["assumption"])
    else:
        st.markdown("Not estimated: no enrolment data.")
for n in imp["notes"]:
    st.caption(f":material/info: {n}")

# --- 5. Benchmark ----------------------------------------------------------------------------------------
mdl = data.lays_model()
if mdl is not None:
    x = pd.DataFrame([{"log_gdp": np.log(r.gdp_pc_2018) if pd.notna(r.gdp_pc_2018) else np.nan, "pri": r.pri, "sec": r.sec,
                       "ter": np.log1p(r.ter) if pd.notna(r.ter) else np.nan}])
    with st.expander("Is learning below what income and enrolment would predict?", icon=":material/query_stats:"):
        if x.isna().any(axis=None):
            st.write("Not available: income or enrolment data missing.")
        else:
            pred = float(mdl["model"].predict(x[mdl["features"]])[0])
            hw = mdl["pi80_halfwidth"]
            st.markdown(f"Expected learning-adjusted years given income and enrolment: **{pred:.1f}** (80% range {pred - hw:.1f}–{pred + hw:.1f}). "
                        f"Actual: **{r.lays:.1f}** ({int(r.lays_year)}).")
            st.caption("Linear benchmark (cross-validated error 0.66 years, n=88). An association, not a target; never used for ranking.")
