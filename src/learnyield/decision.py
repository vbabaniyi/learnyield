"""Missions 10-11: leak typology, priority index, intervention matcher and impact scenarios.

Design principles (brief.md sections 8-9, Master Mission sections 13 and 16):
- Every number is either data, a verified external factor (data/external/SOURCES.md), or an explicit, user-adjustable
  SCENARIO PARAMETER. Nothing is presented as a measured intervention effect.
- Indices use percentile ranks (robust to outliers and units), weights shown and adjustable.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler

# ---------------------------------------------------------------------------------------------
# Verified factors (data/external/SOURCES.md) and scenario parameters
VERIFIED = {
    "kg_co2e_per_book": (2.71, "Wells et al. 2012, J. Industrial Ecology: 2.71 kg CO2e per paperback, cradle-to-gate"),
    "textbook_price_usd": ((4.0, 6.0), "World Bank WP 126 (2008): secondary textbook benchmark US$4-6, SSA"),
    "textbook_life_years_reuse": ((6, 8), "World Bank WP 126 (2008): 6-8 year life achievable at secondary with good management"),
}


@dataclass
class Scenario:
    """Low / central / high SCENARIO parameters. These are assumptions, not estimates; all are shown in the app."""
    quality_leak_reduction: tuple = (0.05, 0.10, 0.20)      # share of the learning shortfall closed (pure assumption, no evidence anchor)
    retention_gap_closed: tuple = (0.10, 0.25, 0.50)        # share of the primary->secondary enrolment gap closed
    books_per_student: tuple = (2, 3, 4)                     # core textbooks per student (assumption)
    life_baseline: tuple = (3, 2, 2)                          # years a book lasts WITHOUT a reuse programme (assumption)
    life_reuse: tuple = (5, 5, 6)                             # years under reuse; 6 = WB secondary target (verified ref 6-8)
    price_usd: tuple = (4.0, 5.0, 6.0)                        # verified benchmark range US$4-6
    kg_co2e_per_book: float = 2.71                            # verified (single study; paperback proxy)


# ---------------------------------------------------------------------------------------------
# Leak scores and typology
LEAK_COLS = ["access", "retention", "quality"]


def leak_scores(L: pd.DataFrame) -> pd.DataFrame:
    """Three interpretable leak measures (higher = worse):
    access    = 100 - primary net enrolment (% of primary-age children not enrolled)
    retention = primary - secondary net enrolment, same year (enrolment drop-off, points)
    quality   = (EYS - LAYS) / EYS, share of expected schooling that does not become learning (%)
    """
    s = pd.DataFrame(index=L.index)
    s["entity"] = L.entity
    s["access"] = 100 - L.pri_pair.fillna(np.nan)
    s["retention"] = L.dropoff.clip(lower=0)
    s["quality"] = 100 * L.waste_share
    return s


def typology(L: pd.DataFrame, k_range=range(3, 7), n_boot: int = 200, seed: int = 0) -> dict:
    s = leak_scores(L).dropna(subset=LEAK_COLS)
    Z = StandardScaler().fit_transform(s[LEAK_COLS])
    diag = []
    for k in k_range:
        km = KMeans(k, n_init=20, random_state=seed).fit(Z)
        rng = np.random.default_rng(seed)
        aris = []
        for _ in range(n_boot):
            idx = rng.choice(len(Z), len(Z), replace=True)
            kb = KMeans(k, n_init=5, random_state=int(rng.integers(1e9))).fit(Z[idx])
            aris.append(adjusted_rand_score(km.labels_, kb.predict(Z)))
        diag.append({"k": k, "silhouette": silhouette_score(Z, km.labels_), "stability_ari_median": float(np.median(aris)),
                     "stability_ari_p10": float(np.percentile(aris, 10))})
    diag = pd.DataFrame(diag)
    # choose k: the most stable k with ARI p10 >= 0.6 among 4-6 (brief asks 4-6); fall back to best silhouette
    cand = diag[(diag.k >= 4) & (diag.stability_ari_p10 >= 0.6)]
    k = int(cand.sort_values("silhouette", ascending=False).k.iloc[0]) if len(cand) else int(diag.sort_values("silhouette", ascending=False).k.iloc[0])
    km = KMeans(k, n_init=50, random_state=seed).fit(Z)
    s["cluster"] = km.labels_
    cent = s.groupby("cluster")[LEAK_COLS].mean()
    s["type"] = s.cluster.map(name_clusters(cent))
    return {"scores": s, "diagnostics": diag, "k": k, "centroids": cent.assign(type=name_clusters(cent), n=s.cluster.value_counts().sort_index())}


def name_clusters(cent: pd.DataFrame) -> dict:
    """Name clusters by explicit, ordered rules on centroids (shown in the app):
    1. highest mean access leak                 -> "Access gap"
    2. of the rest, highest mean retention leak -> "Retention leak"
    3. of the rest, lowest total leak           -> "On track"
    4. remaining clusters                       -> "In school, not learning" (numbered by severity if several)
    """
    rest = list(cent.index)
    names = {}
    a = cent.loc[rest, "access"].idxmax(); names[a] = "Access gap"; rest.remove(a)
    r = cent.loc[rest, "retention"].idxmax(); names[r] = "Retention leak"; rest.remove(r)
    if rest:
        o = cent.loc[rest].sum(axis=1).idxmin(); names[o] = "On track"; rest.remove(o)
    for i, c in enumerate(sorted(rest, key=lambda c: -cent.loc[c, "quality"])):
        names[c] = "In school, not learning" + (f" ({i + 1})" if len(rest) > 1 else "")
    return names


# ---------------------------------------------------------------------------------------------
# Priority index
COMPONENTS = {
    "lost_learning_years_total": "Total learning-years lost per cohort (both leaks × school-age cohort): scale of the problem",
    "yield_gap": "1 − LearnYield (share of the 14 possible years that do not become learning): severity per child",
    "gender_gap": "Largest gap from parity (|1 − GPI|) at primary or secondary",
    "stagnation": "LAYS change 2017→2020 (lower = worse; missing = neutral). OFF by default: no detectable change overall, and changes mostly reflect HCI revisions",
}
DEFAULT_WEIGHTS = {"lost_learning_years_total": 0.40, "yield_gap": 0.40, "gender_gap": 0.20, "stagnation": 0.0}


def index_components(L: pd.DataFrame) -> pd.DataFrame:
    x = L.dropna(subset=["eys", "lays_2020", "pop_school_w"]).copy()
    c = pd.DataFrame(index=x.index)
    c["entity"] = x.entity
    cohort = x.pop_school_w / 12      # approx. one single-year cohort of the 12 primary+secondary years
    c["lost_learning_years_total"] = (14 - x.lays_2020) * cohort
    c["yield_gap"] = 1 - x.lays_2020 / 14
    c["gender_gap"] = pd.concat([(1 - x.pri_gpi).abs(), (1 - x.sec_gpi).abs()], axis=1).max(axis=1)
    chg = (x.lays_2020 - x.lays_2017).where(~x.lays_carried_forward)
    c["stagnation"] = -chg
    c["has_trend"] = chg.notna()
    c["has_gender"] = c.gender_gap.notna()
    return c


def priority_index(C: pd.DataFrame, weights: dict | None = None) -> pd.DataFrame:
    w = dict(DEFAULT_WEIGHTS if weights is None else weights)
    tot = sum(w.values()) or 1.0
    w = {k: v / tot for k, v in w.items()}
    P = C.copy()
    for k in COMPONENTS:
        P[f"pct_{k}"] = P[k].rank(pct=True).fillna(0.5)      # missing -> neutral median
    P["score"] = sum(w[k] * P[f"pct_{k}"] for k in COMPONENTS) * 100
    P["rank"] = P.score.rank(ascending=False, method="min").astype(int)
    return P.sort_values("rank")


def weight_sensitivity(C: pd.DataFrame, n: int = 2000, seed: int = 0, top: int = 20, alpha=1.0,
                       components: tuple = ("lost_learning_years_total", "yield_gap", "gender_gap")) -> pd.DataFrame:
    """Rank distribution under random weights over `components` (Dirichlet(alpha); alpha=1 is uniform over the simplex).
    alpha may be a vector (e.g. concentrated around the default weights)."""
    rng = np.random.default_rng(seed)
    base = priority_index(C)
    ranks = np.empty((n, len(C)))
    a = np.full(len(components), alpha) if np.isscalar(alpha) else np.asarray(alpha)
    for i in range(n):
        wv = dict(zip(components, rng.dirichlet(a)))
        ranks[i] = priority_index(C, {k: wv.get(k, 0.0) for k in COMPONENTS}).reindex(C.index)["rank"].values
    R = pd.DataFrame({"entity": C.entity, "base_rank": base.reindex(C.index)["rank"], "median_rank": np.median(ranks, 0),
                      "p05": np.percentile(ranks, 5, 0), "p95": np.percentile(ranks, 95, 0),
                      f"share_top{top}": (ranks <= top).mean(0)}, index=C.index)
    return R.sort_values("base_rank")


# ---------------------------------------------------------------------------------------------
# Intervention matcher (rules, transparent)
INTERVENTIONS = {
    "Access": "Get children into school: school places close to home, removal of fees, targeted cash transfers; girls' enrolment support where girls lag",
    "Retention": "Keep children through the primary→secondary transition: secondary places, transition support, conditional transfers in the transition years",
    "Foundational learning": "Make school years count: structured pedagogy and teaching at the right level, assessed early-grade learning",
    "Reusable learning materials": "Textbook reuse/rental schemes with care and storage, so each book serves several cohorts",
    "Sustainability curricula": "Embed sustainability and resource literacy where the school-age population is growing fastest",
}


TYPE_TO_PRIMARY = {"Access gap": "Access", "Retention leak": "Retention", "In school, not learning": "Foundational learning",
                   "On track": "Maintain and monitor"}


def match_interventions(L: pd.DataFrame, types: pd.Series | None = None, pri_access_max: float = 85.0, dropoff_min: float = 20.0,
                        shortfall_min: float = 0.30, growth_min: float = 0.20) -> pd.DataFrame:
    """Rules (all thresholds shown in the app):
    - Access          if primary net enrolment < 85% OR years not enrolled > years lost to low learning
    - Retention       if same-year drop-off >= 20 points
    - Foundational    if >= 30% of expected schooling falls below the HCI learning benchmark
    - Reusable materials accompanies Foundational learning or Retention, outside high-income countries
    - Sustainability curricula if school-age population grew >= 20% in 2010-2020 AND LAYS below the median
    Primary intervention: from the leak typology where the country is typed (Access gap -> Access, Retention leak ->
    Retention, In school not learning -> Foundational learning, On track -> Maintain and monitor); otherwise from the
    larger leak in years (not enrolled -> Access, low learning -> Foundational learning).
    """
    x = L.dropna(subset=["eys", "lays_2020"]).copy()
    q, e = x.eys - x.lays_2020, 14 - x.eys
    med_lays = x.lays_2020.median()
    out = pd.DataFrame(index=x.index)
    out["entity"] = x.entity
    out["access"] = (x.pri < pri_access_max) | (e > q)
    out["retention"] = x.dropoff >= dropoff_min
    out["foundational"] = x.waste_share >= shortfall_min
    out["materials"] = (out.foundational | out.retention) & (x.income != "High income")
    out["sustainability"] = (x.pop_school_growth_10_20 >= growth_min) & (x.lays_2020 < med_lays)
    fallback = pd.Series(np.where(e > q, "Access", "Foundational learning"), index=x.index)
    typed = types.reindex(x.index).map(TYPE_TO_PRIMARY) if types is not None else pd.Series(np.nan, index=x.index, dtype=object)
    out["primary"] = typed.fillna(fallback)
    out["primary_source"] = np.where(typed.notna(), "typology", "larger leak")
    out["girls_focus"] = (x.pri_gpi < 0.97) | (x.sec_gpi < 0.97)
    out["boys_focus"] = (x.sec_gpi > 1.03) & (x.dropoff_m > x.dropoff_f + 2)
    return out


# ---------------------------------------------------------------------------------------------
# Impact scenarios (brief section 8) -- every output is a range under stated assumptions
def impact(L: pd.DataFrame, code: str, sc: Scenario = Scenario()) -> dict:
    r = L.loc[code]
    out = {"code": code, "entity": r.entity, "notes": []}
    cohort = r.pop_school_w / 12 if pd.notna(r.pop_school_w) else np.nan
    q_leak = r.eys - r.lays_2020
    # 1. learning waste
    out["learning"] = {
        "lost_years_per_child": q_leak, "share_of_schooling_not_learning": r.waste_share,
        "learning_years_recovered_per_cohort": [q_leak * f * cohort for f in sc.quality_leak_reduction],
        "assumption": f"Learning-years at stake per cohort IF {', '.join(f'{f:.0%}' for f in sc.quality_leak_reduction)} of the learning shortfall (vs the HCI benchmark) were closed. The shares are assumptions with no evidence anchor, not effects of any programme",
    }
    # 2. spending waste (annual): spend per student x share not producing learning x enrolled students
    enrolled_pri = r.pop_pri_2020 * r.pri / 100 if pd.notna(r.pop_pri_2020) and pd.notna(r.pri) else np.nan
    enrolled_sec = r.pop_sec_2020 * r.sec / 100 if pd.notna(r.pop_sec_2020) and pd.notna(r.sec) else np.nan
    sp = np.nansum([r.spend_pri_usd * enrolled_pri if pd.notna(r.spend_pri_usd) else np.nan,
                    r.spend_sec_usd * enrolled_sec if pd.notna(r.spend_sec_usd) else np.nan]) if (pd.notna(r.spend_pri_usd) or pd.notna(r.spend_sec_usd)) else np.nan
    if pd.isna(sp) or sp == 0:
        out["spending"] = None
        out["notes"].append("No government spending-per-student data in WDI: spending waste not estimated")
    else:
        out["spending"] = {"public_spend_usd_per_year": sp, "spent_on_schooling_not_learning_usd": sp * r.waste_share,
                           "year": int(np.nanmax([r.spend_pri_year, r.spend_sec_year])),
                           "assumption": "Indicative only: government spending per student (WDI, latest year ≥2010, current US$) × enrolled students × share of expected schooling below the HCI learning benchmark (TIMSS advanced, 625). Proportional allocation assumed; not a saving"}
    # 3. retention waste: students lost primary->secondary x primary investment already made
    if pd.notna(r.dropoff) and pd.notna(r.spend_pri_usd) and pd.notna(r.pop_sec_2020):
        lost_students = r.pop_sec_2020 / 6 * max(r.dropoff, 0) / 100     # one secondary-entry cohort (6-year secondary approx.)
        prim_invest = r.spend_pri_usd * 6                                  # six primary years per student (approx.)
        out["retention"] = {"students_lost_per_cohort": lost_students, "primary_investment_per_student_usd": prim_invest,
                            "primary_investment_without_continuation_usd": lost_students * prim_invest,
                            "students_retained_if_gap_closed": [lost_students * f for f in sc.retention_gap_closed],
                            "assumption": "One entry cohort = secondary school-age pop / 6; primary = 6 years at current spending per student; drop-off is an enrolment gap proxy"}
    else:
        out["retention"] = None
        out["notes"].append("Retention waste not estimated (needs same-year primary/secondary enrolment and spending)")
    # 4. materials: reuse vs single-use for enrolled students
    students = np.nansum([enrolled_pri, enrolled_sec])
    if students > 0:
        # books bought per year = students x books per student / life; savings = baseline purchases - reuse purchases
        saved = [students * b * (1 / lb - 1 / lr) for b, lb, lr in zip(sc.books_per_student, sc.life_baseline, sc.life_reuse)]
        out["materials"] = {"students": students, "books_saved_per_year": saved,
                            "usd_saved_per_year": [s * p for s, p in zip(saved, sc.price_usd)],
                            "tco2e_saved_per_year": [s * sc.kg_co2e_per_book / 1000 for s in saved],
                            "assumption": f"GROSS potential savings before reuse-programme running costs (not costed). Low/central/high: books per student {sc.books_per_student}, book life without reuse {sc.life_baseline} y vs with reuse {sc.life_reuse} y (all assumptions); price US${sc.price_usd[0]:.0f}-{sc.price_usd[-1]:.0f} (World Bank 2008 benchmark for SSA secondary textbooks, a proxy elsewhere); {sc.kg_co2e_per_book} kg CO2e per printed paperback (Wells et al. 2012, proxy for a textbook)"}
    else:
        out["materials"] = None
    return out
