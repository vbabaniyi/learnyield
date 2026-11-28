"""Mission 1: dataset intelligence manifest and coverage accounting.

Outputs: artifacts/dataset_manifest.json, data/metadata/raw_hashes.json, data/metadata/coverage_by_country.csv
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd

from learnyield.data import FILES, countries, load_all
from learnyield.paths import ARTIFACTS, METADATA, RAW

RECENT = 2010
d = load_all()

# --- hashes ----------------------------------------------------------------
hashes = {f: hashlib.sha256((RAW / f).read_bytes()).hexdigest() for f in FILES.values()}
METADATA.mkdir(parents=True, exist_ok=True)
(METADATA / "raw_hashes.json").write_text(json.dumps(hashes, indent=2), encoding="utf-8")

# --- per-file profile --------------------------------------------------------
measures = {k: [c for c in v.columns if c not in ("entity", "code", "year", "unit")] for k, v in d.items()}
files = {}
for k, df in d.items():
    c = countries(df)
    files[k] = {
        "file": FILES[k],
        "rows": int(len(df)),
        "rows_country": int(len(c)),
        "n_countries": int(c.code.nunique()),
        "aggregates": sorted(df.loc[df.unit == "aggregate", "entity"].unique().tolist()),
        "has_world": bool((df.unit == "world").any()),
        "year_range": [int(df.year.min()), int(df.year.max())],
        "country_year_range": [int(c.year.min()), int(c.year.max())],
        "years_present_country": {int(y): int(n) for y, n in c.year.value_counts().sort_index().items()} if c.year.nunique() < 15 else "many",
        "duplicate_code_year": int(c.duplicated(["code", "year"]).sum()),
        "measures": {m: {"non_null": int(c[m].notna().sum()), "min": float(c[m].min()), "max": float(c[m].max())} for m in measures[k]},
    }

# --- country coverage matrix ---------------------------------------------------
cov = pd.DataFrame(index=sorted(set().union(*[set(countries(v).code) for v in d.values()])))
names = pd.concat([countries(v)[["code", "entity"]] for v in d.values()]).drop_duplicates("code").set_index("code").entity
cov["entity"] = names


def latest_year(df, cols):
    x = countries(df).dropna(subset=cols, how="any")
    return x.groupby("code").year.max()


oos = d["oos"]; lays = d["lays"]; en = d["enrol"]; ba = d["basic"]
cov["oos_latest"] = latest_year(oos, ["oos_m", "oos_f"])
lp = countries(lays).pivot(index="code", columns="year", values="lays")
cov["lays_2017"] = lp[2017]; cov["lays_2018"] = lp[2018]; cov["lays_2020"] = lp[2020]
cov["lays_2020_carried"] = (lp[2020] == lp[2018])
cov["pri_latest"] = latest_year(en, ["pri_f", "pri_m"])
cov["sec_latest"] = latest_year(en, ["sec_f", "sec_m"])
cov["ter_latest"] = latest_year(en, ["ter_f", "ter_m"])
bp = countries(ba).pivot(index="code", columns="year", values="no_edu")
cov["no_edu_2015"] = bp.get(2015); cov["no_edu_2020"] = bp.get(2020)
cov.to_csv(METADATA / "coverage_by_country.csv", index_label="code")

in_file = {k: set(countries(v).code) for k, v in d.items()}
any_row_recent = {k: set(countries(v)[countries(v).year >= RECENT].code) for k, v in d.items()}
defs = {
    "A_any_row_all4": set.intersection(*in_file.values()),
    "B_any_row_from_2010_all4": set.intersection(*any_row_recent.values()),
    "C_oos>=2010 & lays2020 & sec>=2010 & noedu2020": set(cov.index[(cov.oos_latest >= RECENT) & cov.lays_2020.notna() & (cov.sec_latest >= RECENT) & cov.no_edu_2020.notna()]),
    "D_oos>=2010 & lays2020 & pri+sec>=2010 & noedu2020": set(cov.index[(cov.oos_latest >= RECENT) & cov.lays_2020.notna() & (cov.sec_latest >= RECENT) & (cov.pri_latest >= RECENT) & cov.no_edu_2020.notna()]),
    "E_oos>=2015 & lays2020 & sec>=2015 & noedu2020": set(cov.index[(cov.oos_latest >= 2015) & cov.lays_2020.notna() & (cov.sec_latest >= 2015) & cov.no_edu_2020.notna()]),
    "F_oos>=2010 & lays_real(2017|2018) & noedu2020 (no enrolment)": set(cov.index[(cov.oos_latest >= RECENT) & (cov.lays_2018.notna() | cov.lays_2017.notna()) & cov.no_edu_2020.notna()]),
}
coverage_defs = {k: len(v) for k, v in defs.items()}
for k, v in coverage_defs.items():
    print(f"{v:4d}  {k}")

# measure-level recent coverage (country counts)
measure_cov = {
    "oos_latest>=2010": int((cov.oos_latest >= RECENT).sum()),
    "lays_any": int(cov.lays_2020.notna().sum()),
    "lays_real_2017_or_2018": int((cov.lays_2018.notna() | cov.lays_2017.notna()).sum()),
    "lays_2020_carried_forward": int(cov.lays_2020_carried.sum()),
    "pri_latest>=2010": int((cov.pri_latest >= RECENT).sum()),
    "sec_latest>=2010": int((cov.sec_latest >= RECENT).sum()),
    "ter_latest>=2010": int((cov.ter_latest >= RECENT).sum()),
    "no_edu_2020": int(cov.no_edu_2020.notna().sum()),
    "no_edu_2015_and_2020": int((cov.no_edu_2015.notna() & cov.no_edu_2020.notna()).sum()),
}
print(json.dumps(measure_cov, indent=1))

manifest = {
    "domain": "Global education: access, retention, learning quality, gender parity; SDG 12 resource-waste framing",
    "competition": "Education-track hackathon; panel-judged; no leaderboard metric (reports/competition_brief.md)",
    "provenance": "Our World in Data extracts of UNESCO UIS / World Bank (LAYS: World Bank HCI) / Wittgenstein-OECD (basic education share) public statistics; files supplied by organisers",
    "raw_sha256": hashes,
    "files": files,
    "observation_unit": "country-year (ISO3). Supplied files are unbalanced panels; LAYS and basic-education are near cross-sections.",
    "primary_key": ["code", "year"],
    "table_relationships": "Four independent tables joined 1:1 on (code) for latest-value cross-sections, or (code, year) for panels. No foreign-key hierarchy; aggregate schemes differ between files (WB, OECD, OWID continents) and must not be cross-compared.",
    "structure": {
        "oos": "unbalanced panel 1970-2019, counts by sex (not rates)",
        "lays": "4 waves (2010, 2017, 2018, 2020); 2020 carried forward from 2018 for 20 countries",
        "enrol": "long unbalanced panel 1820-2021; net enrolment rates (pri, sec) and gross ratio (tertiary) by sex",
        "basic": "country cross-section 2015 & 2020; long regional series 1820-2020 with a source break around 2000-2010",
    },
    "units": {"oos_m/oos_f": "persons", "lays": "years", "pri/sec": "% net enrolment rate (0-100)", "ter": "% gross enrolment ratio (can exceed 100)", "no_edu/some_edu": "% of population"},
    "targets": "No competition target. Candidate modelling target for an optional predictive check: LAYS (continuous).",
    "missingness": measure_cov,
    "coverage_intersections": coverage_defs,
    "sensitive_attributes": "Sex (aggregate, country-level). No personal data; no re-identification risk.",
    "leakage_sources": [
        "LAYS 2020 carried-forward values duplicate 2018 (false 'no change')",
        "Lost learning years = EYS - LAYS: any model predicting LAYS must not use EYS-derived waste measures as features",
        "Country-level CV must hold out whole countries (repeated years of the same country leak)",
    ],
    "validation": "Leave-countries-out (grouped) CV for any predictive check; bootstrap over countries for uncertainty of descriptive statistics.",
    "feasible_methods": ["descriptive and distributional analysis", "ratio/parity indices", "bootstrap CIs", "robust and quantile regression of associations", "clustering typology with stability", "composite index with weight-sensitivity analysis", "scenario-based impact ranges", "light predictive check of LAYS with grouped CV"],
    "infeasible_methods": ["causal effect estimation (no identification; country aggregates)", "survival analysis (no time-to-event)", "measured transition/dropout rates (only enrolment drop-off proxy)", "LAYS trend analysis for carried-forward countries", "sub-national analysis from supplied files"],
    "stakeholders": ["education ministry planners", "donors / development banks", "NGOs delivering learning materials", "UNESCO UIS / data producers (measurement gaps)"],
    "decision_problems": ["where to allocate limited money and materials first", "which intervention type fits each country's leak", "where better measurement is the first investment (e.g. Nigeria)"],
    "constraints": "Public deliverables; 12-slide PDF; <10 MB demo video; external data only from cited public sources (brief.md section 6).",
    "paradigm": {
        "selected": ["descriptive analytics", "diagnostic analytics", "clustering (typology)", "ranking (priority index)", "prescriptive scenario analysis (impact ranges)"],
        "secondary": ["light predictive regression of LAYS with grouped CV (report only if it beats baseline)"],
        "rejected": {"causal inference": "observational country aggregates, no credible identification", "forecasting": "LAYS has 2 real waves; OOS series ragged", "classification": "no labelled outcome"},
    },
}
ARTIFACTS.mkdir(exist_ok=True)
(ARTIFACTS / "dataset_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print("wrote manifest")
