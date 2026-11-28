"""Mission 5: required analyses A–E (brief §5) + flagship decomposition. Writes figures and artifacts/m05_results.json."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd

from learnyield import analysis as A
from learnyield import viz as V
from learnyield.paths import ARTIFACTS, FIGURES

FIGURES.mkdir(parents=True, exist_ok=True)
L = A.latest()
R, FIGS = {}, {}


def save(name, fig, w=1100):
    fig.write_image(FIGURES / f"{name}.png", width=w, height=fig.layout.height, scale=2)
    FIGS[name] = fig


def rec(key, value):
    R[key] = value


# A. Basic education ---------------------------------------------------------------------
w = A.world_no_education()
save("A1_world_no_edu", V.fig_world_no_edu(w))
rec("A1_world_no_edu", {int(y): round(float(v), 1) for y, v in w.set_index("year").no_edu.loc[[1820, 1900, 1950, 2000, 2010, 2020]].items()})
t = A.top_no_education(L, 15)
save("A2_top_no_edu", V.fig_top_no_edu(t))
ch = L.no_edu_change.dropna()
rec("A2_no_edu", {"top": t.no_edu_2020.round(0).to_dict(), "n": int(len(ch)), "fell": int((ch < 0).sum()), "unchanged": int((ch == 0).sum()), "rose": int((ch > 0).sum()),
                  "median_change_top15": float(t.no_edu_change.median())})

# B. Out-of-school ---------------------------------------------------------------------------
agg = A.oos_aggregates()
save("B3_oos_regions", V.fig_oos_regions(agg))
a19 = agg[agg.year == 2019].set_index("entity").oos
wt = agg[agg.entity == "World"].set_index("year").oos
rec("B3_oos", {"world_2000_m": round(wt.loc[2000] / 1e6, 1), "world_2010_m": round(wt.loc[2010] / 1e6, 1), "world_2019_m": round(wt.loc[2019] / 1e6, 1),
               "ssa_2019_m": round(a19["Sub-Saharan Africa (WB)"] / 1e6, 1), "sa_2019_m": round(a19["South Asia (WB)"] / 1e6, 1),
               "ssa_share_2019": round(a19["Sub-Saharan Africa (WB)"] / a19["World"], 3),
               "regions7_sum_m": round(sum(a19[r] for r in V.REGIONS7) / 1e6, 1)})
tc = A.top_oos(L, 15, "oos")
tr = A.top_oos(L, 15, "oos_rate")
save("B4_top_oos_rate", V.fig_top_oos_rate(tr))
rec("B4_top_oos_count", tc[["entity", "oos_year", "oos", "oos_rate"]].assign(oos=lambda x: (x.oos / 1e6).round(2), oos_rate=lambda x: x.oos_rate.round(3)).to_dict("index"))
rec("B4_top_oos_rate", tr[["entity", "oos_year", "oos_rate"]].assign(oos_rate=lambda x: x.oos_rate.round(3)).to_dict("index"))
sx = A.oos_sex_split(L)
big = L[L.oos_year >= 2015].dropna(subset=["oos"]).nlargest(20, "oos")
save("B5_oos_sex", V.fig_oos_sex(big, sx["n"]))
cw = A.child_weighted_gender(L)
rec("B5_sex", {"n": sx["n"], "girls_majority_countries(>55%)": sx["girls_majority"], "boys_majority_countries(<45%)": sx["boys_majority"],
               "world_2019_girls_m": round(float(agg[(agg.entity == "World") & (agg.year == 2019)].oos_f.iloc[0]) / 1e6, 1),
               "world_2019_boys_m": round(float(agg[(agg.entity == "World") & (agg.year == 2019)].oos_m.iloc[0]) / 1e6, 1),
               "ssa_2019_girls_m": round(float(agg[(agg.entity == "Sub-Saharan Africa (WB)") & (agg.year == 2019)].oos_f.iloc[0]) / 1e6, 1),
               "ssa_2019_boys_m": round(float(agg[(agg.entity == "Sub-Saharan Africa (WB)") & (agg.year == 2019)].oos_m.iloc[0]) / 1e6, 1),
               "sa_2019_girls_m": round(float(agg[(agg.entity == "South Asia (WB)") & (agg.year == 2019)].oos_f.iloc[0]) / 1e6, 1),
               "sa_2019_boys_m": round(float(agg[(agg.entity == "South Asia (WB)") & (agg.year == 2019)].oos_m.iloc[0]) / 1e6, 1),
               "girls_majority_top": sx["girls_table"].entity.tolist(), "countries_2015plus": cw})

# C. Retention --------------------------------------------------------------------------------
rl = A.retention_leaks(L)
save("C6_dropoff_scatter", V.fig_dropoff_scatter(L))
d = L.dropoff.dropna()
fd = L[["dropoff_f", "dropoff_m"]].dropna()
rec("C6_dropoff", {"n": int(len(d)), "median": round(float(d.median()), 1), "p75": round(float(d.quantile(0.75)), 1),
                   "girls_larger_dropoff": int((fd.dropoff_f > fd.dropoff_m + 2).sum()), "boys_larger_dropoff": int((fd.dropoff_m > fd.dropoff_f + 2).sum())})
rec("C7_retention_leaks", {"n": int(len(rl)), "countries": rl[["entity", "dropoff_year", "pri_pair", "sec_pair", "dropoff"]].round(1).to_dict("index")})

# D. Learning -----------------------------------------------------------------------------------
g = A.lays_by_income(L)
rec("D8_lays_income", g.round(2).to_dict("index"))
c = A.lays_change_17_20(L)
save("D8_lays_change", V.fig_lays_change(c))
rec("D8_lays_change_17_20", {"n": int(len(c)), "median": round(float(c.change.median()), 3), "share_improved": round(float((c.change > 0).mean()), 3),
                             "by_income_median": c.groupby("income").change.median().round(3).to_dict()})
D = A.decomposition(L)
rec("D9_lost_years", {"n": int(len(D)), "median_quality_leak": round(float(D.quality.median()), 2), "median_share": round(float((D.quality / (D.quality + D.learn)).median()), 3),
                      "nga": D.loc["NGA", ["learn", "quality", "enrol"]].round(2).to_dict()})

# Flagship ---------------------------------------------------------------------------------------------
gi = A.decomposition_by_income(D)
save("F1_decomp_income", V.fig_decomp_income(gi))
boot = A.bootstrap_weighted(D)
rec("F_flagship", {"world_weighted": A.weighted(D).round(3).to_dict(), "bootstrap_95ci": boot.round(3).to_dict("records"),
                   "dominant_counts": D.dominant_leak.value_counts().to_dict(), "by_income": gi.round(3).to_dict("index")})
save("F2_leak_map", V.fig_leak_map(L), w=1200)
pop20 = D.dropna(subset=["pop_school_w"]).nlargest(20, "pop_school_w").sort_values("learnyield")
save("F3_decomp_largest", V.fig_decomp_countries(pop20, "Among the 20 largest school-age populations, the leak looks completely different from country to country",
                                                  "The 14 possible school years (ages 4–17), HCI 2020 wave, sorted by years that become learning. These 20 countries hold "
                                                  f"{pop20.pop_school_w.sum() / D.pop_school_w.sum():.0%} of school-age children in the 169 weighted countries"))
peers = ["NGA", "ETH", "NER", "TCD", "CIV", "GHA", "PAK"]
pe = D.loc[peers].sort_values("learn", ascending=False)
save("N1_nigeria_peers", V.fig_decomp_countries(pe, "Nigeria loses years to both leaks: 5.2 to low learning and 3.8 to non-enrolment (2018 data; the split is sensitive to HCI vintage)",
                                                 "The 14 possible school years, HCI 2020 wave. Nigeria: 2018 values carried forward; with its 2017 HCI enrolment estimate, non-enrolment would be the larger leak", height=420))
rec("N1_peers", pe[["learn", "quality", "enrol", "dominant_leak"]].round(2).to_dict("index"))

# E. Gender parity -------------------------------------------------------------------------------
p = A.parity_summary(L)
save("E10_parity", V.fig_parity(p))
rec("E10_parity", p.round(3).to_dict("records"))
gl = L[(L.pri_gpi < 0.97)].sort_values("pri_gpi")[["entity", "pri_gpi", "pri_year", "region"]].head(10)
rec("E10_girls_lag_primary_worst", gl.round(3).to_dict("index"))

ARTIFACTS.mkdir(exist_ok=True)
(ARTIFACTS / "m05_results.json").write_text(json.dumps(R, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o)), encoding="utf-8")
print("figures:", sorted(FIGS))
print(json.dumps({k: R[k] for k in ["B3_oos", "B5_sex", "C6_dropoff", "D8_lays_change_17_20", "D9_lost_years", "N1_peers", "A2_no_edu"]}, indent=1, default=str))
