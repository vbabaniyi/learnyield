# Dataset intelligence (Mission 1)

Machine-readable version: `artifacts/dataset_manifest.json` (built by `scripts/m01_dataset_intelligence.py`).
Per-country coverage: `data/metadata/coverage_by_country.csv`. Raw hashes: `data/metadata/raw_hashes.json`.

## What the data is

Four Our World in Data extracts of public country-level statistics. Observation unit: **country-year (ISO3)**.
No personal data. Sex is the only sensitive attribute, and it appears only as country aggregates.

| Key | File | Rows | ISO3 countries | Country years | Structure |
|---|---|---|---|---|---|
| `oos` | out_of_school_children.csv | 2,580 | 181 (+World, +10 WB aggregates) | 1970–2019 | Unbalanced panel; **counts** by sex |
| `lays` | learning_adjusted_years.csv | 637 | 174 (incl. Kosovo) | 2010 (103), 2017 (157), 2018 (167), 2020 (174) | 4 waves; 2020 carried forward from 2018 for 20 countries |
| `enrol` | gender_edu_gap.csv | 9,228 | 207 | 1820–2021 | Long panel; net enrolment rates (primary, secondary) and gross tertiary ratio by sex |
| `basic` | basic_edu_share.csv | 468 | 166 | 2015 and 2020 only | Country cross-section; regional and World series back to 1820 |

There are no duplicate (code, year) keys in any file. The files have no key hierarchy: they join 1:1 on `code`
for latest-value cross-sections.

## Coverage: why "how many countries" depends on the question

| Definition | Countries |
|---|---|
| Appears in all four files (any year) | 134 |
| Has at least one row from 2010 on in all four files | 122 |
| Out-of-school ≥2010, LAYS 2020, secondary ≥2010, no-education 2020 | 122 |
| **As above, plus primary ≥2010 (the full leakage profile: access + retention + quality)** | **103** |
| Out-of-school ≥2015, LAYS 2020, secondary ≥2015, no-education 2020 | 104 (this reproduces the brief's figure) |

Single-measure coverage: out-of-school latest ≥2010: 161 · real LAYS (2017 or 2018): 167 · primary ≥2010: 153 ·
secondary ≥2010: 166 · tertiary ≥2010: 180 · no-education 2015 and 2020: 166.

**Rule adopted:** every comparison states its own n. The leakage typology uses the 103-country full-profile
set, and Mission 2 tests whether the excluded countries differ systematically.

## Analytical paradigm (selected by evidence)

- **Selected:** descriptive and diagnostic analysis (Q1, Q2); a clustering typology (Q1); a transparent
  ranking index with weight-sensitivity testing (Q3); scenario-based impact ranges (prescriptive, not causal).
- **Secondary:** a light predictive check (LAYS from enrolment and spending, leave-countries-out CV). It is
  reported only if it clearly beats the baseline (brief §9.4).
- **Rejected:**
  - Causal inference: observational country aggregates with no identification strategy.
  - Forecasting: LAYS has only two real recent waves.
  - Classification: there is no labelled outcome.

## Leakage and validity risks noted

1. LAYS 2020 = 2018 for 20 countries (incl. NGA, COD, AGO, SSD). Treat these as 2018 values and never as
   "no change".
2. Lost learning years (EYS − LAYS) is computed from LAYS. No model of LAYS may use it as a feature.
3. Repeated country-years mean any CV must hold out whole countries.
4. Out-of-school figures are counts. Rates need school-age population (external, Mission 2).
