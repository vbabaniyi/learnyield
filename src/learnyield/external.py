"""Download World Bank indicators (WDI, Education Statistics, Human Capital Index) via the public v2 API.

Every file is saved under data/external/ with a JSON sidecar recording the URL, source database,
indicator name and download timestamp. Downloads are skipped if the file exists (use force=True to refresh).
"""
from __future__ import annotations

import json
from datetime import datetime, timezone

import pandas as pd
import requests

from .paths import EXTERNAL

API = "https://api.worldbank.org/v2"
WB_TO_OWID = {"XKX": "OWID_KOS"}  # Kosovo: World Bank code -> OWID code used in the supplied files
HEADERS = {"User-Agent": "learnyield-research-script/0.1"}

# code -> purpose (brief.md section 6; codes verified against the API on 2026-11-28)
INDICATORS = {
    "SP.PRM.TOTL.IN": "School-age population, primary (out-of-school rate denominator)",
    "SP.SEC.TOTL.IN": "School-age population, secondary (out-of-school rate denominator)",
    "HD.HCI.EYRS": "Expected years of school, HCI (lost learning years = EYS - LAYS)",
    "HD.HCI.LAYS": "LAYS, HCI (cross-check of the supplied OWID LAYS file)",
    "SE.XPD.PRIM.PC.ZS": "Government expenditure per student, primary (% of GDP per capita)",
    "SE.XPD.SECO.PC.ZS": "Government expenditure per student, secondary (% of GDP per capita)",
    "NY.GDP.PCAP.CD": "GDP per capita (current US$), converts % of GDP per capita into US$",
    "SE.PRM.UNER": "Children out of school, primary (UIS via WDI), Nigeria primary-age estimate",
    "SE.PRE.ENRR": "Pre-primary gross enrolment ratio (sensitivity: share of the enrolment leak at ages 4-5)",
}


def indicator_meta(code: str) -> dict:
    r = requests.get(f"{API}/indicator/{code}", params={"format": "json"}, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return r.json()[1][0]


def fetch(code: str, force: bool = False, date: str = "1990:2024") -> pd.DataFrame:
    EXTERNAL.mkdir(parents=True, exist_ok=True)
    out = EXTERNAL / f"wb_{code}.csv"
    if out.exists() and not force:
        return pd.read_csv(out)
    meta = indicator_meta(code)
    src = meta["source"]["id"]
    url = f"{API}/country/all/indicator/{code}"
    params = {"format": "json", "per_page": 30000, "date": date, "source": src}
    r = requests.get(url, params=params, headers=HEADERS, timeout=120)
    r.raise_for_status()
    payload = r.json()
    if len(payload) < 2 or payload[1] is None:
        raise RuntimeError(f"{code}: empty response {payload[:1]}")
    if payload[0].get("pages", 1) > 1:
        raise RuntimeError(f"{code}: paginated response; raise per_page")
    rows = [
        {"code": d["countryiso3code"] or None, "wb_id": d["country"]["id"], "entity": d["country"]["value"],
         "year": int(d["date"]), "value": d["value"]}
        for d in payload[1]
    ]
    df = pd.DataFrame(rows)
    df.to_csv(out, index=False)
    sidecar = {
        "indicator": code, "name": meta["name"], "source_id": src, "source": meta["source"]["value"],
        "source_note": meta.get("sourceNote"), "source_organization": meta.get("sourceOrganization"),
        "url": r.url, "downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "rows": len(df), "non_null": int(df.value.notna().sum()),
    }
    (EXTERNAL / f"wb_{code}.json").write_text(json.dumps(sidecar, indent=2), encoding="utf-8")
    return df


def load(code: str) -> pd.DataFrame:
    """Country rows only (ISO3 present; WB aggregates have ISO3-like codes but are filtered via region metadata)."""
    df = pd.read_csv(EXTERNAL / f"wb_{code}.csv")
    df["code"] = df["code"].replace(WB_TO_OWID)
    agg = set(json.loads((EXTERNAL / "wb_aggregates.json").read_text(encoding="utf-8")))
    return df[df.code.notna() & ~df.code.isin(agg)].dropna(subset=["value"])


def fetch_aggregate_codes(force: bool = False) -> list[str]:
    """World Bank region/income aggregates carry 3-letter codes too; list them so they can be excluded."""
    out = EXTERNAL / "wb_aggregates.json"
    if out.exists() and not force:
        return json.loads(out.read_text(encoding="utf-8"))
    r = requests.get(f"{API}/country", params={"format": "json", "per_page": 400}, headers=HEADERS, timeout=60)
    r.raise_for_status()
    agg = sorted(c["id"] for c in r.json()[1] if c["region"]["value"] == "Aggregates")
    out.write_text(json.dumps(agg), encoding="utf-8")
    return agg


def fetch_country_meta(force: bool = False) -> pd.DataFrame:
    """ISO3 -> World Bank region and income group (for income-group comparisons and regional sums)."""
    out = EXTERNAL / "wb_countries.csv"
    if out.exists() and not force:
        return pd.read_csv(out).replace({"code": WB_TO_OWID})
    r = requests.get(f"{API}/country", params={"format": "json", "per_page": 400}, headers=HEADERS, timeout=60)
    r.raise_for_status()
    rows = [{"code": c["id"], "entity": c["name"], "region": c["region"]["value"].strip(), "income": c["incomeLevel"]["value"].strip()}
            for c in r.json()[1] if c["region"]["value"] != "Aggregates"]
    df = pd.DataFrame(rows)
    df.to_csv(out, index=False)
    (EXTERNAL / "wb_countries.json").write_text(json.dumps({"url": r.url, "downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "rows": len(df)}, indent=2), encoding="utf-8")
    return df
