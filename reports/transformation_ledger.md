# Transformation ledger (Mission 4)

Code: `src/learnyield/build.py`. Outputs: `data/processed/country_latest.{parquet,csv}` (209 countries ×
62 columns), `oos_panel.parquet`, `enrol_panel.parquet`. Tests: `tests/test_build.py`.

| # | Step | Input | Rule | Why |
|---|---|---|---|---|
| T1 | Rename columns | all raw files | Long OWID names → short (`oos_m`, `pri_f`, `lays`…) | Readability; schema check fails loudly if a column is missing |
| T2 | Country filter | all raw files | Keep rows with an ISO3 code; drop aggregates; keep `OWID_KOS`; `OWID_WRL` kept separately as World | Brief §4 |
| T3 | Kosovo mapping | WB files | `XKX` → `OWID_KOS` | WB and OWID use different codes |
| T4 | WB aggregate removal | WB files | Drop the 79 codes whose WB region is "Aggregates" | WB aggregates have 3-letter codes too |
| T5 | OOS total | oos | `oos = oos_m + oos_f`; `girls_share_oos = oos_f / oos` | |
| T6 | OOS rate | oos + SP.PRM.TOTL.IN + SP.SEC.TOTL.IN | `oos / (pop_pri + pop_sec)`, **same year**; NaN if no population (pop data end 2020) | Counts → rates (brief §6) |
| T7 | OOS latest | oos panel | Latest year with both sexes, any year; `oos_visible` = year ≥2015, `oos_recent` = year ≥2010 | Analyses filter on these flags explicitly |
| T8 | Enrolment window | enrol | Years ≥2000 only | Pre-1950 reconstructions; brief §4 |
| T9 | Level averages | enrol | `pri = (pri_f + pri_m)/2` (unweighted) | No sex-specific school-age population in the data. Sex ratios are near 1, so the bias is small |
| T10 | Parity | enrol | `gpi = female / male` per level; tertiary uses gross ratios | Brief §5E |
| T11 | Latest per level | enrol | Latest year ≥2010 with both sexes, separately per level | Brief recency cut-off |
| T12 | Parity baseline | enrol | Earliest year in 2000–2004 with both sexes | "Change since 2000" |
| T13 | Drop-off | enrol | `dropoff = pri − sec` from the **latest same-year pair ≥2010** (125 countries) | Only 80/187 countries share a latest year (D017) |
| T14 | LAYS latest | lays | 2020 if not carried forward, else 2018, else 2017; `lays_year` records which | 20 carry-forwards (brief §4) |
| T15 | LAYS change | lays | 2018 − 2017, real waves only | Carry-forward excluded |
| T16 | Lost learning years | lays + HD.HCI.EYRS | `eys_2020 − lays_2020` (same HCI wave); `waste_share = lost / eys` | Brief §8; supplied LAYS = HCI LAYS (D018) |
| T17 | No-education | basic | 2015, 2020, and their difference | Country-level only; regional series has a break |
| T18 | Spending in US$ | SE.XPD.*.PC.ZS × NY.GDP.PCAP.CD | Latest year ≥2010, GDP per capita (current US$) of **the same year** | % of GDP per capita → US$ per student |
| T19 | School-age population growth | SP.*.TOTL.IN | 2020 / 2010 − 1 | Sustainability-literacy reach (brief §8) |
| T20 | Full profile | derived | `oos_recent` & LAYS & drop-off & no_edu_2020 → **94 countries** | Typology eligibility. Smaller than the Mission 1 count (103) because drop-off now needs same-year pairs |
