"""Cached access to precomputed LearnYield artifacts. The app never retrains models or reruns the pipeline."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from learnyield import analysis as A  # noqa: E402
from learnyield import decision as Dc  # noqa: E402

PROCESSED = ROOT / "data" / "processed"
ARTIFACTS = ROOT / "artifacts"
REQUIRED = [PROCESSED / "country_latest.parquet", PROCESSED / "decision_table.parquet", ARTIFACTS / "m10_results.json"]


def check_artifacts() -> list[str]:
    return [str(p.relative_to(ROOT)) for p in REQUIRED if not p.exists()]


@st.cache_data(show_spinner="Loading country data…")
def latest() -> pd.DataFrame:
    return pd.read_parquet(PROCESSED / "country_latest.parquet")


@st.cache_data
def decision_table() -> pd.DataFrame:
    return pd.read_parquet(PROCESSED / "decision_table.parquet")


@st.cache_data
def components() -> pd.DataFrame:
    return Dc.index_components(latest())


@st.cache_data
def decomposition() -> pd.DataFrame:
    return A.decomposition(latest())


@st.cache_data
def results(name: str) -> dict:
    return json.loads((ARTIFACTS / f"{name}.json").read_text(encoding="utf-8"))


@st.cache_data
def oos_aggregates() -> pd.DataFrame:
    return A.oos_aggregates()


@st.cache_data
def world_no_edu() -> pd.DataFrame:
    return A.world_no_education()


@st.cache_resource
def lays_model():
    import joblib
    p = ROOT / "models" / "lays_model.joblib"
    return joblib.load(p) if p.exists() else None


def unranked(L: pd.DataFrame, D: pd.DataFrame) -> pd.DataFrame:
    """Countries with no HCI learning data or school-age weight: shown separately, never as 'not a priority'."""
    x = L[~L.index.isin(D.index) & ~L.index.str.startswith("OWID_W")]
    return x[["entity", "region", "oos_rate", "oos_year", "pri", "no_edu_2020"]]


def country_options(L: pd.DataFrame) -> dict[str, str]:
    x = L[~L.index.str.startswith("OWID_W")].sort_values("entity")
    return dict(zip(x.index, x.entity))
