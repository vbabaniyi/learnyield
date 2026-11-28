"""Mission 6: statistical confirmation and robustness of Mission 5 findings.

Writes artifacts/m06_results.json and artifacts/m06_robustness.csv.
Headline claims tested:
  H1  child-weighted quality leak > enrolment leak (World)
  H2  enrolment leak dominates in low-income countries; quality dominates in upper-middle/high income
  H3  LAYS did not improve 2017 -> 2020 (median change ~0)
  H4  girls lagging at primary fell since 2000
  H5  boys' primary->secondary drop-off exceeds girls'
  H6  spending per student adds predictive information on LAYS beyond GDP per capita (expected: inconclusive)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, RepeatedKFold, cross_val_score
from statsmodels.stats.contingency_tables import mcnemar
from statsmodels.stats.multitest import multipletests

from learnyield import analysis as A
from learnyield.external import load as wb
from learnyield.paths import ARTIFACTS

RNG = np.random.default_rng(42)
L = A.latest()
D = A.decomposition(L)
R = {}
rows = []

# ---------------------------------------------------------------------------------------------
# H1/H2 robustness grid: one analytical choice changed at a time
eys = wb("HD.HCI.EYRS").pivot_table(index="code", columns="year", values="value")
lays_w = wb("HD.HCI.LAYS").pivot_table(index="code", columns="year", values="value")
eys_cf = (eys[2020] == eys[2018]).reindex(D.index).fillna(False)
pre = wb("SE.PRE.ENRR").query("year >= 2010 and year <= 2020").sort_values("year").groupby("code").value.last()
# HCI approximates enrolment at ages 4-5 by the pre-primary rate: expected pre-primary years ~ 2 * min(GER,100)/100
pre_years = (2 * pre.clip(upper=100) / 100).reindex(D.index)


def summarise(df, label, quality="quality", enrol="enrol", weight=True):
    d = df.dropna(subset=[quality, enrol] + (["pop_school_w"] if weight else []))
    w = d.pop_school_w if weight else pd.Series(1.0, index=d.index)
    q, e = np.average(d[quality], weights=w), np.average(d[enrol], weights=w)
    boot = []
    idx = np.arange(len(d))
    for _ in range(1000):
        s = RNG.choice(idx, len(idx))
        boot.append(np.average(d[quality].values[s], weights=w.values[s]) - np.average(d[enrol].values[s], weights=w.values[s]))
    lo, hi = np.percentile(boot, [2.5, 97.5])
    inc = d.assign(dom=np.where(d[quality] > d[enrol], "Quality", "Enrolment")).groupby("income").dom.apply(lambda s: (s == "Enrolment").mean())
    rows.append({"variant": label, "n": len(d), "quality": round(q, 2), "enrol": round(e, 2), "diff": round(q - e, 2), "ci_lo": round(lo, 2), "ci_hi": round(hi, 2),
                 "H1_holds": bool(lo > 0), "low_income_enrol_dominant": round(float(inc.get("Low income", np.nan)), 2),
                 "lower_mid_enrol_dominant": round(float(inc.get("Lower middle income", np.nan)), 2),
                 "upper_mid_enrol_dominant": round(float(inc.get("Upper middle income", np.nan)), 2),
                 "high_enrol_dominant": round(float(inc.get("High income", np.nan)), 2)})


summarise(D, "Baseline (HCI 2020, child-weighted)")
summarise(D, "Unweighted (each country counts once)", weight=False)
summarise(D.drop(index=["IND", "CHN"], errors="ignore"), "Excluding India and China")
summarise(D[~eys_cf], "Excluding the 80 countries with EYS 2020 = 2018")
summarise(D[~D.lays_carried_forward], "Excluding the 20 LAYS carry-forwards")
# 2018 wave instead of 2020
D18 = D.copy()
D18["quality"] = (eys[2018] - lays_w[2018]).reindex(D.index)
D18["enrol"] = (14 - eys[2018]).reindex(D.index)
summarise(D18, "HCI 2018 wave instead of 2020")
# pre-primary: remove the estimated ages-4-5 shortfall from the enrolment leak (HCI approximation)
Dp = D.copy()
Dp["enrol"] = (D.enrol - (2 - pre_years)).clip(lower=0)
summarise(Dp, "Ages 6-17 only (pre-primary shortfall removed, SE.PRE.ENRR)")
# extreme bound: remove the full 2 pre-primary years from the enrolment leak
Db = D.copy()
Db["enrol"] = (D.enrol - 2).clip(lower=0)
summarise(Db, "Extreme bound: enrolment leak minus 2 years")
# extreme against the thesis: put all pre-primary back AND scale quality leak down 20% (HLO measurement error)
De = D.copy()
De["quality"] = D.quality * 0.8
summarise(De, "Quality leak scaled down 20% (HLO error stress)")
rob = pd.DataFrame(rows)
rob.to_csv(ARTIFACTS / "m06_robustness.csv", index=False)
R["H1_H2_robustness"] = rob.to_dict("records")
print(rob.to_string())

# Benchmark sensitivity (critic m12 C1): 625 = TIMSS advanced benchmark used by HCI
bench = []
for b in (625, 575, 550, 500):
    Db_ = A.decomposition_at_benchmark(D, b)
    d_ = Db_.dropna(subset=["pop_school_w"])
    q_, e_ = np.average(d_.quality, weights=d_.pop_school_w), np.average(d_.enrol, weights=d_.pop_school_w)
    thr, acc = A.eys_threshold(Db_)
    inc = Db_.groupby("income").dominant_leak.apply(lambda s: (s == "Enrolment").mean())
    bench.append({"benchmark": b, "low_learning_years": round(q_, 2), "not_enrolled_years": round(e_, 2), "ratio": round(q_ / e_, 2),
                  "quality_dominant": int((Db_.dominant_leak == "Quality").sum()), "n": int(len(Db_)),
                  "eys_threshold": round(thr, 2), "threshold_accuracy": round(acc, 3),
                  "low_income_enrol_dominant": round(float(inc.get("Low income")), 2), "lower_mid_enrol_dominant": round(float(inc.get("Lower middle income")), 2),
                  "upper_mid_enrol_dominant": round(float(inc.get("Upper middle income")), 2), "high_enrol_dominant": round(float(inc.get("High income")), 2)})
R["benchmark_sensitivity"] = bench
print(pd.DataFrame(bench).to_string())

# break-even: how much would the quality leak have to be overstated for H1 to fail?
w = D.dropna(subset=["pop_school_w"])
q = np.average(w.quality, weights=w.pop_school_w)
e = np.average(w.enrol, weights=w.pop_school_w)
R["H1_breakeven_quality_overstatement"] = round(1 - e / q, 3)
print("H1 fails only if the quality leak is overstated by more than", R["H1_breakeven_quality_overstatement"])

# ---------------------------------------------------------------------------------------------
# H3 LAYS change 2017 -> 2020 (real values only)
c = A.lays_change_17_20(L).change
wil = stats.wilcoxon(c)
bmed = [np.median(RNG.choice(c.values, len(c))) for _ in range(5000)]
R["H3_lays_change"] = {"n": int(len(c)), "median": round(float(c.median()), 3), "median_ci": [round(float(x), 3) for x in np.percentile(bmed, [2.5, 97.5])],
                       "share_improved": round(float((c > 0).mean()), 3), "wilcoxon_p": float(wil.pvalue), "mean": round(float(c.mean()), 3),
                       "abs_change_gt_0.5": int((c.abs() > 0.5).sum())}
c18 = A.lays_change(L)  # 2017->2018 as sensitivity (n=157)
R["H3_sensitivity_2017_2018"] = {"n": int(len(c18)), "median": round(float(c18.median()), 3), "wilcoxon_p": float(stats.wilcoxon(c18).pvalue)}

# ---------------------------------------------------------------------------------------------
# H4 girls lagging at primary: 2000-04 vs latest, same countries (McNemar)
g = L[["pri_gpi_2000", "pri_gpi"]].dropna()
a0, a1 = g.pri_gpi_2000 < 0.97, g.pri_gpi < 0.97
tab = pd.crosstab(a0, a1).reindex(index=[False, True], columns=[False, True], fill_value=0)
mc = mcnemar(tab.values, exact=True)
R["H4_girls_lag_primary"] = {"n": int(len(g)), "then": int(a0.sum()), "now": int(a1.sum()), "improved": int((a0 & ~a1).sum()), "worsened": int((~a0 & a1).sum()),
                             "mcnemar_p": float(mc.pvalue), "median_gpi_then": round(float(g.pri_gpi_2000.median()), 3), "median_gpi_now": round(float(g.pri_gpi.median()), 3)}

# ---------------------------------------------------------------------------------------------
# H5 drop-off by sex (paired)
f = L[["dropoff_f", "dropoff_m"]].dropna()
dd = f.dropoff_m - f.dropoff_f
R["H5_dropoff_sex"] = {"n": int(len(f)), "median_boys_minus_girls": round(float(dd.median()), 2), "wilcoxon_p": float(stats.wilcoxon(dd).pvalue),
                       "boys_larger": int((dd > 0).sum()), "girls_larger": int((dd < 0).sum())}

# ---------------------------------------------------------------------------------------------
# H6 spending vs GDP: out-of-sample information value (association only)
gdp = wb("NY.GDP.PCAP.CD")[["code", "year", "value"]].rename(columns={"value": "gdp"})
sp = wb("SE.XPD.PRIM.PC.ZS")[["code", "year", "value"]].rename(columns={"value": "sp"}).merge(gdp, on=["code", "year"])
sp = sp[sp.year.between(2014, 2018)].sort_values("year").groupby("code").last()   # spending and GDP of the same year
X = pd.DataFrame({"lays": L.lays, "log_gdp": np.log(sp.gdp), "log_spend": np.log(sp.sp / 100 * sp.gdp)}).dropna()
cv = RepeatedKFold(n_splits=10, n_repeats=20, random_state=1)
m1 = -cross_val_score(LinearRegression(), X[["log_gdp"]], X.lays, cv=cv, scoring="neg_mean_absolute_error")
m2 = -cross_val_score(LinearRegression(), X[["log_gdp", "log_spend"]], X.lays, cv=cv, scoring="neg_mean_absolute_error")
m0 = -cross_val_score(LinearRegression(), np.zeros((len(X), 1)), X.lays, cv=cv, scoring="neg_mean_absolute_error")
ols = sm.OLS(X.lays, sm.add_constant(X[["log_gdp", "log_spend"]])).fit(cov_type="HC3")
ci = ols.conf_int().loc["log_spend"].tolist()
R["H6_spending_information"] = {"n": int(len(X)), "years": "spending and GDP 2014-2018 (same year); LAYS latest real",
                                "cv_mae_mean_only": round(float(m0.mean()), 3), "cv_mae_gdp": round(float(m1.mean()), 3), "cv_mae_gdp_spend": round(float(m2.mean()), 3),
                                "cv_mae_gain_from_spend": round(float(m1.mean() - m2.mean()), 3),
                                "share_folds_spend_better": round(float((m2 < m1).mean()), 3),
                                "coef_log_spend": round(float(ols.params["log_spend"]), 3), "coef_ci95": [round(x, 3) for x in ci], "p": float(ols.pvalues["log_spend"]),
                                "corr_log_gdp_log_spend": round(float(X.log_gdp.corr(X.log_spend)), 3)}

# ---------------------------------------------------------------------------------------------
# Multiple testing (Holm) across confirmatory p-values
pv = {"H3_wilcoxon": R["H3_lays_change"]["wilcoxon_p"], "H4_mcnemar": R["H4_girls_lag_primary"]["mcnemar_p"],
      "H5_wilcoxon": R["H5_dropoff_sex"]["wilcoxon_p"], "H6_spend_coef": R["H6_spending_information"]["p"]}
rej, padj, _, _ = multipletests(list(pv.values()), method="holm")
R["holm"] = {k: {"p": float(p), "p_holm": float(pa), "reject_at_0.05": bool(r)} for (k, p), pa, r in zip(pv.items(), padj, rej)}

(ARTIFACTS / "m06_results.json").write_text(json.dumps(R, indent=1, default=float), encoding="utf-8")
print(json.dumps({k: v for k, v in R.items() if k != "H1_H2_robustness"}, indent=1, default=float))
