"""Mission 4: harmonise supplied and external data into analysis tables.

Outputs (data/processed/):
- country_latest.parquet/.csv: one row per ISO3 country, latest eligible value of every measure, with its year
- oos_panel.parquet: country-year out-of-school counts and rates
- enrol_panel.parquet: country-year enrolment, drop-off and parity, 2000 on

Every transformation is listed in reports/transformation_ledger.md.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .data import countries, load_all
from .external import fetch_country_meta, load as wb
from .paths import EXTERNAL, PROCESSED

RECENT = 2010          # recency cut-off for "latest value" (brief section 4)
VISIBLE = 2015         # a country's OOS figure counts as "current" from this year on
LEGACY_SOUTH_ASIA = {"AFG", "BGD", "BTN", "IND", "LKA", "MDV", "NPL", "PAK"}


def _latest(df: pd.DataFrame, cols: list[str], min_year: int | None = None) -> pd.DataFrame:
    x = df.dropna(subset=cols)
    if min_year is not None:
        x = x[x.year >= min_year]
    return x.sort_values("year").groupby("code").tail(1).set_index("code")


def wb_wide(code: str) -> pd.DataFrame:
    return wb(code).pivot_table(index="code", columns="year", values="value")


def school_age_pop() -> pd.DataFrame:
    p = wb("SP.PRM.TOTL.IN")[["code", "year", "value"]].rename(columns={"value": "pop_pri"})
    s = wb("SP.SEC.TOTL.IN")[["code", "year", "value"]].rename(columns={"value": "pop_sec"})
    pop = p.merge(s, on=["code", "year"], how="inner")
    pop["pop_school"] = pop.pop_pri + pop.pop_sec
    return pop


def oos_panel(d) -> pd.DataFrame:
    o = countries(d["oos"]).dropna(subset=["oos_m", "oos_f"]).copy()
    o["oos"] = o.oos_m + o.oos_f
    o["girls_share_oos"] = o.oos_f / o.oos
    o = o.merge(school_age_pop(), on=["code", "year"], how="left")
    o["oos_rate"] = o.oos / o.pop_school
    return o[["code", "year", "oos_m", "oos_f", "oos", "girls_share_oos", "pop_school", "oos_rate"]]


def enrol_panel(d) -> pd.DataFrame:
    e = countries(d["enrol"])
    e = e[e.year >= 2000].copy()
    for lvl in ("pri", "sec", "ter"):
        e[f"{lvl}"] = (e[f"{lvl}_f"] + e[f"{lvl}_m"]) / 2   # unweighted mean of sexes (no sex-specific population)
        e[f"{lvl}_gpi"] = e[f"{lvl}_f"] / e[f"{lvl}_m"]
    e["dropoff"] = e.pri - e.sec                          # same-year pair only (NaN otherwise)
    e["dropoff_f"] = e.pri_f - e.sec_f
    e["dropoff_m"] = e.pri_m - e.sec_m
    return e.drop(columns=["entity", "unit"])


def build_latest(d=None) -> pd.DataFrame:
    d = d or load_all()
    meta = fetch_country_meta().set_index("code")
    names = pd.concat([countries(v)[["code", "entity"]] for v in d.values()]).drop_duplicates("code").set_index("code").entity
    out = pd.DataFrame(index=pd.Index(sorted(names.index), name="code"))
    out["entity"] = names
    out = out.join(meta[["region", "income"]])
    out["south_asia_legacy"] = out.index.isin(LEGACY_SOUTH_ASIA)

    # --- out-of-school (latest, any year; flags for recency) ---------------------------------
    op = oos_panel(d)
    lo = _latest(op, ["oos"])
    out = out.join(lo[["year", "oos_m", "oos_f", "oos", "girls_share_oos", "oos_rate"]].rename(columns={"year": "oos_year"}))
    out["oos_visible"] = out.oos_year >= VISIBLE
    out["oos_recent"] = out.oos_year >= RECENT

    # --- enrolment: separate latest per level, and the latest same-year pri/sec pair ----------
    ep = enrol_panel(d)
    for lvl in ("pri", "sec", "ter"):
        t = _latest(ep, [f"{lvl}_f", f"{lvl}_m"], RECENT)
        out = out.join(t[[f"{lvl}_f", f"{lvl}_m", lvl, f"{lvl}_gpi", "year"]].rename(columns={"year": f"{lvl}_year"}))
        base = ep.dropna(subset=[f"{lvl}_f", f"{lvl}_m"])
        base = base[base.year.between(2000, 2004)].sort_values("year").groupby("code").head(1).set_index("code")
        out[f"{lvl}_gpi_2000"] = base[f"{lvl}_gpi"]
    pair = _latest(ep, ["pri_f", "pri_m", "sec_f", "sec_m"], RECENT)
    out = out.join(pair[["dropoff", "dropoff_f", "dropoff_m", "year"]].rename(columns={"year": "dropoff_year"}))
    out["pri_pair"] = pair["pri"]
    out["sec_pair"] = pair["sec"]

    # --- learning ---------------------------------------------------------------------------
    lays = countries(d["lays"]).pivot(index="code", columns="year", values="lays")
    out["lays_2017"] = lays[2017]
    out["lays_2018"] = lays[2018]
    out["lays_2020"] = lays[2020]
    out["lays_carried_forward"] = (lays[2020] == lays[2018]).reindex(out.index).fillna(False).astype(bool)
    real_2020 = lays[2020].where(lays[2020] != lays[2018])
    out["lays"] = real_2020.combine_first(lays[2018]).combine_first(lays[2017])
    out["lays_year"] = np.select([real_2020.reindex(out.index).notna(), lays[2018].reindex(out.index).notna(), lays[2017].reindex(out.index).notna()], [2020, 2018, 2017], np.nan)
    out["lays_change_17_18"] = lays[2018] - lays[2017]
    eys = wb_wide("HD.HCI.EYRS")
    out["eys"] = eys[2020].reindex(out.index)                   # same HCI wave as lays_2020
    out["lost_years"] = out.eys - out.lays_2020
    out["waste_share"] = out.lost_years / out.eys

    # --- basic education --------------------------------------------------------------------
    b = countries(d["basic"]).pivot(index="code", columns="year", values="no_edu")
    out["no_edu_2015"] = b.get(2015)
    out["no_edu_2020"] = b.get(2020)
    out["no_edu_change"] = out.no_edu_2020 - out.no_edu_2015

    # --- spending (latest from RECENT on, converted with GDP per capita of the same year) ------
    gdp = wb("NY.GDP.PCAP.CD")[["code", "year", "value"]].rename(columns={"value": "gdp_pc"})
    for lvl, code in (("pri", "SE.XPD.PRIM.PC.ZS"), ("sec", "SE.XPD.SECO.PC.ZS")):
        s = wb(code)[["code", "year", "value"]].rename(columns={"value": "pct"}).merge(gdp, on=["code", "year"], how="left")
        t = _latest(s, ["pct", "gdp_pc"], RECENT)
        out[f"spend_{lvl}_pct_gdppc"] = t.pct
        out[f"spend_{lvl}_usd"] = t.pct / 100 * t.gdp_pc
        out[f"spend_{lvl}_year"] = t.year
    g18 = gdp[gdp.year == 2018].set_index("code").gdp_pc
    out["gdp_pc_2018"] = g18

    # --- school-age population and growth ----------------------------------------------------
    pop = school_age_pop().pivot_table(index="code", columns="year", values="pop_school")
    out["pop_school_2020"] = pop.get(2020)
    # Fallback for weights only: latest available school-age population (USA, BRA, JPN, FRA... lack 2020)
    lp = school_age_pop().dropna(subset=["pop_school"]).query("year >= 2010").sort_values("year").groupby("code").tail(1).set_index("code")
    out["pop_school_w"] = out["pop_school_2020"].combine_first(lp.pop_school)
    out["pop_school_w_year"] = np.where(out["pop_school_2020"].notna(), 2020, lp.year.reindex(out.index))
    out["pop_school_growth_10_20"] = pop.get(2020) / pop.get(2010) - 1
    prm = wb_wide("SP.PRM.TOTL.IN"); sec = wb_wide("SP.SEC.TOTL.IN")
    out["pop_pri_2020"] = prm.get(2020)
    out["pop_sec_2020"] = sec.get(2020)

    # --- derived ---------------------------------------------------------------------------
    out["oos_rate_basis_pop"] = out.oos_rate.notna()
    # 14-year yield decomposition (HCI 2020 wave): 14 = LAYS + quality leak + enrolment leak
    out["yield_learning"] = out.lays_2020
    out["leak_quality"] = out.eys - out.lays_2020
    out["leak_enrolment"] = 14 - out.eys
    out["learnyield"] = out.lays_2020 / 14
    out["dominant_leak"] = np.where(out.leak_quality.isna(), None, np.where(out.leak_quality > out.leak_enrolment, "Quality", "Enrolment"))
    out["full_profile"] = out.oos_recent & out.lays.notna() & out.dropoff.notna() & out.no_edu_2020.notna()
    return out


def build_all() -> dict[str, pd.DataFrame]:
    d = load_all()
    PROCESSED.mkdir(parents=True, exist_ok=True)
    latest = build_latest(d)
    op, ep = oos_panel(d), enrol_panel(d)
    latest.to_parquet(PROCESSED / "country_latest.parquet")
    latest.to_csv(PROCESSED / "country_latest.csv")
    op.to_parquet(PROCESSED / "oos_panel.parquet", index=False)
    ep.to_parquet(PROCESSED / "enrol_panel.parquet", index=False)
    return {"latest": latest, "oos_panel": op, "enrol_panel": ep}
