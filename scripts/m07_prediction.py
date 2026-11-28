"""Missions 7-9 (light, brief §9.4): can LAYS be predicted from enrolment, spending and context better than a simple
baseline? Information-value frontier across feature sets; complexity dividend across model families.

Design
- Target: latest real LAYS (2020 if not carried forward, else 2018/2017). One row per country, so K-fold over
  countries is leave-countries-out by construction.
- Same sample for every feature set (complete cases on the full set), so set comparisons don't confound sample size.
- EYS and anything derived from LAYS are EXCLUDED (LAYS = EYS x HLO/625: EYS is a near-identity leak).
- Repeated 10-fold CV (20 repeats); preprocessing inside the pipeline; MAE primary, R2 secondary.
- Decision rule (pre-registered here): a model is "clearly better" only if its mean MAE is lower than the best
  simpler alternative by > 0.1 years AND it wins in > 80% of the repeat-level comparisons.
Outputs: artifacts/m07_experiments.csv, artifacts/m07_results.json, models/lays_model.joblib
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import joblib
import numpy as np
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression, RidgeCV
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from learnyield import analysis as A
from learnyield.paths import ARTIFACTS, ROOT

L = A.latest()
X = pd.DataFrame(index=L.index)
X["log_gdp"] = np.log(L.gdp_pc_2018)
X["pri"] = L.pri
X["sec"] = L.sec
X["ter"] = np.log1p(L.ter)
X["no_edu"] = L.no_edu_2020
X["log_spend_pri"] = np.log(L.spend_pri_usd)
X["log_spend_sec"] = np.log(L.spend_sec_usd)
X["pri_gpi"] = L.pri_gpi
X["sec_gpi"] = L.sec_gpi
y = L.lays

FEATURE_SETS = {
    "FS0 none (mean)": [],
    "FS1 income": ["log_gdp"],
    "FS2 + enrolment": ["log_gdp", "pri", "sec", "ter"],
    "FS3 + spending": ["log_gdp", "pri", "sec", "ter", "log_spend_pri", "log_spend_sec"],
    "FS4 + adult education & parity": ["log_gdp", "pri", "sec", "ter", "log_spend_pri", "log_spend_sec", "no_edu", "pri_gpi", "sec_gpi"],
    "FS-E enrolment only (no income)": ["pri", "sec", "ter"],
}
MODELS = {
    "OLS": lambda: make_pipeline(StandardScaler(), LinearRegression()),
    "Ridge": lambda: make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-3, 3, 25))),
    "RandomForest": lambda: RandomForestRegressor(n_estimators=300, min_samples_leaf=3, random_state=0, n_jobs=-1),
    "GradientBoosting": lambda: GradientBoostingRegressor(n_estimators=200, max_depth=2, learning_rate=0.05, subsample=0.8, random_state=0),
}
full = FEATURE_SETS["FS4 + adult education & parity"]
data = pd.concat([X[full], y.rename("lays"), L[["entity", "income"]]], axis=1).dropna(subset=full + ["lays"])
n = len(data)
print("common sample n =", n)
REPEATS = 20

records, preds = [], {}
for fs, cols in FEATURE_SETS.items():
    for mname, mk in (MODELS.items() if cols else [("Mean", lambda: DummyRegressor())]):
        maes, r2s, oof = [], [], np.zeros(n)
        for r in range(REPEATS):
            cv = KFold(10, shuffle=True, random_state=r)
            Xf = data[cols] if cols else np.zeros((n, 1))
            p = cross_val_predict(mk(), Xf, data.lays, cv=cv)
            oof += p / REPEATS
            maes.append(np.mean(np.abs(p - data.lays)))
            r2s.append(1 - np.sum((p - data.lays) ** 2) / np.sum((data.lays - data.lays.mean()) ** 2))
        records.append({"feature_set": fs, "model": mname, "n_features": len(cols), "mae": np.mean(maes), "mae_sd": np.std(maes), "r2": np.mean(r2s), "maes": maes})
        preds[(fs, mname)] = oof
res = pd.DataFrame(records)

# pre-registered "clearly better" rule vs the best simpler alternative
def compare(a, b):
    ra, rb = res.set_index(["feature_set", "model"]).loc[a], res.set_index(["feature_set", "model"]).loc[b]
    gain = rb.mae - ra.mae
    wins = float(np.mean(np.array(ra.maes) < np.array(rb.maes)))
    return {"challenger": " | ".join(a), "reference": " | ".join(b), "mae_gain_years": round(gain, 3), "win_rate": round(wins, 2), "clearly_better": bool(gain > 0.1 and wins > 0.8)}

cmp = [
    compare(("FS1 income", "OLS"), ("FS0 none (mean)", "Mean")),
    compare(("FS2 + enrolment", "OLS"), ("FS1 income", "OLS")),
    compare(("FS3 + spending", "OLS"), ("FS2 + enrolment", "OLS")),
    compare(("FS4 + adult education & parity", "OLS"), ("FS3 + spending", "OLS")),
    compare(("FS4 + adult education & parity", "Ridge"), ("FS2 + enrolment", "OLS")),
    compare(("FS2 + enrolment", "GradientBoosting"), ("FS2 + enrolment", "OLS")),
    compare(("FS2 + enrolment", "RandomForest"), ("FS2 + enrolment", "OLS")),
    compare(("FS4 + adult education & parity", "GradientBoosting"), ("FS2 + enrolment", "OLS")),
    compare(("FS4 + adult education & parity", "RandomForest"), ("FS2 + enrolment", "OLS")),
]
best = res.sort_values("mae").iloc[0]

# Model disagreement / failure: which countries are hardest to predict with the simplest adequate model?
ref = preds[("FS2 + enrolment", "OLS")]
err = pd.DataFrame({"entity": data.entity, "lays": data.lays, "pred": ref, "resid": data.lays - ref, "income": data.income})
dis = np.abs(preds[("FS2 + enrolment", "GradientBoosting")] - ref)
err["model_disagreement"] = dis
hard = err.reindex(err.resid.abs().sort_values(ascending=False).index).head(10)
err_by_income = err.groupby("income").resid.apply(lambda s: s.abs().mean()).round(3).to_dict()

# 80% prediction interval coverage from CV residuals (split-conformal style on OOF residuals)
q80 = float(np.quantile(np.abs(err.resid), 0.8))

# Fit and save the simplest adequate model (for the app's "expected LAYS given enrolment & income" benchmark)
final = MODELS["OLS"]().fit(data[FEATURE_SETS["FS2 + enrolment"]], data.lays)
(ROOT / "models").mkdir(exist_ok=True)
joblib.dump({"model": final, "features": FEATURE_SETS["FS2 + enrolment"], "target": "LAYS (latest real)", "n_train": n,
             "cv_mae": float(res.set_index(["feature_set", "model"]).loc[("FS2 + enrolment", "OLS")].mae), "pi80_halfwidth": q80,
             "note": "Association model for benchmarking only; not causal; trained on 2010+ data, current WB income/GDP 2018."},
            ROOT / "models" / "lays_model.joblib")
coef = dict(zip(FEATURE_SETS["FS2 + enrolment"], final[-1].coef_.round(3)))

out = res.drop(columns="maes")
out.round(4).to_csv(ARTIFACTS / "m07_experiments.csv", index=False)
R = {"n": n, "sample_note": "complete cases on FS4; same sample for all sets", "experiments": out.round(4).to_dict("records"), "comparisons": cmp,
     "best_overall": {"feature_set": best.feature_set, "model": best.model, "mae": round(best.mae, 3)},
     "simplest_adequate": "FS2 + enrolment | OLS", "fs2_ols_standardised_coefs": coef, "pi80_halfwidth_years": round(q80, 3),
     "hardest_countries": hard.round(2).to_dict("index"), "mean_abs_error_by_income": err_by_income}
(ARTIFACTS / "m07_results.json").write_text(json.dumps(R, indent=1, default=float), encoding="utf-8")
print(out.round(3).to_string())
print(pd.DataFrame(cmp).to_string())
print("hardest:", hard[["entity", "lays", "pred", "resid"]].round(2).to_string())
print("by income", err_by_income, "PI80", round(q80, 2), "coefs", coef)
