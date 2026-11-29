import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from learnyield import decision as Dc
from learnyield import viz as V
from services import data
from services.ui import chart

L = data.latest()
C = data.components()
T = data.decision_table()
D = data.decomposition()

st.subheader("Where would targeted action yield the most?", anchor=False)
m10 = data.results("m10_results")
st.markdown("The LearnYield index ranks countries on scale, severity and gender gap. A fourth component, stagnation, is off by default: "
            "learning shows no detectable change overall, and country changes mostly reflect HCI revisions. **The weights are a value judgement**: "
            "change them and the ranking updates. The action tier comes from how often a country stays in the top 20 across 2,000 random "
            "weightings, so it doesn't depend on any one set of weights.")
st.success("In the top 20 in at least 80% of weightings under **each** of four weighting schemes: " + ", ".join(m10["priority"]["robust_under_all_priors"]) +
           ". This is the most defensible place to start.", icon=":material/verified:")

LABELS = {"lost_learning_years_total": "Scale: learning-years lost per cohort", "yield_gap": "Severity: share of 14 years not becoming learning",
          "gender_gap": "Gender gap (either sex)", "stagnation": "Stagnation: no learning gain 2017–2020"}
with st.form("weights", border=True):
    st.markdown("**Index weights** (normalised to 100%)")
    cols = st.columns(4)
    w = {k: cols[i].slider(LABELS[k], 0, 100, int(Dc.DEFAULT_WEIGHTS[k] * 100), step=5, key=f"w_{k}", help=Dc.COMPONENTS[k])
         for i, k in enumerate(Dc.COMPONENTS)}
    st.form_submit_button("Update ranking", icon=":material/refresh:")
if sum(w.values()) == 0:
    st.warning("All weights are zero; using the defaults.")
    w = {k: v * 100 for k, v in Dc.DEFAULT_WEIGHTS.items()}

P = Dc.priority_index(C, w)
P = P.join(T[["action_tier", "share_top20", "p05", "p95", "primary"]])
P = P.join(D[["dominant_leak"]])
n_top = st.segmented_control("Show", [20, 40, len(P)], default=20, format_func=lambda n: "All" if n == len(P) else f"Top {n}", key="n_top")

view = P.head(n_top or 20).reset_index()[["rank", "entity", "score", "action_tier", "share_top20", "p05", "p95", "dominant_leak", "primary"]]
view["rank_range"] = view.p05.astype(int).astype(str) + "–" + view.p95.astype(int).astype(str)
st.dataframe(
    view.drop(columns=["p05", "p95"]), hide_index=True, alt="Priority ranking table",
    column_order=["rank", "entity", "score", "action_tier", "share_top20", "rank_range", "dominant_leak", "primary"],
    column_config={
        "rank": st.column_config.NumberColumn("Rank", width="small"),
        "entity": st.column_config.TextColumn("Country"),
        "score": st.column_config.ProgressColumn("Index score", min_value=0, max_value=100, format="%.0f"),
        "action_tier": st.column_config.TextColumn("Action tier", help="Based on rank survival across 2,000 random weightings, not on the weights above"),
        "share_top20": st.column_config.ProgressColumn("In top 20 under…", min_value=0, max_value=1, format="percent",
                                                       help="Share of 2,000 random weightings that put the country in the top 20"),
        "rank_range": st.column_config.TextColumn("Rank range (5–95%)"),
        "dominant_leak": st.column_config.TextColumn("Bigger leak"),
        "primary": st.column_config.TextColumn("Primary intervention"),
    },
)

changed = set(P.head(20).index) ^ set(T.sort_values("rank").head(20).index)
if changed:
    st.caption(f"With your weights, {len(changed) // 2} of the default top 20 change.")

fig = go.Figure(go.Choropleth(locations=P.index, z=P["rank"].clip(upper=60), text=P.entity, reversescale=True,
                              colorscale=[[0, V.SEQ[0]], [0.5, V.SEQ[3]], [1, V.SEQ[6]]], zmin=1, zmax=60,
                              customdata=P[["score", "action_tier"]].values,
                              hovertemplate="<b>%{text}</b><br>Rank %{z}<br>Score %{customdata[0]:.0f} · %{customdata[1]}<extra></extra>",
                              marker_line=dict(color="white", width=0.4),
                              colorbar=dict(title="Rank", tickvals=[1, 20, 40, 60], ticktext=["1", "20", "40", "60+"], len=0.7, thickness=12)))
fig.update_geos(showframe=False, showcoastlines=False, projection_type="natural earth", landcolor="#f5f5f5", showland=True, lataxis_range=[-56, 78])
V.style(fig, "Priority map with your weights", f"Darker = higher priority. n={len(P)} ranked countries; grey = unranked or no data", height=480)
chart(fig, alt="World map of priority rank")

st.markdown("#### Countries LearnYield cannot rank")
U = data.unranked(L, D)
st.markdown(f"**{len(U)} countries** have no Human Capital Index learning data. **Absence from the ranking is a measurement gap, not evidence of low need.** "
            "Several are among the most fragile education systems.")
st.dataframe(U.sort_values("oos_rate", ascending=False).reset_index(drop=True), hide_index=True, alt="Unranked countries",
             column_config={"entity": "Country", "region": "Region", "oos_rate": st.column_config.NumberColumn("Out-of-school rate", format="percent"),
                            "oos_year": st.column_config.NumberColumn("OOS year", format="%d"), "pri": st.column_config.NumberColumn("Primary NER %", format="%.0f"),
                            "no_edu_2020": st.column_config.NumberColumn("No formal education % (2020)", format="%.0f")})
