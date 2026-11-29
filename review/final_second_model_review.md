# Second-model review of the final LearnYield submission

Scope: packet review/evidence_packet_final/README.md. I did not open any review/final_* file, PLANS.md or DECISIONS.md.
Checks used data/processed/*.csv, data/raw/*.csv and artifacts/*.json. pytest: 31 passed.

## A. Numbers re-derived (reproduced unless noted)

| Claim (slide) | Re-derivation | Result |
|---|---|---|
| 3.8 y low learning / 2.9 y not enrolled, 169 countries, 1.49bn children (s2) | child-weighted mean of leak_quality and leak_enrolment on pop_school_w: 3.804 / 2.850, n=169, 1.487bn | yes (2.850 displayed as 2.9) |
| 257m, 375m (2000), 278m (2010) (s2) | m05 B3: 257.0 / 375.4 / 278.5 | yes |
| Nigeria has no rows in the OOS file (s3) | absent from the 192 entities in out_of_school_children.csv | yes |
| Nigeria LAYS 5.0, 5.2 lost, 3.8 not enrolled, NER 58 vs 70 (year 2010), GPI 0.83, no-edu 28 to 23, pop +34% | country_latest NGA: 5.04, 5.15, 3.81, 58.1/69.9, 0.831, 28/23, 0.340 | yes |
| Niger 8.5 not enrolled; Ghana 6.2 lost to learning (script s4) | 8.50; 6.16 | yes |
| Low-income enrolment-dominant 95%; 127/172 quality-dominant; ratios 1.33/1.11/0.98/0.70 (s5) | recomputed 0.95 (n=20), 127; m06 benchmark_sensitivity | yes |
| Triage cut EYS about 10, accuracy 0.988 (s6) | cut 10.05 gives 0.988 | yes (see M1) |
| 34 to 14 girls lag; 91 of 125; +1.3 (s8) | m06 H4/H5, Holm p 3.3e-5 and 3.2e-7 | yes (artifact only) |
| SSA 54.4m girls vs 48.0m; World 127.7m vs 129.3m (s8) | raw OOS file: SSA (WB) female 54,390,510; World female 127,716,590 | yes |
| 19 countries with primary NER 90%+ and 20+ points lower in secondary (s7) | pri_pair>=90 and dropoff>=20 gives 19 (using pri gives 20) | yes |
| Tiers 6/5/15/18/125; 11 countries top-20 in 80%+ of draws; 5 across 4 priors (s9) | decision_table, m10 | yes |
| 6.6m-26.3m learning-years; 0.19-1.45bn USD; 48-241m books; 131k-653k t (s11) | m10; 241.1m x 6 USD = 1.447bn; 241.1m x 2.71 kg = 653k t | arithmetic yes; inputs are assumptions |
| Nigeria 1.3m-5.3m | 1,317,818 to 5,271,273 | yes |
| Typology sizes 7/27/37/38; 40 unranked; 31 tests | m10, m12, pytest | yes |

Could not verify: Wells et al. 2.71 kg and World Bank 2008 USD 4-6 (recorded in data/external/SOURCES.md with URL and access date 2026-11-28; not re-fetched). The Nigeria under-7m figure is press-reported and flagged so on the slide.

## B. Findings

### Major

**M1. The triage rule and the income pattern are near-algebra, yet they carry Findings 1 and 2.** Quality leak = EYS x (1 - HLO/625); enrolment leak = 14 - EYS. Quality dominates iff EYS > 14/(2 - HLO/625), a cut of about 10-11 for typical HLO. The 98.8% accuracy is in-sample classification of an identity, not an empirical regularity, and falls to 0.70 at benchmark 500 (cut 13.9), which slide 6 omits. Holds under every standard for low-income countries is also mechanical (low EYS forces a large 14-EYS leak). Fix: say on slides 5-6 that the pattern follows from HCI construction. Reproduced: yes.

**M2. The headline 3.8 vs 2.9 does not survive the deck own robustness grid and is shown without that caveat.** m06: excluding India and China diff 0.47 (CI -0.16 to 1.11); excluding 80 EYS carry-forwards CI -0.26 to 1.80; 20% HLO stress diff 0.19 (CI -0.57 to 0.83); at benchmark 550 ratio 0.98. Slide 2 prints 3.8 y and 2.9 y as big numbers; slide 5 gives only the 0.7-1.3x range. The 625 benchmark is TIMSS advanced, and the tested range 500-625 excludes a minimum-proficiency standard (about 400), where low-learning years would be far smaller than non-enrolment. Fix: show 2.0-3.8 beside 3.8 on slide 2 and name the benchmark. Reproduced: yes.

**M3. Top 20 under every weighting scheme overstates.** The 5 countries are the intersection of top 20 in at least 80% of draws across 4 priors (sets of 11, 9, 15, 8 in m10), not top 20 in every draw. Nigeria p05-p95 rank is 1-20 (share 96%) and 4-16 under missing-data fill. Slide 10 repeats the phrase. Fix: say top 20 in 80%+ of 2,000 draws under all four priors. Reproduced: yes.

**M4. reports/responsible_ai.md contradicts slide 9 and the m10 artifact.** It states Spearman median 0.86, p5 0.41 and 8 countries in top 20 under 80%+ of weightings; artifacts/m10_results.json and decision_framework.md give median 0.927, p5 0.788 and 11 countries (8 matches only the 4-component prior). Fix: align or label the scheme. Reproduced: both sets found; m10 consistent with P1.

**M5. The priority index is size-driven, and large-burden countries land in Monitor.** corr(log scale, score) = 0.74 (m12). India (rank 37, p05-p95 14-96), Indonesia 34, Brazil 41, China 57, all tier 4. The index averages percentiles, so a 50-fold population difference and a small LAYS difference are put on one 0-1 scale. Tier 5 is labelled Not a priority on current evidence for 125 countries, while Mexico (rank 60) has p05-p95 27-100. Fix: rename tier 5 Lower priority on this index, show absolute-burden and severity lists separately, and say on slide 9 that India and China are mid-ranked by construction. Reproduced: yes.

**M6. The typology is weaker than four stable types and drives the primary intervention.** n=109 of 172 (63 lack a profile, including Nigeria and China); silhouette 0.415 (k=3 is 0.48); ARI median 0.81 but p10 0.69. The Access gap cluster has quality leak 46% >= access 44% (T1 chart), so access first ignores an equal learning leak. On track still has 19% of schooling not producing learning. 21 of 27 Retention leak countries are enrolment-dominant and 6 quality-dominant. Missing secondary NER is concentrated in fragile African states, so coverage biases the typology away from the neediest. T1 puts percent of children, percentage points and percent of years on one axis. Fix: state n=109 and silhouette on slide 7, rename On track to Lower leak. Reproduced: yes.

**M7. Textbook savings assume a purchasing baseline that likely does not exist in the target countries.** Savings = students x books per student x (1/baseline life - 1/reuse life), with 2-4 books per pupil for all enrolled pupils in 26 countries. Where pupils share or lack books, textbook spending avoided is spending that is not happening today. Baseline lives (2-3 y) are unsourced (SOURCES.md has only the 6-year target and 8-year achievable figures); the USD 4-6 price is a secondary-level SSA benchmark applied to primary and to non-African countries; 2.71 kg is a North American paperback (flagged in SOURCES.md as a proxy); running costs are excluded. The low-high range is a joint envelope of assumptions, not uncertainty. Learning-years at stake multiplies a measured shortfall by arbitrary 5/10/20% shares (labelled scenarios, which is fair). No comparator is given for 131k-653k t CO2e. Fix: add pupil-book coverage as a parameter and label CO2e and USD as upper bounds conditional on current purchasing. Reproduced: arithmetic yes; inputs not verifiable.

### Minor

- m1. Slide 2 note says HCI 2020, but 80 of 172 EYS values are carried forward from 2018 and 20 LAYS from 2018. The Nigeria 3.8 not-enrolled years rests on such a value and flips with the 2017 estimate (slide 10 says so). Add the carry-forward count to slide 2.
- m2. Nigeria girls and boys enrolment (58 vs 70) is from 2010 (median country year 2017). Girls focus and 0.83 feed the matcher, tier and slides 8 and 10 as current.
- m3. The Nigeria enrolled-student base (21.5m) is school-age pop x 2010 net enrolment, which excludes over-age pupils and understates the base.
- m4. The 14 years include ages 4-5, enrolment at which HCI proxies with pre-primary rates. The 6-17 adjustment was withdrawn, leaving an unquantified upward bias in the enrolment leak. The slide says ages 4-17 without this.
- m5. Barely moving since 2010 (278.5m to 257.0m) is a fall of 7.7%, across UIS vintages.
- m6. The Holm family covers 4 tests though many comparisons were run. The GPI<0.97 cut for girls lag is a choice. Effect is large, so risk is low.
- m7. Slides 1 and 12 say App: see README; README holds deployment steps only (share.streamlit.io), no live URL, and no demo video file is in the repo. This is the largest completeness risk against the criterion does the prototype actually work.
- m8. Two independent reviews on slide 12 were produced inside the same agent workflow; say internal reviews.
- m9. Any ministry can rerun on its own data is asserted; the pipeline expects the supplied OWID schema and World Bank codes.

### Charts
- F1 is clear and states 625 and child weighting. Its low-income bar (n=20) is dominated by few countries; an unweighted twin (3.47 vs 2.71) would help.
- P1 is honest about interval width; its title is accurate only under the 80% rule (M3).
- T1 has mixed units (M6).
- Footers are present. No causal language found in titles; leak, lost and waste are metaphors for a benchmark gap.

## C. Responsible AI and data integrity

Strengths: aggregate public data; unranked countries listed as measurement gaps and never placed in tier 5; symmetric gender component (13 against girls, 4 against boys in top 20); decision support, not allocation, stated; Nigeria shown as a range; external sources carry URL, access date, primary flag and UNVERIFIED rows.

Concerns:
1. The tier-5 label can be quoted to deprioritise (M5).
2. 42 countries have missing components filled with a neutral 0.5 percentile; the effect is bounded (Angola 2-14, DRC 1-35) and reported.
3. Selection: countries lacking HCI data are mostly conflict and fragile states, so the 169-country averages (3.8 vs 2.9) likely understate non-enrolment. The slide states n=169 but not this inference.
4. Impact figures could be quoted as forecasts; the slide title says scenarios, which is adequate.

## D. Rubric (Day-1 criteria, 1-10)

| Criterion | Score | Strongest reason to mark down |
|---|---|---|
| 1. Problem relevance and understanding | 9 | The Nigeria invisible framing rests on missing rows in one supplied file, while WDI has a 2023 figure (the deck shows it in the table) |
| 2. Innovation and creativity | 7 | The core is an accounting split of existing HCI components and the income pattern is algebra (M1); novelty lies in uncertainty-to-action presentation |
| 3. Technical implementation | 8 | No live URL or demo video in the repo (m7); stale numbers in responsible_ai.md (M4) |
| 4. Impact and scalability | 6 | Impact is scenario arithmetic on unsourced baselines (M7); scalability asserted, not shown |
| 5. UX and product design | 8 | I could not render the UI; six dense pages for a ministry user, and the headline tiers rest on a size-dominated index (M5) |
| 6. Presentation and pitch | 8 | Text-heavy slides (16-19px callouts), and headline numbers lose their caveats on the slide (M2, M3) |

Equal-weight mean about 7.7. The honesty and robustness work is above the usual hackathon level. The weak points are the mechanical central pattern, compressed uncertainty language on slides, size-driven prioritisation and the missing public app link.

## E. Priority fixes

1. Put the live app URL on slides 1 and 12 and in the README, and confirm it loads (m7).
2. Slide 2: show 2.0-3.8 and name the benchmark (M2). Slides 5-6: state the HCI-construction origin (M1).
3. Reword top 20 under every weighting scheme (M3) and fix responsible_ai.md (M4).
4. Rename tier 5 and disclose size dominance with India and China ranks (M5).
5. State n=109 and silhouette for the typology and rename On track (M6).
6. Mark the materials savings as upper bounds conditional on current purchasing (M7).
