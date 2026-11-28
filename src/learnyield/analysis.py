"""Required analyses A–E (brief.md section 5). Pure functions on the processed tables; no plotting."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .data import load_all
from .paths import PROCESSED

INCOME_ORDER = ["Low income", "Lower middle income", "Upper middle income", "High income"]
GPI_BAND = (0.97, 1.03)   # UNESCO parity band


def latest() -> pd.DataFrame:
    return pd.read_parquet(PROCESSED / "country_latest.parquet")


def oos_panel() -> pd.DataFrame:
    return pd.read_parquet(PROCESSED / "oos_panel.parquet")


# A. Basic education ---------------------------------------------------------------
def world_no_education() -> pd.DataFrame:
    b = load_all()["basic"]
    w = b[b.code == "OWID_WRL"][["year", "no_edu"]].sort_values("year")
    w["series_break"] = w.year.between(2001, 2010)  # source change 2000 -> 2010 (data_quality_report §1)
    return w


def top_no_education(L: pd.DataFrame, n: int = 15) -> pd.DataFrame:
    return L.dropna(subset=["no_edu_2020"]).nlargest(n, "no_edu_2020")[["entity", "no_edu_2015", "no_edu_2020", "no_edu_change"]]


# B. Out-of-school ---------------------------------------------------------------------
def oos_aggregates() -> pd.DataFrame:
    o = load_all()["oos"].dropna(subset=["oos_m", "oos_f"])
    o = o[(o.code == "OWID_WRL") | o.entity.str.endswith("(WB)")].copy()
    o["oos"] = o.oos_m + o.oos_f
    return o[["entity", "year", "oos_m", "oos_f", "oos"]]


def top_oos(L: pd.DataFrame, n: int = 15, by: str = "oos", min_year: int = 2010) -> pd.DataFrame:
    x = L[(L.oos_year >= min_year)].dropna(subset=[by])
    return x.nlargest(n, by)[["entity", "oos_year", "oos", "oos_rate", "girls_share_oos", "region"]]


def oos_sex_split(L: pd.DataFrame, min_year: int = 2015, band: float = 0.05) -> dict:
    x = L[L.oos_year >= min_year].dropna(subset=["girls_share_oos"])
    girls = x[x.girls_share_oos > 0.5 + band]
    boys = x[x.girls_share_oos < 0.5 - band]
    return {
        "n": len(x), "girls_majority": len(girls), "boys_majority": len(boys),
        "girls_majority_children_m": girls.oos.sum() / 1e6, "boys_majority_children_m": boys.oos.sum() / 1e6,
        "excess_girls_m": (x.oos_f - x.oos_m).clip(lower=0).sum() / 1e6,
        "excess_boys_m": (x.oos_m - x.oos_f).clip(lower=0).sum() / 1e6,
        "girls_table": girls.nlargest(10, "oos")[["entity", "oos_year", "oos", "girls_share_oos"]],
        "boys_table": boys.nlargest(10, "oos")[["entity", "oos_year", "oos", "girls_share_oos"]],
    }


def visibility(L: pd.DataFrame) -> pd.DataFrame:
    """Share of each 2019 aggregate that is backed by a country-level figure, under two recency cut-offs."""
    agg = oos_aggregates()
    agg19 = agg[agg.year == 2019].set_index("entity").oos
    rows = []
    groups = {"World": L.index, "Sub-Saharan Africa (WB)": L.index[L.region == "Sub-Saharan Africa"],
              "South Asia (WB)": L.index[L.south_asia_legacy]}
    for name, members in groups.items():
        total = agg19["World" if name == "World" else name]
        for cut in (2015, 2010):
            sub = L.loc[members]
            sub = sub[sub.oos_year >= cut]
            rows.append({"aggregate": name.replace(" (WB)", ""), "cutoff": cut, "aggregate_2019": total,
                         "visible": sub.oos.sum(), "visible_share": sub.oos.sum() / total, "n_countries": len(sub)})
    return pd.DataFrame(rows)


# C. Retention --------------------------------------------------------------------------
def retention_leaks(L: pd.DataFrame, pri_min: float = 90.0, drop_min: float = 20.0) -> pd.DataFrame:
    x = L.dropna(subset=["dropoff"])
    return x[(x.pri_pair >= pri_min) & (x.dropoff >= drop_min)].sort_values("dropoff", ascending=False)[
        ["entity", "dropoff_year", "pri_pair", "sec_pair", "dropoff", "dropoff_f", "dropoff_m", "region"]]


# D. Learning ---------------------------------------------------------------------------
def lays_by_income(L: pd.DataFrame) -> pd.DataFrame:
    x = L.dropna(subset=["lays", "income"])
    g = x.groupby("income").agg(n=("lays", "size"), lays_median=("lays", "median"), eys_median=("eys", "median"),
                                lost_median=("lost_years", "median"), waste_share_median=("waste_share", "median"))
    return g.reindex(INCOME_ORDER)


def lays_change(L: pd.DataFrame) -> pd.Series:
    """2017 -> 2018 change, real waves only (2020 carry-forwards never used for change)."""
    return L.lays_change_17_18.dropna()


# E. Gender parity ----------------------------------------------------------------------
def parity_summary(L: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for lvl, name in (("pri", "Primary (net)"), ("sec", "Secondary (net)"), ("ter", "Tertiary (gross)")):
        g = L[f"{lvl}_gpi"].dropna()
        g0 = L[[f"{lvl}_gpi_2000", f"{lvl}_gpi"]].dropna()
        rows.append({"level": name, "n": len(g), "girls_lag": int((g < GPI_BAND[0]).sum()), "parity": int(g.between(*GPI_BAND).sum()),
                     "boys_lag": int((g > GPI_BAND[1]).sum()), "median_gpi": g.median(),
                     "n_since_2000": len(g0), "girls_lag_2000": int((g0[f"{lvl}_gpi_2000"] < GPI_BAND[0]).sum()),
                     "girls_lag_now_same_set": int((g0[f"{lvl}_gpi"] < GPI_BAND[0]).sum())})
    return pd.DataFrame(rows)


def child_weighted_gender(L: pd.DataFrame, min_year: int = 2015) -> dict:
    """Count countries vs count children: who is the majority of out-of-school children?"""
    x = L[L.oos_year >= min_year].dropna(subset=["oos"])
    return {"countries_boys_majority": int((x.oos_m > x.oos_f).sum()), "countries_girls_majority": int((x.oos_f > x.oos_m).sum()),
            "children_girls_m": x.oos_f.sum() / 1e6, "children_boys_m": x.oos_m.sum() / 1e6, "n": len(x)}
