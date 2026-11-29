# LearnYield: turn school years into learning, not waste

**Team Snickers · Victor Babaniyi · Education track · SDG 12 (Responsible Consumption and Production)**

LearnYield is a decision-support tool for education ministries, donors and NGOs deciding where to put limited
money and learning materials. For each country it shows:

1. **where school years leak**: children not enrolled, or children in school who aren't learning;
2. **who is left behind**: girls or boys, at which level;
3. **where to act first and how**: a priority rank with its uncertainty, a matched intervention, and the
   learning, money and materials that action could recover (as clearly labelled scenarios).

> **Live app: [learnyield.streamlit.app](https://learnyield.streamlit.app)** · Nigeria spotlight: [learnyield.streamlit.app/nigeria](https://learnyield.streamlit.app/nigeria) · **Pitch deck:** [`presentation/LearnYield_pitch.pdf`](presentation/LearnYield_pitch.pdf)

## The finding in one picture

Every child could spend up to **14 years** in school between ages 4 and 17. Using World Bank Human Capital Index
data for 172 countries, LearnYield splits those years exactly:

```
14 = years that become learning (LAYS)  +  years in school without learning (EYS − LAYS)  +  years not enrolled (14 − EYS)
```

![Decomposition by income group](reports/figures/F1_decomp_income.png)

- **The 257 million out of school are half the story.**
  - Child-weighted across 169 countries (1.49bn school-age children), years lost to low learning are
    **0.7–1.3×** the years lost to non-enrolment.
  - Low learning is measured against a test benchmark, so the ratio depends on the standard. It ranges from 2.0
    to 3.8 years against 2.9 years not enrolled across standards of 500–625.
- **In low-income countries, non-enrolment is the larger leak under every standard tested** (95–100% of them).
  Getting children into school comes first there.
- **Elsewhere, which leak is larger depends on the learning standard.** So the app shows both leaks, lets the
  planner choose the standard, and matches interventions using a stable four-type leak typology.
- **Nigeria** has no rows in the standard global out-of-school dataset. Published estimates range from about 7m
  to 20m, depending on age range and method.
  - It loses **5.2 years to low learning and 3.8 to non-enrolment** (2018 data). The split flips with its 2017
    HCI enrolment estimate.
  - So both leaks need action: foundational learning **and** access.
- **The five most robust priority countries** (in the top 20 in ≥80% of weightings under each of four weighting
  schemes): Angola, Mali, Niger, Nigeria, Yemen.

The split is an accounting identity on HCI components: it shows where years are lost, not why. No causal claims
are made. The income pattern largely follows from how the HCI is built, so it is offered as a transparent triage
rule. Two independent critic reviews shaped these claims. See
[`reports/statistical_findings.md`](reports/statistical_findings.md) and
[`review/review_resolution.md`](review/review_resolution.md).

## Repository map

| Path | Contents |
|---|---|
| `app/` | Streamlit app: `Home.py` (entry point), `app_pages/` (6 pages), `services/` (cached data access) |
| `src/learnyield/` | Analysis package: loading (`data.py`), external downloads (`external.py`), harmonisation (`build.py`), analyses (`analysis.py`), decision layer (`decision.py`), charts (`viz.py`) |
| `scripts/` | One script per research mission; `run_pipeline.py` regenerates everything |
| `data/raw/` | The four supplied Our World in Data CSVs, **unchanged** (read-only; SHA-256 in `data/metadata/raw_hashes.json`) |
| `data/external/` | World Bank API downloads, each with a `.json` provenance sidecar (URL, source, timestamp); `SOURCES.md` lists the verified non-API figures |
| `data/processed/` | Analysis-ready tables (`country_latest`, `decision_table`, panels) |
| `models/` | Trained models: `typology.joblib` (k-means leak typology), `lays_model.joblib` (benchmark regression) |
| `reports/` | Proposal, methodology and findings reports, charts (`figures/`) |
| `review/` | Independent critic reviews and the resolution ledger |
| `presentation/` | Pitch deck (PDF), script, demo guide, likely questions |
| `tests/` | 31 automated tests: data integrity, transformations, decision logic, app pages |

## Run it locally

Requires Python 3.11 or newer (developed on 3.12).

```bash
python -m venv .venv
# Windows: .venv\Scripts\python.exe   ·   macOS/Linux: .venv/bin/python
.venv/Scripts/python.exe -m pip install -r requirements.txt

.venv/Scripts/python.exe -m streamlit run app/Home.py      # the app (uses the committed processed data)
.venv/Scripts/python.exe -m pytest                         # 31 tests
```

Regenerate every analytical artifact from the raw and external data:

```bash
.venv/Scripts/python.exe scripts/run_pipeline.py              # uses the cached external downloads
.venv/Scripts/python.exe scripts/run_pipeline.py --download   # also re-downloads World Bank data first (needs internet)
```

The predictive experiment (`m07_prediction.py`) takes about 10 minutes; everything else takes seconds. Static
chart export needs `kaleido` (`pip install kaleido`) and a local Chrome.

## Deployment

The app is deployed on **Streamlit Community Cloud** straight from this public repository:

1. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
2. **Create app → Deploy a public app from GitHub**, then choose this repository and branch `main`.
3. Set **Main file path** to `app/Home.py`.
4. Under **Advanced settings**, choose Python 3.12. No secrets are needed: all data is public and committed.
5. Deploy. Streamlit installs `requirements.txt` and reads the theme from `.streamlit/config.toml`.

The app reads only precomputed files in `data/processed/`, `artifacts/` and `models/`. It never downloads data or
retrains models at runtime, so it starts fast and works the same way in a live demo. If those files are
missing, it shows a clear error telling you to run the pipeline.

Continuous integration (`.github/workflows/ci.yml`) runs the test suite on every push.

## Data and sources

| Source | Use |
|---|---|
| Supplied: Our World in Data extracts of UNESCO UIS, World Bank HCI and Wittgenstein/OECD data (4 CSVs) | Out-of-school counts, LAYS, enrolment by sex, share with no formal education |
| World Bank API: `SP.PRM.TOTL.IN`, `SP.SEC.TOTL.IN` (school-age population) | Out-of-school rates; child weights |
| World Bank API: `HD.HCI.EYRS`, `HD.HCI.LAYS` (Human Capital Index) | Expected years of school (the supplied LAYS equals HCI LAYS exactly) |
| World Bank API: `SE.XPD.PRIM.PC.ZS`, `SE.XPD.SECO.PC.ZS`, `NY.GDP.PCAP.CD` | Spending per student in US$ |
| World Bank API: `SE.PRM.UNER`, `SE.PRE.ENRR`; country metadata | Nigeria primary-age estimate; pre-primary sensitivity; region and income group |
| UNESCO UIS / GEM Report (World Education Blog, 1–2 Sept 2022) | Nigeria 20m (ages 6–18) and 9.6m (primary age) estimates |
| World Bank Working Paper 126 (2008) | Textbook price (US$4–6) and achievable book life with reuse (6–8 years, secondary). Book life without reuse is an assumption |
| Wells et al. (2012), *Journal of Industrial Ecology* 16(2) | 2.71 kg CO₂e per printed book |

The download script records every URL and access date. Two indicator codes in the original brief
(`SP.PRM.TOTL`, `SP.SEC.TOTL`) do not exist in the World Bank API, so the correct `.IN` codes are used. Every
chart carries the footer *"Source: Our World in Data / World Bank (see README). LearnYield analysis."*

## Method in brief

- **Data forensics:**
  - aggregates filtered and the ISO3 join checked;
  - LAYS carried forward for 20 countries (and EYS for 80) excluded from trends;
  - enrolment drop-off taken only from same-year primary and secondary pairs.

  See `reports/data_quality_report.md`.
- **Flagship:** the 14-year decomposition, with a learning-standard sensitivity (625/575/550/500) and a robustness grid of 9 variants (weighting, India/China, carry-forwards,
  HCI wave, pre-primary adjustment, measurement-error stress), bootstrap CIs and Holm-corrected tests.
- **Typology:** k-means on access, retention and quality leaks; k = 4 chosen by bootstrap stability.
- **Priority index:** scale, severity and gender gap (stagnation optional, off by default), percentile-ranked, with adjustable weights. Action tiers come from rank
  survival across 2,000 random weightings, not from one set of weights.
- **Prediction check:** linear regression beats random forests and gradient boosting (cross-validated). Spending
  adds no information beyond income. The model is used only as a benchmark.
- **Responsible use:**
  - 40 countries with no learning data are listed as *unranked*, never as "not a priority";
  - gender gaps against either sex count;
  - the tool supports human decisions, it does not automate allocation.

## Limitations

- National averages only, with no sub-national detail.
- The decomposition attributes lost years but does not explain them.
- Enrolment drop-off is a cross-sectional proxy, not a dropout rate.
- Impact figures are scenarios. Only textbook price and CO₂e per book are sourced.
- Full list: `reports/responsible_ai.md` and the app's *Evidence and methods* page.

## Reproducibility and integrity

- Raw files are never modified. Tests check their SHA-256 hashes.
- External data are downloaded by script with provenance.
- Two independent critic reviews were run; the first one led to replacing the original thesis. See
  `review/review_resolution.md`.
- Every significant decision is logged in `DECISIONS.md`.
