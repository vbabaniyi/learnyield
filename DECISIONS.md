# DECISIONS: LearnYield decision log

| ID | Date | Decision | Rationale | Type |
|---|---|---|---|---|
| D001 | 2026-11-28 | Deadline assumed 2026-11-29 ~23:00 local | The brief has a placeholder; the user said "assume 24h from now" | ASSUMED (user) |
| D002 | 2026-11-28 | Title slide: Team "Snickers", member Victor Babaniyi | User answer | USER |
| D003 | 2026-11-28 | Authorised to create a public GitHub repo with `gh` and push | User answer; required by the rules | USER |
| D004 | 2026-11-28 | Score against the organiser criteria (Day 1 ×6, Day 2 ×5), not the Master Mission's 7 generic ones | The brief is authoritative over the Master Mission | CONFLICT (brief wins) |
| D005 | 2026-11-28 | No judging weights are published; use provisional equal weights and test sensitivity | Master Mission §22 | ASSUMED |
| D006 | 2026-11-28 | Python 3.12 venv, not the default 3.15 | Wheel availability; Streamlit Community Cloud supports 3.12 | TECH |
| D007 | 2026-11-28 | Causal inference and survival analysis are N/A; ML only "light" | brief §12; observational country aggregates | CONFLICT (brief wins) |
| D008 | 2026-11-28 | Deck built as slides and compiled to one PDF of 12 slides or fewer | Original asks for "PowerPoint slides" and a "single, compiled PDF" | RULE |
| D009 | 2026-11-28 | Brief profile discrepancy: 2019 out-of-school has 55 rows in total (44 ISO3 countries + World + 10 WB aggregates), not "55 country rows" | Profiling script; the brief's advice ("use each country's latest year") stands | DATA |
| D010 | 2026-11-28 | The brief's "104 countries in all four files with recent data" doesn't match my counts: 134 ISO3 in all 4 (any year), 122 with any row from 2010 on. The definition will be fixed in Mission 1 and the coverage of every comparison stated | Profiling script | DATA |
| D011 | 2026-11-28 | data/raw protected by the OS read-only flag (primary) plus `Edit(/data/raw/**)` deny | The docs say deny rules don't cover subprocess writes | TECH |
| D012 | 2026-11-28 | The brief's "104" reproduces under: OOS ≥2015, LAYS 2020, secondary ≥2015, no-edu 2020. The typology uses a 103-country full-profile set (OOS, pri and sec ≥2010, LAYS, no-edu 2020); every comparison states its n | m01 script output | DATA |
| D013 | 2026-11-28 | Paradigm: descriptive/diagnostic, clustering typology, transparent ranking index, scenario impact ranges; light LAYS prediction only if it beats baseline | Manifest; no target, observational data | METHOD |
| D014 | 2026-11-28 | School-age population codes corrected to SP.PRM.TOTL.IN / SP.SEC.TOTL.IN | The brief's SP.PRM.TOTL / SP.SEC.TOTL are invalid in the WB API (checked 2026-11-28) | DATA (brief corrected) |
| D015 | 2026-11-28 | Pakistan is not a "better-covered" peer: no OOS rows. Kept as a peer for LAYS, no-edu and parity only | Coverage CSV | DATA (brief corrected) |
| D016 | 2026-11-28 | Nigeria spending waste is not computed: no WDI spending-per-student data. Shown as a data gap, not estimated | WDI API returned no NGA values | DATA |
| D017 | 2026-11-28 | Drop-off uses same-year primary/secondary NER pairs only | Only 80/187 countries share a latest year | METHOD |
| D018 | 2026-11-28 | Lost learning years = HCI EYS − LAYS for the same HCI wave (latest: 2020, carried forward for 80 countries); never as a trend | Supplied LAYS identical to HCI | METHOD |
| D019 | 2026-11-28 | Legacy 8-country South Asia definition used to reconcile with the supplied "South Asia (WB)" aggregate | WB reclassified AFG and PAK | DATA |
| D020 | 2026-11-28 | Candidate flagship: "the data goes dark where the children are". Only 28% (≥2015) / 62% (≥2010) of the 2019 World OOS total is backed by recent country figures; South Asia 0.9% with 2015 | forensics `oos_visibility` | FINDING (exploratory) |
| D021 | 2026-11-28 | The project agents in .claude/agents/ load only at session start, so in this session the critic and verifier run as general-purpose agents given the same instructions verbatim | Agent type 'source-verifier' not found mid-session | TECH |
| D022 | 2026-11-28 | Full-profile set is 94 countries (same-year drop-off pairs), superseding the 103 in D012 | build.py T20 | DATA |
| D023 | 2026-11-28 | v1 flagship (visibility / "data goes dark") REJECTED after the independent critic: WDI/UIS primary-age data cover 51 of 70 "invisible" countries; the 28% figure is cutoff-dependent and driven by India's 2013 value. Adopted v2 flagship: the 14-year yield decomposition (14 = LAYS + (EYS − LAYS) + (14 − EYS)), presented as an accounting identity | review/critic_m3.md; review/review_resolution.md | FINDING / METHOD |
| D024 | 2026-11-28 | Withdrawn as discoveries: the "access–quality trap" (mechanical: LAYS = EYS·HLO/625) and the gender "reversal" (fails at World level) | Critic C5, M1; HLO identity checked independently | FINDING |
| D025 | 2026-11-28 | Child weights = WB school-age population, 2020 or the latest year from 2010 (169/172 HCI countries) | build.py | METHOD |
| D026 | 2026-11-28 | All text I/O passes encoding="utf-8". A cp1252 default truncated a report to 0 bytes; it was restored from git | Incident | TECH |
| D027 | 2026-11-28 | Material factors verified (data/external/SOURCES.md): 2.71 kg CO2e per paperback (Wells et al. 2012); textbook price benchmark US$4–6 (World Bank 2008, secondary); textbook life 6–8 years at secondary. Textbook weight UNVERIFIED, so no paper-tonnage estimate | Source-verifier agent | DATA |
| D028 | 2026-11-28 | Nigeria OOS range: UIS/GEM VIEW 20m (ages 6–18, Sept 2022 release; 13m in 2010); VIEW primary-age 9.6m (2020); WDI/UIS primary-age 9.07m (2023); ministry "just under seven million" (Jan 2020, secondary source: New Telegraph 15 Sept 2022). Never merged into one series | SOURCES.md | DATA |
| D029 | 2026-11-28 | Two chart titles corrected before publishing: Nigeria does NOT have the largest quality leak among its peers (Ghana 6.2 > Nigeria 5.2); no South Asian country is among the 20 largest OOS populations with 2015+ data | Title-vs-data check | QA |
| D030 | 2026-11-28 | Chart system: dataviz reference palette; leak colours blue/aqua/orange validated all-pairs (CVD ΔE 12.6). Orange and aqua are below 3:1 contrast, so direct labels are always present. Girls/boys use violet/aqua, not pink/blue | Palette validator output | DESIGN |
| D031 | 2026-11-28 | Headline changed to H2 ("the leak type depends on development", robust in 9/9 variants). The World-level "quality > enrolment" claim is stated for ages 6–17 (robust, CI 1.05–2.27), always next to the ages 4–17 version (fragile: fails without IND/CHN and under a 20% HLO stress). The 6–17 framing was chosen AFTER seeing results; disclosed as such | m06_robustness.csv | FINDING (post-hoc disclosed) |
| D032 | 2026-11-28 | LAYS 2017→2020: reported as a null result (median −0.05, CI −0.16 to +0.06), not "learning fell" | Wilcoxon p=0.11 | FINDING |
| D033 | 2026-11-28 | Spending vs income: "data cannot separate them" (corr 0.95; no CV gain; wide CI). No claim that spending doesn't matter | H6 | FINDING |
| D034 | 2026-11-28 | Pre-primary indicator SE.PRE.ENRR added to the external downloads (sensitivity only) | Mission 6 | DATA |
| D035 | 2026-11-29 | Prediction (light): simplest adequate model = OLS on log GDP + enrolment (CV MAE 0.66, n=88). Trees never beat it; spending adds no clear value. Saved as a benchmark only, not used for allocation | m07 results | METHOD |
| D036 | 2026-11-29 | Typology k=4 (most stable of 4–6: ARI p10 0.70); names from explicit ordered rules (an automatic naming bug produced "On track" for a 35%-quality-leak cluster and was fixed) | m10 | METHOD / QA |
| D037 | 2026-11-29 | Priority index default weights 0.35/0.35/0.15/0.15 are a value judgement; robustness via 2,000 Dirichlet weightings. Action tiers use top-20 survival ≥80% / ≥30% | decision.py | METHOD |
| D038 | 2026-11-29 | Materials scenario: a 1-year single-use baseline was replaced with an explicit baseline-life assumption (3/2/1 y), because the original overstated savings. Only price and CO2e factor are sourced | Self-review | QA |
| D039 | 2026-11-29 | 40 countries are unranked (no HCI learning data or weights), incl. Somalia, Eritrea, Djibouti, Guinea-Bissau, Syria. Shown as "Unranked: no learning data", never as tier 5 | m12 | RESPONSIBLE-AI |
| D040 | 2026-11-29 | App reuses the validated Plotly chart system (st.plotly_chart, theme=None), though the Streamlit guidance prefers Vega for new charts. One library across app, report and slides; the theme is locked to light because the figures draw on a white surface | Streamlit skill charts.md allows existing Plotly figures | TECH |
| D041 | 2026-11-29 | App: 6 pages (Overview, Country explorer, Where to act first, Nigeria spotlight, Impact scenarios, Evidence and methods); precomputed artifacts only; shareable ?country= deep links; unranked countries never shown as "not a priority" | Brief §7, §10; Mission 12 | PRODUCT |
| D042 | 2026-11-29 | Removed an unsourced explanation of why the Nigeria estimates differ (Qur'anic schooling, absenteeism). Only the age-range and method differences are stated | Never fabricate | QA |
