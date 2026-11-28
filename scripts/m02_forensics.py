"""Mission 2: forensic data-quality audit. Prints findings and writes artifacts/forensics.json."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd

from learnyield.data import countries, load_all
from learnyield.external import load as wb
from learnyield.paths import ARTIFACTS

d = load_all()
F = {}


def show(k, v):
    F[k] = v
    print(f"\n## {k}\n{v if not isinstance(v, (dict, list)) else json.dumps(v, indent=1, default=str)}")


# 1. OOS counts vs school-age population ---------------------------------------
oos = countries(d["oos"]).dropna(subset=["oos_m", "oos_f"])
oos["oos"] = oos.oos_m + oos.oos_f
pop = wb("SP.PRM.TOTL.IN")[["code", "year", "value"]].rename(columns={"value": "pop_pri"}).merge(
    wb("SP.SEC.TOTL.IN")[["code", "year", "value"]].rename(columns={"value": "pop_sec"}), on=["code", "year"])
pop["pop_school"] = pop.pop_pri + pop.pop_sec
o = oos.merge(pop, on=["code", "year"], how="left")
o["rate"] = o.oos / o.pop_school
show("oos_rate_join", {"oos_country_rows": len(oos), "with_pop": int(o.pop_school.notna().sum()),
                        "rate_gt_1": int((o.rate > 1).sum()), "rate_max": round(float(o.rate.max()), 3),
                        "rate_median": round(float(o.rate.median()), 3)})
show("oos_rate_gt_0.6_from2010", o[(o.rate > 0.5) & (o.year >= 2010)][["code", "year", "oos", "pop_school", "rate"]].round(3).to_dict("records"))

# year-to-year jumps (within a country, consecutive available years)
o = o.sort_values(["code", "year"])
o["prev"] = o.groupby("code").oos.shift()
o["gap"] = o.year - o.groupby("code").year.shift()
o["jump"] = o.oos / o.prev
jumps = o[(o.gap <= 2) & ((o.jump > 2) | (o.jump < 0.5)) & (o.prev > 50000)]
show("oos_jumps_x2_consecutive", {"n": len(jumps), "examples": jumps[["code", "year", "prev", "oos", "jump"]].head(12).round(2).to_dict("records")})
latest = o.sort_values("year").groupby("code").tail(1)
show("oos_latest_year_distribution", latest.year.value_counts().sort_index().to_dict())

# girls' share of out-of-school
latest = latest.assign(girls_share=latest.oos_f / latest.oos)
show("oos_girls_share_latest", latest.girls_share.describe().round(3).to_dict())

# 2. LAYS: carry-forward, supplied vs HCI, EYS ---------------------------------
lays = countries(d["lays"]).pivot(index="code", columns="year", values="lays")
hl = wb("HD.HCI.LAYS").pivot(index="code", columns="year", values="value")
he = wb("HD.HCI.EYRS").pivot(index="code", columns="year", values="value")
cmp = {}
for y in [2010, 2017, 2018, 2020]:
    j = pd.concat([lays[y], hl.get(y)], axis=1, keys=["owid", "hci"]).dropna()
    cmp[y] = {"n": len(j), "max_abs_diff": round(float((j.owid - j.hci).abs().max()), 4)}
show("lays_owid_vs_hci", cmp)
cf_l = set(lays.index[lays[2020] == lays[2018]])
cf_e = set(he.index[(he[2020] == he[2018])]) if 2020 in he and 2018 in he else set()
show("eys_carried_forward_2020", {"n": len(cf_e), "same_as_lays_cf": len(cf_e & cf_l), "lays_cf_only": sorted(cf_l - cf_e), "eys_cf_only": sorted(cf_e - cf_l)})
show("eys_years", {int(y): int(he[y].notna().sum()) for y in he.columns})
lost = (he - lays).stack().rename("lost").reset_index()
show("lost_years_negative", int((lost.lost < 0).sum()))
real17 = lays[[2017, 2018]].dropna()
show("lays_change_2017_2018_real", {"n": len(real17), "mean": round(float((real17[2018] - real17[2017]).mean()), 3),
                                   "abs_gt_1": int(((real17[2018] - real17[2017]).abs() > 1).sum())})
# NGA 2017->2018 jump
show("nga_lays", lays.loc["NGA"].to_dict())

# 3. Enrolment ---------------------------------------------------------------
en = countries(d["enrol"])
e00 = en[en.year >= 2000]
for lvl in ["pri", "sec"]:
    f, m = e00[f"{lvl}_f"], e00[f"{lvl}_m"]
    show(f"{lvl}_ner_quality", {"rows": int(f.notna().sum()), "eq_100": int(((f == 100) | (m == 100)).sum()),
                                "zeros": int(((f == 0) | (m == 0)).sum()), "max": float(np.nanmax([f.max(), m.max()]))})
ter = e00[["ter_f", "ter_m"]]
show("tertiary_gt_100", int((ter > 100).any(axis=1).sum()))
pre50 = en[en.year < 1950]
show("pre1950_zero_share", round(float((pre50[["pri_f", "pri_m"]] == 0).any(axis=1).mean()), 3))
# drop-off: same-year pri and sec
both = e00.dropna(subset=["pri_f", "pri_m", "sec_f", "sec_m"])
both = both.assign(pri=(both.pri_f + both.pri_m) / 2, sec=(both.sec_f + both.sec_m) / 2)
both["dropoff"] = both.pri - both.sec
lb = both.sort_values("year").groupby("code").tail(1)
show("dropoff_latest_same_year", {"n_countries": len(lb), "n_from_2010": int((lb.year >= 2010).sum()),
                                  "negative_drop": int((lb.dropoff < 0).sum()), "desc": lb.dropoff.describe().round(1).to_dict()})
show("dropoff_negative_examples", lb[lb.dropoff < -2][["code", "year", "pri", "sec", "dropoff"]].round(1).to_dict("records"))
# simple-average of sexes vs proper weighting: note
# latest-year mismatch between pri and sec
lp = en.dropna(subset=["pri_f"]).groupby("code").year.max()
ls = en.dropna(subset=["sec_f"]).groupby("code").year.max()
mm = pd.concat([lp, ls], axis=1, keys=["pri", "sec"]).dropna()
show("pri_sec_latest_year_mismatch", {"n": len(mm), "same_year": int((mm.pri == mm.sec).sum()), "gap_gt_3y": int(((mm.pri - mm.sec).abs() > 3).sum())})

# 4. Basic education -----------------------------------------------------------
ba = d["basic"]
w = ba[ba.code == "OWID_WRL"].set_index("year").no_edu
show("world_no_edu_series", w.loc[[1820, 1900, 1950, 1980, 2000, 2010, 2015, 2020]].to_dict() if 1820 in w.index else w.to_dict())
bc = countries(ba)
show("basic_sum_100", int(((bc.no_edu + bc.some_edu - 100).abs() > 0.5).sum()))
show("basic_integer_valued", float((bc.no_edu % 1 == 0).mean()))
bp = bc.pivot(index="code", columns="year", values="no_edu")
ch = bp[2020] - bp[2015]
show("no_edu_change_2015_2020", {"n": int(ch.notna().sum()), "increase": int((ch > 0).sum()), "zero": int((ch == 0).sum()), "decrease": int((ch < 0).sum()),
                                 "largest_increase": ch.sort_values().tail(5).to_dict()})
ssa = ba[ba.entity.str.contains("Sub-Sahara", na=False)].set_index("year").no_edu
show("ssa_no_edu_2000_2010", ssa.loc[[y for y in [1990, 2000, 2010, 2015, 2020] if y in ssa.index]].to_dict())

# 5. Spending ------------------------------------------------------------------
sp = wb("SE.XPD.PRIM.PC.ZS")
spl = sp.sort_values("year").groupby("code").tail(1)
show("spend_pri_latest", {"n": len(spl), "from_2010": int((spl.year >= 2010).sum()), "desc": spl.value.describe().round(1).to_dict(),
                          "gt_60pct": spl[spl.value > 60][["code", "year", "value"]].round(1).to_dict("records")})
show("nga_spend", {k: wb(k).query("code=='NGA'")[["year", "value"]].tail(3).to_dict("records") for k in ["SE.XPD.PRIM.PC.ZS", "SE.XPD.SECO.PC.ZS"]})

# 6. Coverage bias: who is missing from the full profile? -----------------------
cov = pd.read_csv(ARTIFACTS.parent / "data" / "metadata" / "coverage_by_country.csv", index_col="code")
full = (cov.oos_latest >= 2010) & cov.lays_2020.notna() & (cov.sec_latest >= 2010) & (cov.pri_latest >= 2010) & cov.no_edu_2020.notna()
x = cov.assign(full=full, lays_real=cov.lays_2018.fillna(cov.lays_2017))
grp = x.groupby("full").agg(n=("entity", "size"), lays_mean=("lays_real", "mean"), no_edu_mean=("no_edu_2020", "mean"))
show("coverage_bias_full_profile", grp.round(2).reset_index().to_dict("records"))
miss_oos = x[x.oos_latest.isna() & x.lays_real.notna()]
show("no_oos_data_but_has_lays", {"n": len(miss_oos), "lays_mean": round(float(miss_oos.lays_real.mean()), 2),
                                   "lowest_lays": miss_oos.nsmallest(10, "lays_real")[["entity", "lays_real", "no_edu_2020"]].round(2).to_dict("records")})
# OOS data recency vs development
x["oos_stale"] = x.oos_latest < 2015
show("oos_recency_vs_lays", x.dropna(subset=["oos_latest"]).groupby("oos_stale").lays_real.agg(["size", "mean"]).round(2).reset_index().to_dict("records"))

ARTIFACTS.mkdir(exist_ok=True)
(ARTIFACTS / "forensics.json").write_text(json.dumps(F, indent=1, default=str), encoding="utf-8")

# 7. Visibility: how much of the aggregate is backed by recent country-level figures? ----------
meta = pd.read_csv(ARTIFACTS.parent / "data" / "external" / "wb_countries.csv")
allo = d["oos"].dropna(subset=["oos_m", "oos_f"]).assign(oos=lambda x: x.oos_m + x.oos_f)
LEGACY_SOUTH_ASIA = {"AFG", "BGD", "BTN", "IND", "LKA", "MDV", "NPL", "PAK"}
vis = {}
for cutoff in (2015, 2010):
    lt = countries(allo)[lambda x: x.year >= cutoff].sort_values("year").groupby("code").tail(1).merge(meta[["code", "region"]], on="code", how="left")
    world = float(allo[(allo.code == "OWID_WRL") & (allo.year == 2019)].oos.iloc[0])
    row = {"world_2019_m": round(world / 1e6, 1), "countries_with_data": len(lt), "sum_latest_m": round(lt.oos.sum() / 1e6, 1),
           "visible_share": round(lt.oos.sum() / world, 3)}
    for wbreg, reg in [("Sub-Saharan Africa (WB)", "Sub-Saharan Africa"), ("South Asia (WB)", "South Asia")]:
        agg_v = float(allo[(allo.entity == wbreg) & (allo.year == 2019)].oos.iloc[0])
        # The supplied "South Asia (WB)" aggregate uses the pre-2024 WB definition (incl. AFG, PAK); WB metadata now files
        # AFG/PAK under "Middle East, North Africa, Afghanistan & Pakistan". Use the legacy 8-country list for South Asia.
        members = LEGACY_SOUTH_ASIA if reg == "South Asia" else set(meta[meta.region == reg].code)
        sub = lt[lt.code.isin(members)]
        row[reg] = {"aggregate_2019_m": round(agg_v / 1e6, 1), "countries_with_data": len(sub), "sum_latest_m": round(sub.oos.sum() / 1e6, 1),
                    "visible_share": round(sub.oos.sum() / agg_v, 3), "missing": sorted(members - set(sub.code))}
    vis[f"latest_from_{cutoff}"] = row
show("oos_visibility", vis)
(ARTIFACTS / "forensics.json").write_text(json.dumps(F, indent=1, default=str), encoding="utf-8")
