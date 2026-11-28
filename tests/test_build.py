import numpy as np
import pandas as pd
import pytest

from learnyield.build import build_latest, enrol_panel, oos_panel
from learnyield.data import load_all


@pytest.fixture(scope="module")
def d():
    return load_all()


@pytest.fixture(scope="module")
def latest(d):
    return build_latest(d)


def test_one_row_per_country(latest):
    assert latest.index.is_unique
    assert not latest.index.str.startswith("OWID_W").any()


def test_oos_rate_bounded(d):
    op = oos_panel(d)
    r = op.oos_rate.dropna()
    assert ((r >= 0) & (r <= 1)).all()


def test_dropoff_uses_same_year_pairs_only(d):
    ep = enrol_panel(d)
    has_drop = ep.dropoff.notna()
    assert ep.loc[has_drop, ["pri_f", "pri_m", "sec_f", "sec_m"]].notna().all().all()
    assert (ep.loc[ep.sec_f.isna(), "dropoff"].isna()).all()


def test_carried_forward_lays_not_treated_as_2020(latest):
    cf = latest[latest.lays_carried_forward]
    assert len(cf) == 20
    assert (cf.lays_year != 2020).all()
    assert latest.loc["NGA", "lays_year"] == 2018
    assert latest.loc["NGA", "lays"] == pytest.approx(5.0383, abs=1e-3)


def test_lost_years_definition(latest):
    x = latest.dropna(subset=["eys", "lays_2020"])
    assert np.allclose(x.lost_years, x.eys - x.lays_2020)
    assert (x.lost_years >= 0).all()
    assert ((x.waste_share > 0) & (x.waste_share < 1)).all()


def test_parity_is_female_over_male(latest):
    x = latest.dropna(subset=["pri_gpi"])
    assert np.allclose(x.pri_gpi, x.pri_f / x.pri_m)


def test_nigeria_facts(latest):
    n = latest.loc["NGA"]
    assert pd.isna(n.oos) and not n.oos_visible
    assert n.pri_f == pytest.approx(58.1, abs=0.05) and n.pri_m == pytest.approx(69.9, abs=0.05)
    assert n.no_edu_2015 == 28 and n.no_edu_2020 == 23
    assert pd.isna(n.sec_f)


def test_kosovo_joined(latest):
    assert latest.loc["OWID_KOS", "region"] == "Europe & Central Asia"
