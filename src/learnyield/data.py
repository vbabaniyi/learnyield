"""Load the four supplied OWID extracts with short column names and explicit unit filters.

Rules (reports/competition_brief.md, brief.md section 4):
- Join on ISO3 ``code``, never on the entity name.
- Rows without a code are regional or income aggregates from mutually incompatible schemes.
- ``OWID_WRL`` (World) is kept as the global aggregate; ``OWID_KOS`` (Kosovo) is a country.
"""
from __future__ import annotations

import pandas as pd

from .paths import RAW

COUNTRY_KEEP_OWID = {"OWID_KOS"}
WORLD = "OWID_WRL"

FILES = {
    "oos": "out_of_school_children.csv",
    "lays": "learning_adjusted_years.csv",
    "enrol": "gender_edu_gap.csv",
    "basic": "basic_edu_share.csv",
}

RENAME = {
    "oos": {
        "Out-of-school children, adolescents and youth of primary and secondary school age, male (number)": "oos_m",
        "Out-of-school children, adolescents and youth of primary and secondary school age, female (number)": "oos_f",
    },
    "lays": {"Learning-Adjusted Years of School": "lays"},
    "enrol": {
        "Combined gross enrolment ratio for tertiary education, female": "ter_f",
        "Combined gross enrolment ratio for tertiary education, male": "ter_m",
        "Combined total net enrolment rate, secondary, male": "sec_m",
        "Combined total net enrolment rate, secondary, female": "sec_f",
        "Combined total net enrolment rate, primary, female": "pri_f",
        "Combined total net enrolment rate, primary, male": "pri_m",
    },
    "basic": {
        "Share of population with no formal education, 1820-2020": "no_edu",
        "Share of population with some formal education, 1820-2020": "some_edu",
    },
}


def load_raw(name: str) -> pd.DataFrame:
    """Return one supplied file, columns renamed: entity, code, year, <measures>."""
    df = pd.read_csv(RAW / FILES[name])
    expected = {"Entity", "Code", "Year", *RENAME[name]}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(f"{FILES[name]} is missing columns: {sorted(missing)}")
    df = df.rename(columns={"Entity": "entity", "Code": "code", "Year": "year", **RENAME[name]})
    df["year"] = df["year"].astype(int)
    return df


def unit_type(code) -> str:
    if pd.isna(code):
        return "aggregate"
    if code == WORLD:
        return "world"
    if str(code).startswith("OWID_") and code not in COUNTRY_KEEP_OWID:
        return "aggregate"
    return "country"


def add_unit_type(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["unit"] = df["code"].map(unit_type)
    return df


def countries(df: pd.DataFrame) -> pd.DataFrame:
    """Only ISO3 country rows (plus Kosovo)."""
    return df[df["code"].map(unit_type) == "country"].copy()


def load_all() -> dict[str, pd.DataFrame]:
    return {k: add_unit_type(load_raw(k)) for k in FILES}
