# Data quality and forensics report (Mission 2)

Reproduce: `scripts/m02_download_external.py` (external data), then `scripts/m02_forensics.py`, which writes
`artifacts/forensics.json`. All numbers below come from that output.

## 1. Traps in the brief: verified by code

| Trap | Verified? | Evidence |
|---|---|---|
| Aggregates mixed with countries; different regional schemes per file | Yes | OOS: 10 WB aggregates. LAYS: 11 OWID continent/income aggregates. Enrolment: 19, mixed WB/OWID. Basic: 8 OECD regions. Filtered via `learnyield.data.countries()` |
| World 2019 OOS = 257.0m (129.3m boys, 127.7m girls); SSA 102.4m, girls 54.4m vs boys 48.0m; South Asia 93.5m | Yes | tests/test_data.py and forensics |
| 2019 has 55 "country rows" | **Corrected** | 55 rows in total = 44 ISO3 countries + World + 10 aggregates (D009) |
| LAYS 2020 carried forward from 2018 for 20 countries (incl. NGA, COD, AGO, SSD) | Yes, exactly 20 | Supplied LAYS = World Bank HCI LAYS **exactly** (max abs diff 0.0, all four waves) |
| Enrolment: compute parity yourself; pre-1950 zeros; tertiary >100 | Yes | 12.3% of pre-1950 rows have a zero primary value; 128 country-years from 2000 on have tertiary GER >100 |
| Basic-education series break 2000→2010 | Yes | World 18.5% → 21.5%; SSA (OECD) 34.6% → 41.6%. World 1820 = 82.8%, 2020 = 13.0% |
| Nigeria: no OOS rows; LAYS 4.25 (2017), 5.04 (2018); no-edu 28% → 23%; no secondary NER | Yes | forensics `nga_lays`; coverage CSV |
| Drop-off is a proxy | Yes, and worse than stated | Only 80 of 187 countries have primary and secondary NER in the **same latest year**; 66 differ by more than 3 years. Drop-off is computed only from same-year pairs (157 countries; 125 with a pair from 2010 on) |
| Brief: World Bank codes `SP.PRM.TOTL`, `SP.SEC.TOTL` | **Corrected** | These are invalid in the WB API. The correct codes are `SP.PRM.TOTL.IN` and `SP.SEC.TOTL.IN` (Education Statistics database) (D014) |
| Brief: Pakistan is a peer "with better coverage" | **Corrected** | Pakistan has **no rows** in the OOS file, the same as Nigeria (D015) |

## 2. New issues found (not in the brief)

1. **Measurement goes dark where the children are.** This is the most important finding of the audit.
   - Countries with a country-level OOS figure from 2015 on sum to **71.9m, 28%** of the 2019 World
     aggregate (257.0m). With a 2010 cutoff it is **160.2m, 62%**. The rest of the aggregate comes from UIS
     regional imputation.
   - Sub-Saharan Africa: 38% visible with the 2015 cutoff (26 countries; 22 missing, incl. NGA, COD, KEN,
     TZA, UGA, SDN, AGO, SOM); 49% with 2010.
   - South Asia, using the legacy WB definition that matches the aggregate: **0.9% visible** with 2015
     (India's latest is 2013, Bangladesh 2010, Pakistan and Afghanistan none); 78% with 2010.
   - Caveat: this sets countries' latest values (various years) against a 2019 aggregate, so it is an
     approximate visibility ratio, not an exact decomposition.
2. **Missing data is not random.** The 19 countries with LAYS but no OOS data have mean LAYS **6.79**; those
   with OOS data have 8.0 or more. Countries whose OOS series ends before 2015 average LAYS **6.71**, against
   **8.42** for those with current data. Any analysis restricted to complete cases is biased toward
   better-performing systems. Every comparison reports its n, and the typology flags excluded countries.
3. **EYS 2020 is carried forward from 2018 for 80 countries** (a superset of the 20 LAYS carry-forwards).
   Lost learning years are computed as a level from the latest wave (HCI 2020, effectively 2018 for those 80
   countries) and never as a 2018→2020 trend.
4. **Region definitions changed.** Current WB metadata files Pakistan and Afghanistan under "Middle East,
   North Africa, Afghanistan & Pakistan". The supplied "South Asia (WB)" aggregate uses the older 8-country
   definition. Regional analysis must not use current labels to reproduce the file's aggregates.
5. **No-education share is integer-rounded** (97% of values). The 2015→2020 change: 113 countries fall, 53 are
   unchanged, 0 rise. Changes of ±1 point are within rounding.
6. **Negative drop-off** (secondary NER above primary) in 12 countries, up to −6.7 points (HRV 2011). This is
   plausible from age misalignment in net rates. Treat it as about 0, not as "negative leakage".
7. **OOS series jumps:** 6 cases where the count more than doubled or more than halved between consecutive
   years. SYR 2013 (×2.6) is the war and genuine. GBR 2014/2017 and FRA 2005 look like reporting artifacts.
   These are latest values only for non-priority countries, so they are left as they are and flagged.
8. **OOS rates**: 1,924 of 2,024 country-year rows join to school-age population. No rate exceeds 100%.
   Highest rates from 2010 on: NER 63% (2010) and 52% (2017), SSD 62% (2015), TCD 51% (2017), MLI 51% (2018).
9. **Nigeria has no spending-per-student data** in WDI (`SE.XPD.PRIM.PC.ZS` / `SECO`). The brief's Nigeria
   "spending waste" cannot be computed from the cited source. It is shown as a data gap (D016).
10. Spending per primary student (% of GDP per capita): 172 countries, 155 with a value from 2010 on; median
    14.3%, range 0.2–49.1. No implausible values.

## 3. External data inventory

All files are in `data/external/`, each with a `.json` sidecar (API URL, WB source database, indicator
definition, UTC download time). See also `data/external/SOURCES.md` for non-API figures.

| Indicator | Countries | Years | Use |
|---|---|---|---|
| SP.PRM.TOTL.IN, SP.SEC.TOTL.IN | 206 / 205 | 1990–2020 | OOS rate denominator (primary + secondary school age) |
| HD.HCI.EYRS | 172 | 2010, 2017, 2018, 2020 | Lost learning years = EYS − LAYS |
| HD.HCI.LAYS | 172 | same | Cross-check: identical to the supplied file |
| SE.XPD.PRIM.PC.ZS, SE.XPD.SECO.PC.ZS | 172 / 167 | 1995–2018 | Spending per student |
| NY.GDP.PCAP.CD | 214 | 1990–2024 | Converts % of GDP per capita to US$ |
| SE.PRM.UNER | 203 | 1990–2024 | Nigeria primary-age OOS: **9.07m (2023)**; 10.29m (2010) |
| WB country metadata | 217 | current | Region and income group |

## 4. Analytical eligibility

| Analysis | Eligible units | Rule |
|---|---|---|
| OOS counts and rates | 161 countries with latest ≥2010 (139 with ≥2015) | Report the year; rate = OOS / (pri + sec school-age pop), same year |
| Drop-off | 125 countries with a same-year pri/sec pair ≥2010 | Same-year pairs only; label "enrolment drop-off" |
| LAYS level | 167 with real 2017 or 2018 (174 incl. carry-forward) | Latest real value |
| LAYS change 2017→2018 | 157 | Real waves only. 2020 is excluded where carried forward |
| Lost learning years | 172 | HCI EYS − LAYS, same wave |
| Gender parity | per level, latest ≥2010 | F ÷ M; tertiary is gross |
| No-education | 166 (2015, 2020) | Integer-rounded |
| Full leakage profile (typology) | 103 | Excluded countries listed; coverage bias reported |

## 5. Leakage-risk register (for any modelling)

| Risk | Mitigation |
|---|---|
| LAYS 2020 = 2018 duplicates | Use one real value per country |
| Lost years and share of schooling wasted are functions of LAYS | Never a feature in LAYS prediction |
| EYS contains enrolment information | Mark it as a "near-identity" feature in any LAYS model, and test with and without it |
| Repeated country-years | Leave-countries-out CV only |

## 6. Limitations inventory

- Out-of-school figures for the largest populations (Nigeria, India, Pakistan, DR Congo, etc.) are absent or
  stale. Aggregates are UIS-modelled.
- Drop-off is a cross-sectional enrolment difference, not a cohort dropout rate.
- LAYS is available for two real recent waves. It assumes harmonised test scores, with country test vintages
  that vary (HCI methodology).
- All data are national averages, so there is no sub-national or within-country inequality except by sex.
- Spending data end in 2018 and are missing for Nigeria.
