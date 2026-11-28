import numpy as np
import pandas as pd
import pytest

from learnyield import analysis as A
from learnyield import decision as Dc


@pytest.fixture(scope="module")
def L():
    return A.latest()


def test_decomposition_sums_to_14(L):
    D = A.decomposition(L)
    assert np.allclose(D.learn + D.quality + D.enrol, 14)
    assert (D.quality >= 0).all() and (D.enrol >= -1e-9).all()


def test_priority_index_weights_and_ranks(L):
    C = Dc.index_components(L)
    P = Dc.priority_index(C)
    assert P["rank"].min() == 1 and P.score.between(0, 100).all()
    # weights are normalised: doubling all weights changes nothing
    P2 = Dc.priority_index(C, {k: 2 * v for k, v in Dc.DEFAULT_WEIGHTS.items()})
    assert np.allclose(P.sort_index().score, P2.sort_index().score)
    # a single-component index ranks by that component
    P3 = Dc.priority_index(C, {"lost_learning_years_total": 1, "yield_gap": 0, "gender_gap": 0, "stagnation": 0})
    assert P3.index[0] == C.lost_learning_years_total.idxmax()


def test_missing_components_are_neutral(L):
    C = Dc.index_components(L)
    P = Dc.priority_index(C)
    nogender = P[~P.has_gender]
    assert (nogender.pct_gender_gap == 0.5).all()


def test_typology_names_unique_and_stable(L):
    T = Dc.typology(L, n_boot=20)
    names = T["centroids"].type.tolist()
    assert len(set(names)) == len(names)
    assert {"Access gap", "Retention leak", "On track"} <= set(names)
    assert T["k"] in range(4, 7)


def test_matcher_rules(L):
    T = Dc.typology(L, n_boot=10)
    M = Dc.match_interventions(L, types=T["scores"]["type"])
    x = L.loc[M.index]
    q, e = x.eys - x.lays_2020, 14 - x.eys
    typed = M.primary_source == "typology"
    # typed countries: primary follows the type
    tmap = T["scores"]["type"].reindex(M.index[typed]).map(Dc.TYPE_TO_PRIMARY)
    assert (M.primary[typed] == tmap).all()
    # untyped: larger leak in years
    assert ((M.primary[~typed] == "Access") == (e[~typed] > q[~typed])).all()
    # foundational learning is not prescribed to every high-income system any more
    assert M.foundational[x.income == "High income"].mean() < 0.5
    assert not (M.materials & (x.income == "High income")).any()


def test_impact_ranges_ordered_and_flags_missing(L):
    imp = Dc.impact(L, "NGA")
    assert imp["spending"] is None and any("spending" in n for n in imp["notes"])
    for key in ("books_saved_per_year", "usd_saved_per_year", "tco2e_saved_per_year"):
        v = imp["materials"][key]
        assert v[0] <= v[1] <= v[2] and v[0] > 0
    lr = imp["learning"]["learning_years_recovered_per_cohort"]
    assert lr[0] < lr[1] < lr[2]
