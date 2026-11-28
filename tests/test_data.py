import hashlib
import json

import pandas as pd
import pytest

from learnyield.data import FILES, countries, load_all, load_raw, unit_type
from learnyield.paths import METADATA, RAW


def test_raw_files_unchanged():
    expected = json.loads((METADATA / "raw_hashes.json").read_text(encoding="utf-8"))
    for f, h in expected.items():
        assert hashlib.sha256((RAW / f).read_bytes()).hexdigest() == h, f"{f} was modified"


@pytest.mark.parametrize("name", list(FILES))
def test_load_schema_and_keys(name):
    df = load_raw(name)
    assert {"entity", "code", "year"} <= set(df.columns)
    assert not countries(df).duplicated(["code", "year"]).any()


def test_unit_type_rules():
    assert unit_type(float("nan")) == "aggregate"
    assert unit_type("OWID_WRL") == "world"
    assert unit_type("OWID_KOS") == "country"
    assert unit_type("NGA") == "country"


def test_country_filter_excludes_aggregates_keeps_kosovo():
    d = load_all()
    c = countries(d["lays"])
    assert "OWID_KOS" in set(c.code)
    assert c.code.notna().all()
    assert not c.code.str.startswith("OWID_W").any()


def test_known_facts_from_brief():
    d = load_all()
    oos = d["oos"]
    w = oos[(oos.code == "OWID_WRL") & (oos.year == 2019)].iloc[0]
    assert round((w.oos_m + w.oos_f) / 1e6, 1) == 257.0
    assert "NGA" not in set(oos.code)
    lays = countries(d["lays"]).pivot(index="code", columns="year", values="lays")
    assert (lays[2020] == lays[2018]).sum() == 20
