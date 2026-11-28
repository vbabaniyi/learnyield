"""Mission 2: download the external World Bank data listed in brief.md section 6. Pass --force to refresh."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from learnyield.external import INDICATORS, fetch, fetch_aggregate_codes, load

force = "--force" in sys.argv
agg = fetch_aggregate_codes(force)
from learnyield.external import fetch_country_meta
print(len(fetch_country_meta(force)), "countries with WB region/income")
print(f"{len(agg)} WB aggregate codes")
for code, why in INDICATORS.items():
    fetch(code, force=force)
    c = load(code)
    print(f"{code:20s} countries={c.code.nunique():4d} years={c.year.min()}-{c.year.max()}  {why}")
