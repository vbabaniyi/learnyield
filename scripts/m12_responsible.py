"""Mission 12: fragility and responsible-AI checks for the priority index. Writes artifacts/m12_results.json."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd

from learnyield import analysis as A
from learnyield import decision as Dc
from learnyield.paths import ARTIFACTS

L = A.latest()
R = {}
C = Dc.index_components(L)
base = Dc.priority_index(C)

# 1. Who is excluded from the index (no HCI 2020 or no weight)? Do they look needy on other evidence?
excl = L.drop(index=C.index)
excl = excl[~excl.index.str.startswith("OWID_W")]
needy = excl[(excl.oos_rate > 0.3) | (excl.no_edu_2020 > 30) | (excl.pri < 70)]
R["excluded"] = {"n": int(len(excl)), "needy_on_other_evidence": needy[["entity", "oos_rate", "oos_year", "no_edu_2020", "pri"]].round(2).reset_index().to_dict("records")}

# 2. Missing-component handling: neutral (0.5) vs worst-case (1.0) vs best-case (0.0) percentile
def with_fill(fill):
    P = C.copy()
    for k in Dc.COMPONENTS:
        P[f"pct_{k}"] = P[k].rank(pct=True).fillna(fill)
    w = Dc.DEFAULT_WEIGHTS
    P["score"] = sum(w[k] * P[f"pct_{k}"] for k in Dc.COMPONENTS) * 100
    return P.score.rank(ascending=False, method="min")

r_neu, r_worst, r_best = base["rank"], with_fill(1.0), with_fill(0.0)
miss = C.index[~C.has_trend | ~C.has_gender]
mv = pd.DataFrame({"entity": C.entity, "neutral": r_neu, "worst": r_worst, "best": r_best}).loc[miss]
top_change = mv[(mv[["neutral", "worst", "best"]].min(axis=1) <= 20)]
R["missing_fill_bounds"] = {"n_with_missing": int(len(miss)), "top20_affected": top_change.round(0).reset_index().to_dict("records"),
                            "top20_set_neutral_vs_worst_overlap": int(len(set(r_neu[r_neu <= 20].index) & set(r_worst[r_worst <= 20].index))),
                            "top20_set_neutral_vs_best_overlap": int(len(set(r_neu[r_neu <= 20].index) & set(r_best[r_best <= 20].index)))}

# 3. Drop-one-component fragility
drop = {}
for k in Dc.COMPONENTS:
    w = {c: (0 if c == k else v) for c, v in Dc.DEFAULT_WEIGHTS.items()}
    P = Dc.priority_index(C, w)
    drop[k] = int(len(set(P.head(20).index) & set(base.head(20).index)))
R["drop_one_component_top20_overlap"] = drop

# 4. Scale vs severity: does the index just reward population size?
corr = np.corrcoef(np.log(C.lost_learning_years_total), base.reindex(C.index).score)[0, 1]
sev_only = Dc.priority_index(C, {"lost_learning_years_total": 0, "yield_gap": 1, "gender_gap": 0, "stagnation": 0})
R["scale_vs_severity"] = {"corr_log_scale_score": round(float(corr), 3),
                          "top20_overlap_severity_only": int(len(set(sev_only.head(20).index) & set(base.head(20).index))),
                          "small_countries_in_top20_severity_only": sev_only.head(20).query("lost_learning_years_total < lost_learning_years_total.median()").entity.tolist()}

# 5. Gender framing check: the index uses |1-GPI| so gaps against boys count equally
g = C.dropna(subset=["gender_gap"])
x = L.loc[g.index]
R["gender_symmetry"] = {"top20_with_girls_gap": int(((x.pri_gpi < 0.97) | (x.sec_gpi < 0.97)).loc[base.head(20).index.intersection(g.index)].sum()),
                        "top20_with_boys_gap": int(((x.pri_gpi > 1.03) | (x.sec_gpi > 1.03)).loc[base.head(20).index.intersection(g.index)].sum())}
(ARTIFACTS / "m12_results.json").write_text(json.dumps(R, indent=1, default=float), encoding="utf-8")
print(json.dumps(R, indent=1, default=float))
