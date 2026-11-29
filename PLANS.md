# PLANS: LearnYield mission tracker

Deadline (ASSUMED): **2026-11-29 ~23:00 local**. Started 2026-11-28 ~23:00. ★ = brief-mandated deliverable; never cut.
Status: TODO / IN PROGRESS / DONE / N/A. Evidence lives in `reports/`, `artifacts/` and `review/`.

| # | Mission | Applies | Status | Acceptance criteria |
|---|---|---|---|---|
| 0 | Competition intelligence and environment | Yes | DONE | `reports/competition_brief.md` with every item VERIFIED/ASSUMED; raw data read-only and hashed; venv, settings, agents and git in place |
| 1 | Dataset intelligence and paradigm selection | Yes | DONE | `artifacts/dataset_manifest.json` plus `reports/dataset_intelligence.md`; coverage counts reproduced by code; paradigm chosen with justification |
| 2 | Data forensics and quality; external data download | Yes | DONE | `reports/data_quality_report.md` (traps verified by code, coverage matrix, leakage/limitations register); external WDI/HCI data downloaded by script with URL and date; indicator codes verified |
| 3 | Research question discovery (critic review) | Yes | DONE (v1 flagship rejected by critic, v2 adopted) | 10 or more candidate questions scored; flagship plus 2–3 supporting; differentiation matrix; scientific-critic review resolved |
| 4 | Harmonisation and analytical tables | Yes | DONE | `data/processed/country_panel.parquet` and `country_latest.parquet` built by a tested pipeline; transformation ledger |
| 5 | Discovery EDA: brief analyses A–E ★ | Yes | DONE | Each of the 10 analyses in brief §5 has a number, a labelled chart and a footer; insight register |
| 6 | Statistical investigation | Yes | DONE | Bootstrap CIs for headline numbers; associations tested with stated n; null results reported |
| 7 | Predictive baseline | Light | DONE | Baseline for LAYS from enrolment and spending, with country-level holdout CV |
| 8 | ML benchmarking | Light | DONE | One regularised linear model and one tree model vs baseline; reported only if it clearly beats the baseline (brief §9.4) |
| 9 | Feature ablation / information value | Light | DONE | Does adding spending improve LAYS prediction over enrolment alone? |
| 10 | Uncertainty and decision intelligence ★ | Yes | DONE | Waste estimates (learning, spending, retention, materials) as low/central/high; uncertainty-to-action tiers |
| 11 | Differentiators: typology, priority index, matcher ★ | Yes | DONE | Clustering with stability (bootstrap ARI); priority index with adjustable weights and rank-sensitivity test; rule-based intervention matcher; Nigeria spotlight ★ |
| 12 | Robustness and responsible AI (critic review) | Yes | DONE (critic: 2 critical, 11 major resolved) | Fragility of rankings to weights, imputation and coverage; coverage-bias audit (who is missing); critic review resolved |
| 13 | Visualisation and storytelling | Yes | DONE (charts revised after critics; signature: F1, F2, P1) | Signature chart(s); consistent palette; all charts carry the footer |
| 14 | Streamlit app ★ | Yes | DONE | Overview, country explorer, priority map, Nigeria spotlight, impact page; a planner gets the answer in under 2 minutes |
| 15 | Integration, deployment, testing ★ | Yes | DONE (live: learnyield.streamlit.app; CI green) | pytest green; app smoke test (AppTest); public GitHub repo; Streamlit Cloud deploy steps |
| 16 | Adversarial review (critic) | Yes | DONE (3 reviews resolved; open: app URL + video = participant) | Fresh-context critic on the evidence packet; second-model (sonnet) review; resolution ledger |
| 17 | Presentation and judging simulation ★ | Yes | DONE (judge sim Day-1 5–8/10; open: app URL on slides) | PDF of 12 slides or fewer with team/member on the title slide; script for 8–9 minutes; likely-questions sheet; judge simulation |
| 18 | Final substantive improvements | Yes | DONE (improvements driven by 3 review rounds; register = review/review_resolution.md) | Improvement register; top fixes applied |
| 19 | Submission verification ★ | Yes | DONE except participant items (demo video, portal upload); fresh-clone rerun not completed (host memory) | Clean-clone pipeline run; tests; links public; checklist |

Not applicable (brief §12): causal inference (observational country aggregates; no identification strategy)
and survival analysis (no time-to-event data). Extended ML benchmarking is reduced to Missions 7–9 "Light".
