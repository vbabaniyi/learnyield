"""Missions 10-11: typology, priority index + weight sensitivity, uncertainty-to-action tiers, intervention matcher,
impact scenarios. Writes data/processed/decision_table.parquet, artifacts/m10_results.json, models/typology.joblib, figures."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import joblib
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from learnyield import analysis as A
from learnyield import decision as Dc
from learnyield import viz as V
from learnyield.paths import ARTIFACTS, FIGURES, PROCESSED, ROOT

L = A.latest()
R = {}

# --- typology -------------------------------------------------------------------------------
T = Dc.typology(L, n_boot=200)
S = T["scores"]
R["typology"] = {"k": T["k"], "n": int(len(S)), "diagnostics": T["diagnostics"].round(3).to_dict("records"),
                 "centroids": T["centroids"].round(2).reset_index().to_dict("records"),
                 "members": S.groupby("type").entity.apply(list).to_dict()}
Z = StandardScaler().fit(S[Dc.LEAK_COLS])
km = KMeans(T["k"], n_init=50, random_state=0).fit(Z.transform(S[Dc.LEAK_COLS]))
(ROOT / "models").mkdir(exist_ok=True)
joblib.dump({"scaler": Z, "kmeans": km, "features": Dc.LEAK_COLS, "names": Dc.name_clusters(T["centroids"][Dc.LEAK_COLS])},
            ROOT / "models" / "typology.joblib")

# typology vs decomposition rule (agreement check)
dom = L.dominant_leak.reindex(S.index)
R["typology_vs_dominant_leak"] = pd.crosstab(S.type, dom).to_dict()

# --- priority index + sensitivity -----------------------------------------------------------
C = Dc.index_components(L)
P = Dc.priority_index(C)
SENS = Dc.weight_sensitivity(C, n=2000, top=20)
comps3 = ("lost_learning_years_total", "yield_gap", "gender_gap")
rk = np.array([Dc.priority_index(C, {**dict(zip(comps3, w)), "stagnation": 0.0}).reindex(C.index)["rank"].values
               for w in np.random.default_rng(1).dirichlet(np.ones(3), 300)])
# prior sensitivity (critic m12 M6): which countries are robust top-20 under every reasonable weight prior?
priors = {
    "uniform Dirichlet(1), 3 components": dict(alpha=1.0),
    "dispersed Dirichlet(0.5), 3 components": dict(alpha=0.5),
    "concentrated near defaults Dirichlet(8,8,4)": dict(alpha=[8, 8, 4]),
    "uniform incl. stagnation, 4 components": dict(alpha=1.0, components=tuple(Dc.COMPONENTS)),
}
prior_sets = {}
for name, kw in priors.items():
    sp = Dc.weight_sensitivity(C, n=1000, top=20, seed=3, **kw)
    prior_sets[name] = sorted(sp.index[sp.share_top20 >= 0.8])
robust_all = sorted(set.intersection(*[set(v) for v in prior_sets.values()]))
from scipy.stats import spearmanr
base = P.reindex(C.index)["rank"].values
rhos = [spearmanr(base, r).statistic for r in rk]
R["priority"] = {"n": int(len(P)), "weights": Dc.DEFAULT_WEIGHTS, "top20": P.head(20)[["entity", "score", "rank"]].round(1).to_dict("records"),
                 "spearman_vs_random_weights": {"median": float(np.median(rhos)), "p05": float(np.percentile(rhos, 5))},
                 "top20_stable_share>=0.8": int((SENS.share_top20 >= 0.8).sum()),
                 "prior_sensitivity": {k: {"n": len(v), "countries": [C.entity[c] for c in v]} for k, v in prior_sets.items()},
                 "robust_under_all_priors": [C.entity[c] for c in robust_all]}

# --- uncertainty-to-action tiers -------------------------------------------------------------
M = Dc.match_interventions(L, types=S["type"])
tbl = P.join(SENS[["median_rank", "p05", "p95", "share_top20"]]).join(M.drop(columns="entity"))
tbl = tbl.join(S[["access", "retention", "quality", "type"]].add_prefix("leak_").rename(columns={"leak_type": "type"}), how="left")
tbl["oos_visible"] = L.oos_visible.reindex(tbl.index)
tbl["data_gaps"] = (~tbl.has_trend).astype(int) + (~tbl.has_gender).astype(int) + L.dropoff.reindex(tbl.index).isna().astype(int)


def tier(r):
    if r.share_top20 >= 0.8 and r.data_gaps == 0:
        return "1 Act now"
    if r.share_top20 >= 0.8:
        return "2 Act, and fill data gaps"
    if r.share_top20 >= 0.3:
        return "3 Prepare reversible action"
    if r.share_top20 > 0:
        return "4 Monitor"
    return "5 Lower priority on current evidence"


tbl["action_tier"] = tbl.apply(tier, axis=1)
tbl.to_parquet(PROCESSED / "decision_table.parquet")
tbl.to_csv(PROCESSED / "decision_table.csv")
R["tiers"] = tbl.action_tier.value_counts().sort_index().to_dict()
R["tier_members"] = tbl[tbl.action_tier < "4"].groupby("action_tier").entity.apply(list).to_dict()
R["matcher_counts"] = {"primary": M.primary.value_counts().to_dict(), **{k: int(M[k].sum()) for k in ["access", "retention", "foundational", "materials", "sustainability", "girls_focus", "boys_focus"]}}

# --- impact: Nigeria + all priority countries --------------------------------------------------
imp = {c: Dc.impact(L, c) for c in tbl.index[tbl.share_top20 >= 0.3]}
imp["NGA"] = Dc.impact(L, "NGA")
R["impact_nigeria"] = imp["NGA"]
agg = {"learning_years_recovered_per_cohort": [sum(i["learning"]["learning_years_recovered_per_cohort"][j] for i in imp.values() if np.isfinite(i["learning"]["learning_years_recovered_per_cohort"][j])) for j in range(3)],
       "books_saved_per_year": [sum(i["materials"]["books_saved_per_year"][j] for i in imp.values() if i["materials"]) for j in range(3)],
       "usd_saved_per_year": [sum(i["materials"]["usd_saved_per_year"][j] for i in imp.values() if i["materials"]) for j in range(3)],
       "tco2e_saved_per_year": [sum(i["materials"]["tco2e_saved_per_year"][j] for i in imp.values() if i["materials"]) for j in range(3)],
       "spend_on_schooling_not_learning_usd": sum(i["spending"]["spent_on_schooling_not_learning_usd"] for i in imp.values() if i["spending"]),
       "countries": len(imp), "countries_with_spending": sum(1 for i in imp.values() if i["spending"])}
R["impact_priority_countries"] = agg

# --- figures ------------------------------------------------------------------------------
top = SENS.head(25).iloc[::-1]
fig = go.Figure()
fig.add_trace(go.Scatter(x=top.p95, y=top.entity, mode="markers", marker=dict(size=0.1, color="rgba(0,0,0,0)"), showlegend=False, hoverinfo="skip"))
for _, r in top.iterrows():
    fig.add_shape(type="line", x0=r.p05, x1=r.p95, y0=r.entity, y1=r.entity, line=dict(color=V.NEUTRAL, width=6))
fig.add_trace(go.Scatter(x=top.base_rank, y=top.entity, mode="markers", name="Rank with default weights", marker=dict(color=V.BLUE, size=10),
                         hovertemplate="%{y}: rank %{x}<extra></extra>"))
fig.add_trace(go.Scatter(x=top.p95 + 1.5, y=top.entity, mode="text", text=[f"{s:.0%}" for s in top.share_top20], textposition="middle right",
                         textfont=dict(size=11, color=V.TEXT2), showlegend=False, hoverinfo="skip"))
fig.add_vline(x=20.5, line=dict(color=V.TEXT2, dash="dot", width=1))
fig.update_xaxes(title="Priority rank (1 = highest). Grey bar: 5th–95th percentile across 2,000 random weightings · % = share of weightings in the top 20", range=[0, max(60, top.p95.max() + 10)])
fig.update_layout(legend=dict(y=1.02))
V.style(fig, f"{int((SENS.share_top20 >= 0.8).sum())} countries stay top-20 in 80%+ of weightings; {len(robust_all)} under every weight prior tested",
        f"Top 25 by the default LearnYield index (n={len(P)} countries). Weights drawn uniformly over scale, severity and gender gap (stagnation off)", height=680)
fig.write_image(FIGURES / "P1_priority_sensitivity.png", width=1100, height=680, scale=2)

ORDER = ["Access gap", "Retention leak", "In school, not learning", "On track"]
cent = T["centroids"].assign(o=lambda d: d.type.map({t: i for i, t in enumerate(ORDER)}).fillna(9)).sort_values("o")
fig2 = go.Figure()
for lc, col in zip(Dc.LEAK_COLS, [V.BLUE, V.ORANGE, V.AQUA]):
    fig2.add_trace(go.Bar(x=[f"{t} (n={int(n)})" for t, n in zip(cent.type, cent.n)], y=cent[lc], name={"access": "Access: % of primary-age not enrolled",
                          "retention": "Retention: primary→secondary drop-off (pts)", "quality": "Quality: % of schooling not producing learning"}[lc],
                          marker_color=col, text=[f"{v:.0f}" for v in cent[lc]], textposition="outside", marker_cornerradius=4))
fig2.update_layout(barmode="group", bargap=0.25, bargroupgap=0.08)
fig2.update_yaxes(title="Cluster average")
V.style(fig2, "Four leak profiles: each sets the primary intervention for the countries in it",
        f"k-means on standardised access, retention and quality leaks (k={T['k']}; bootstrap stability ARI median {T['diagnostics'].set_index('k').loc[T['k'], 'stability_ari_median']:.2f}); n={len(S)} countries with all three measures",
        height=460)
fig2.write_image(FIGURES / "T1_typology.png", width=1100, height=460, scale=2)

(ARTIFACTS / "m10_results.json").write_text(json.dumps(R, indent=1, default=lambda o: o.item() if hasattr(o, "item") else (list(o) if isinstance(o, (tuple, np.ndarray)) else str(o))), encoding="utf-8")
print(json.dumps({k: R[k] for k in ["priority", "tiers", "tier_members", "matcher_counts", "impact_priority_countries", "typology_vs_dominant_leak"]}, indent=1, default=str))
print(json.dumps(R["impact_nigeria"], indent=1, default=str))
