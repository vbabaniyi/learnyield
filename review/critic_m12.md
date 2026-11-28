# Independent critique: Mission 12 evidence packet (LearnYield)

Reviewer: independent statistician / education-economics reviewer / hackathon judge.
Scope: `review/evidence_packet_m12/` only (README, research_strategy, eda_findings, statistical_findings,
prediction_experiments, decision_framework, responsible_ai, JSON/CSV outputs, all 14 figures). I checked them
against `data/processed/*.parquet`, `data/external/*.csv`, `src/learnyield/{analysis,decision}.py` and
`scripts/m06_statistics.py` / `m10_decision.py`. All checks were run with `.venv/Scripts/python.exe`, using
scratch scripts outside the repo. No project files were modified.

Verdict up front: the arithmetic is almost entirely reproducible and the caveat discipline is better than
typical. But the **central interpretive claim** ("years in school without learning" vs "years not enrolled",
and which one "dominates") rests on a normative benchmark (HLO 625) and on a synthetic EYS construct, and the
packet presents both as if they were measured quantities. H2 is close to a restatement of the HCI construction
plus the well-known EYS–income gradient. The priority tiers depend materially on the weight prior and on a
"stagnation" component that the project's own H3 calls noise, and that for two tier-1/2 countries is driven by
HCI data revisions. Several chart headlines say more than the evidence supports.

---

## A. Re-derived numbers (priority 5)

| # | Claim (packet) | My result | Reproduced? |
|---|---|---|---|
| 1 | Child-weighted 7.35 learning / 3.80 quality / 2.85 enrolment years; 169 countries; 1.49bn children | 7.346 / 3.804 / 2.850; n=169; 1.487bn | **yes** |
| 2 | Quality leak larger in 127 of 172 countries | 127 of 172 | **yes** |
| 3 | Enrolment-dominant share by income: low 0.95, LMI 0.48 (51% quality), UMI 0.10, high 0.00 | 0.95 / 0.488 / 0.10 / 0.00 (n = 20/43/50/59) | **yes** |
| 4 | Diff +0.95 (CI 0.18–1.60) (M5); 6–17 variant 3.81 vs 2.06, CI 1.05–2.27 (M6) | 0.95 (0.18–1.60); 6–17: 3.81 vs 2.06, CI 1.02–2.23 (bootstrap noise) | **yes** |
| 5 | Break-even: quality leak must be overstated by >25% | 1 − 2.850/3.804 = 0.251 | **yes** (but see Minor 2) |
| 6 | Nigeria: quality leak 5.15 y, 51% of schooling; learning-years recovered 1.3m / 2.6m / 5.3m | 5.152; 0.506; 1.318m / 2.636m / 5.271m | **yes** |
| 7 | Default top 20 and 8 countries in the top 20 under ≥80% of weightings (TZA 88, BGD 94, ETH 82, MLI 94, AGO 91, NER 83, YEM 90, NGA 85) | identical list and shares | **yes** |
| 8 | Tiers 4 / 4 / 17 / 47 / 97 | 4 / 4 / 17 / 47 / 97 | **yes** |
| 9 | Matcher: access 56, retention 42, foundational 150, materials 164, sustainability 38, girls 32, boys 28; primary 127 / 38 / 7 | identical | **yes** |
| 10 | Tier 1–3 impact: 6.4 / 12.8 / 25.7m learning-years; 45 / 204 / 850m books; US$0.18 / 1.0 / 5.1bn; 0.12 / 0.55 / 2.3m tCO2e; US$5.8bn spending "on schooling that does not become learning" (18 countries) | 6.42 / 12.85 / 25.69m; 45.3 / 204.1 / 850.3m; 0.181 / 1.020 / 5.102bn; 0.123 / 0.553 / 2.304m; 5.79bn, 18 countries | **yes** |
| 11 | Drop-one-component top-20 overlap 14 / 16 / 18 / 17; severity-only 13/20; corr(log scale, score) 0.74 | 14 / 16 / 18 / 17; 13; 0.742 | **yes** |
| 12 | SSA 102.4m = 39.8% of 257.0m; 7 WB regions sum to World | 102.40 / 257.04 = 39.8%; regions sum to 257.04 | **yes** |
| 13 | 19 retention-leak countries; drop-off median 14.1; boys > girls in 91 vs 34; >2 pts 57 vs 14 | 19; 14.09; 91/34; 57/14 | **yes** |
| 14 | Girls lag at primary 34 → 14 (n=110); LAYS change n=137, median −0.054, 47% improved; OOS sex split 17 / 51 of 139 | identical | **yes** |
| 15 | Typology k=4, sizes 7/27/37/38, centroids as in T1 | identical sizes and centroids (ARI p10 0.74 with 50 resamples vs 0.70 reported) | **yes** |
| 16 | "Value of knowing: materials range spans about 28×, mostly from baseline book life" | 5.10/0.181 = 28×; book-life factor 6.25× = 55% of log-range | **yes** (55% = "most" only just) |
| — | Spearman median 0.86 / p5 0.41; H6 CV MAEs; M7 MAEs; Nigeria rank range 4–16 | not re-run | could not (not attempted) |

The pipeline does what the packet says. The problems are in interpretation, framing and design choices, not
in the arithmetic.

---

## B. Issues, by severity

### CRITICAL

**C1. "Years in school without learning" is a normative-benchmark quantity, but the packet presents it as a count of wasted years. The headline comparison flips with the benchmark.**
- *Claim:* "a school-age child loses about 3.8 years to schooling that doesn't produce learning" (F1, F3, N1, eda,
  research_strategy §0). The impact section says "share of schooling not producing learning". F2 says "school
  that doesn't teach".
- *Why it fails:* LAYS = EYS × HLO/625. The quality leak EYS − LAYS = EYS × (1 − HLO/625), where 625 is the TIMSS
  *advanced* benchmark. A system scoring 625 is counted as "full learning". So Singapore (HLO ≈ 575) "wastes" 8.0%
  of schooling, Finland 14.6% and Japan 14.0% (reproduced from `waste_share`). The quantity measures the
  *shortfall from a top international benchmark*, expressed in years. It does not measure years in which no
  learning occurred. The enrolment leak is a different kind of quantity: an (approximate) count of
  synthetic-cohort years not enrolled. Comparing their magnitudes ("quality is the bigger leak", "which leak
  dominates") therefore depends on the benchmark. Re-scaling HLO against other benchmarks (my computation, h
  capped at 1):

  | Benchmark | Quality-dominant countries | Child-weighted quality vs enrolment leak |
  |---|---|---|
  | 625 (HCI) | 127 / 172 | 3.80 vs 2.85 |
  | 600 | 124 | 3.50 vs 2.85 |
  | 575 | 118 | 3.16 vs 2.85 |
  | 550 | 100 | **2.80 vs 2.85 (H1 reverses)** |
  | 500 | 51 | 2.01 vs 2.85 |

  The "20% HLO error stress" in M6 is the same sensitivity in disguise (×0.8 ≈ benchmark 500 for the
  multiplicative part), and H1 already fails there. The packet treats that as a measurement-error stress, not
  as what it is: the result depends on a normative choice.
- *Resolution:* relabel everywhere: "learning shortfall vs the HCI benchmark (years)" or "years lost to
  below-benchmark learning", not "years without learning" or "school that doesn't teach". State the 625 benchmark
  on F1/F2/F3/N1. Report the dominance count and H1 at 550 and 500 alongside 625. Make "dominates" claims only
  where they survive the benchmark range (low-income enrolment dominance and high-income quality dominance
  probably do; LMI and the World H1 do not).
- *Reproduced:* yes (benchmark table computed from `country_latest.parquet`).

**C2. H2 ("the dominant leak depends on income") is close to a restatement of the HCI construction plus the EYS–income gradient. It is presented as the project's robust discovery.**
- *Claim:* "H2 CONFIRMED, robust in all 9 variants"; "The headline is H2" (statistical_findings); "Which leak
  dominates shifts with development" (thesis).
- *Why it fails:* algebraically, the quality leak exceeds the enrolment leak iff EYS > 14 / (2 − HLO/625). I
  verified this holds for 172/172 countries. With HLO between 305 and 575 (h = 0.49–0.92), the threshold is
  EYS ≈ 9.3–12.7. Empirically, **a single rule "EYS > 10.04" classifies 170 of 172 countries (98.8%)**. HLO alone
  gets 78.5%. The leak "dominance" is therefore almost entirely a statement about whether expected years of
  schooling exceed about 10. That EYS rises with income is textbook knowledge (it is a component of the HDI and
  the HCI). The 9 robustness variants cannot break it because none of them changes the EYS–income gradient. The
  only variants that move it (pre-primary removal: low-income enrolment-dominance falls 0.95 → 0.74, LMI
  0.48 → 0.29; bound: 0.65 / 0.19) are the ones that redefine EYS. The prior critique's reasoning
  (the "access–quality trap is an algebraic consequence of HCI construction") applies here too. Lower-middle
  income being "split" just means that lower-middle-income EYS values straddle 10.
- *Resolution:* present H2 as a **descriptive accounting result**, not a confirmed hypothesis. Say explicitly:
  "dominance is determined, to 99%, by whether EYS exceeds ~10 years; the decomposition's value is translating
  this into years and into intervention types per country". Drop "CONFIRMED, robust". The project's value claim
  should rest on the per-country diagnosis and the decision layer. It should not rest on H2 as a finding.
- *Reproduced:* yes.

### MAJOR

**M1. "Years not enrolled (14 − EYS)" is not a measured non-enrolment count.**
- *Claim:* F1/F2/F3/N1 legend "Years not enrolled (ages 4–17)"; "enrolment leak: access + retention".
- *Why it fails:*
  - EYS is a synthetic-cohort sum of *level* enrolment rates mapped to age bands (pre-primary → 4–5,
    primary → 6–11, lower secondary → 12–14, upper secondary → 15–17), per HCI methodology. Enrolment rates
    count repeaters and over-age pupils as enrolled, and enrolment is not attendance. So the quantity is "expected
    years not enrolled under current rates", not years children actually spend out of school.
  - About 0.79 of the 2.85 child-weighted years (28%) is pre-primary non-participation, which is often optional.
    It is called "access + retention" anyway.
  - 80 of 172 EYS values are 2018 values carried into 2020.
  - EYS jumps between HCI vintages by more than a year for 7 of 156 countries (2017 → 2018). Examples: Nigeria
    +2.01, Papua New Guinea +2.10, Eswatini −1.73.
  The packet discloses the age range and the carry-forwards. But the legends and the thesis still read as a
  measured count.
- *Resolution:* legend "Expected years not enrolled (synthetic cohort, incl. ages 4–5 pre-primary)". Show the
  6–17 split as the default, or at least side by side. Footnote the EYS carry-forward share on each decomposition
  chart.
- *Reproduced:* yes (0.79-year pre-primary share; vintage jumps from `wb_HD.HCI.EYRS.csv`).

**M2. The ages 6–17 adjustment, which rescues H1, is asymmetric and overstates the quality leak by about 0.4 years.**
- *Claim:* "Ages 6–17: 3.81 vs 2.06 years, CI of difference 1.05–2.27, robust" (statistical_findings H1).
- *Why it fails:* `m06_statistics.py` removes the pre-primary *shortfall* (2 − pre_years) from the enrolment
  leak, but leaves the *enrolled* pre-primary years inside EYS. So the quality leak still includes the
  pre-primary years × (1 − HLO/625). A consistent 6–17 decomposition uses EYS(6–17) = EYS − pre_years for both
  leaks. My symmetric recomputation gives **3.40 vs 2.06, diff 1.34 (CI 0.65–1.82)**, and 1.02 (0.40–1.57)
  excluding India and China. H1 at 6–17 survives, but the quality figure is 0.41 years too high. The packet also
  says the 6–17 choice was made after seeing results. That is honest, but combined with the asymmetry it looks
  like a choice that favours the thesis.
- *Resolution:* use the symmetric version. Report 3.4 vs 2.1. Note that 6 countries get a negative 6–17
  enrolment leak under this approximation, which shows how coarse it is.
- *Reproduced:* yes (packet number reproduced; corrected number computed).

**M3. Inconsistent age frame: H1 is quoted for ages 6–17, but the H2 shares in the thesis use ages 4–17.**
- *Claim:* research_strategy §0 and eda: "Enrolment dominates in 95% of low-income countries… LMI split (51%
  quality-dominant)". statistical_findings: "worldwide quality is the bigger leak is stated only for 6–17".
- *Why it fails:* under the 6–17 variant the same shares are LIC 74% enrolment-dominant and LMI **71%**
  quality-dominant (not "split"). The packet picks the frame that gives the more striking number for each claim.
  The thesis numbers (3.9 / 3.0, 89%) also do not match the current outputs (3.80 / 2.85, 90%).
- *Resolution:* use one frame for all headline claims, or report both every time. Update §0 to the reproduced
  numbers.
- *Reproduced:* yes.

**M4. The Nigeria diagnosis ("biggest leak is inside the classroom") is fragile and contradicted by the packet's own external evidence.**
- *Claim:* N1 headline: "Nigeria's biggest leak is inside the classroom: 5.2 years … against 3.8 years not
  enrolled".
- *Why it fails:*
  - Nigeria's EYS is 10.19, a 2018 value carried forward. It jumped from **8.18 in the 2017 HCI** (+2.01 years
    in one vintage, the largest revision in the file after Papua New Guinea). With the 2017 EYS and the same
    HLO (h = 0.494), the enrolment leak is 5.82 years against a quality leak of 4.14, so the diagnosis flips.
  - The packet's own external figures (SOURCES.md rows 1 and 3) point the same way. VIEW: 20m out of school,
    ages 6–18 (about 30% of ~66m). WDI: 9.07m primary-age out of school (27% of 33.6m). The supplied primary NER
    is 64% (2010). These imply ages 6–17 enrolment of roughly 8.4 years plus pre-primary GER of about 38% (2008)
    → EYS ≈ 9.2, enrolment leak ≈ 4.8 vs quality ≈ 4.6. That is a tie, not "biggest leak inside the
    classroom".
  - Nigeria also has no SE.PRE.ENRR value in 2010–2020, so it is silently dropped from the 6–17 variant.
- *Resolution:* present Nigeria as "contested: classroom and enrolment leaks are of similar size, depending on
  the enrolment source". Show the 2017 vs 2018 EYS and the VIEW-implied EYS on the Nigeria page. Remove the
  categorical headline.
- *Reproduced:* yes (EYS series and the arithmetic). The VIEW-implied EYS is my approximation: rates on
  different age bases.

**M5. The stagnation component (15% of the index) is noise or data revision by the project's own test, yet it drives tier membership.**
- *Claim:* "Stagnation: −(LAYS 2020 − 2017)"; Tanzania is rank 1 / "Act now"; Philippines and Tajikistan are
  tier 3.
- *Why it fails:*
  - H3 finds no detectable change in LAYS 2017 → 2020 (median −0.05, p_Holm 0.23). The component is mostly
    measurement and vintage variation.
  - Tanzania's "stagnation" (−0.34) happens entirely 2017 → 2018 (4.82 → 4.47), when its EYS was revised from
    7.76 to 7.20. From 2018 to 2020 its LAYS *rose* by 0.01.
  - Bangladesh likewise: EYS revised from 11.03 to 10.18, LAYS 6.50 → 6.00, then flat.
  - Philippines (−0.88) and Tajikistan (−0.88) fall 2018 → 2020 while EYS rises or stays the same, which is
    consistent with new assessment data entering the HLO. I could not verify the assessment source from the
    packet.
  - Effects on rank:
    - Without stagnation, Tanzania drops from rank 1 to 10, Philippines from 17 to 30, Tajikistan from 34 to 53.
    - Under uniform weights on the other three components only, the ≥80% set becomes Afghanistan, Angola, Chad,
      Côte d'Ivoire, Mali, Niger, Nigeria, Pakistan, South Sudan and Yemen. Tanzania (0.67), Bangladesh (0.72)
      and Ethiopia (0.78) drop out.
    - Côte d'Ivoire (0.26 → 0.94) and Pakistan (0.40 → 0.88) are pushed down by LAYS "improvements" of the
      same questionable kind.
- *Resolution:* drop stagnation from the default index. Alternatively, use only 2018 → 2020 changes where the
  HLO source is the same, and flag vintage breaks. Re-run the tiers.
- *Reproduced:* yes.

**M6. The "robust top" (8 countries, tiers 1–2) depends on the weight prior, which the packet does not say.**
- *Claim:* "The top is robust: 8 countries are in the top 20 under ≥80% of weightings" (P1 headline, tiers).
- *Why it fails:* Dirichlet(1,1,1,1) is one arbitrary prior. It puts substantial mass on weightings dominated by
  gender or stagnation alone. Count of countries with ≥80% top-20 survival under other priors (1,000 draws
  each):
  - Dirichlet(1,1,1,1): **8**
  - Dirichlet(0.5): **5** (Angola, Bangladesh, Mali, Tanzania, Yemen)
  - Concentrated around the default (20 × default): **16**
  - Uniform without stagnation: **10**, a different set (see M5)

  Five countries are stable across all four (Angola, Mali, Niger, Nigeria, Yemen). "Act now" for Tanzania and
  Ethiopia, and "Act, fill gaps" for Bangladesh, are not robust to this choice. The tiers also ignore data
  *quality* (carry-forwards, vintage revisions). Only data *gaps* count.
- *Resolution:* say "under uniformly random weights" in the P1 headline. Report survival under at least two
  priors, and put in tier 1–2 only the countries that are stable under all of them. Add a vintage-break or
  carry-forward flag to the data-gap count.
- *Reproduced:* yes.

**M7. The intervention matcher does not discriminate between countries, and in high-income systems it recommends interventions designed for low-income contexts.**
- *Claim:* "LearnYield diagnoses each country's leak and matches it to an intervention type." T1: "Four leak
  types, four different fixes."
- *Why it fails:*
  - Foundational learning is triggered in 150 of 172 countries, **all 59 high-income** included (Australia,
    Austria, Canada, Switzerland …), because the quality leak against the 625 benchmark exceeds their small
    enrolment leak.
  - "Reusable learning materials" is triggered in 164 of 172.
  - The "primary intervention" is exactly the dominant-leak indicator (≈ EYS > 10, see C2), with one Retention
    override (7 countries).
  - The description ("structured pedagogy and teaching at the right level") comes from an evidence base built in
    low-income settings. Recommending it to Switzerland shows the rule is mechanical.
  - The k-means types are not used by the matcher at all. So "four types, four fixes" is not what the tool does.
    "On track" countries still get foundational learning and materials.
- *Resolution:* make foundational learning conditional on an absolute learning threshold (for example HLO below
  400, the TIMSS low benchmark). Restrict materials to contexts with documented textbook scarcity or turnover.
  Either link types to fixes or retitle T1. Report how many recommendations differ from "do everything".
- *Reproduced:* yes.

**M8. Materials savings: the high scenario is implausible, and every figure is gross (programme costs ignored).**
- *Claim:* Tier 1–3 "US$ saved per year 0.18 / 1.0 / 5.1bn", "books saved 45 / 204 / 850m", "tCO2e avoided
  0.12 / 0.55 / 2.3m".
- *Why it fails:*
  - The high scenario implies that 170m students currently receive **1.02bn new books a year** (6 books each,
    1-year life). In many of these countries the documented problem is textbook *scarcity* (several pupils per
    book), not over-purchase.
  - High-scenario savings in the 18 countries with spending data equal **26% of their entire public primary +
    secondary spending** (US$3.44bn of 13.25bn). The central scenario is 5.2%. The high case fails a basic
    reality check.
  - Savings are gross: no cost for storage, care, collection or replacement under reuse.
  - The price (US$4–6) is a 2008 benchmark for *secondary* textbooks in SSA. It is applied, without inflation
    adjustment, to primary pupils and to Pakistan, Bangladesh, the Philippines, Iraq, Yemen, Afghanistan and
    Tajikistan.
  - The CO2 factor is a single North American trade paperback (SOURCES.md itself flags this).
  - The reuse life of 5 years in the low and central scenarios is below the verified 6–8 years, but it is
    applied to primary, where no lifespan was verified (SOURCES 5c-iv UNVERIFIED).
  - Nigeria's student count uses the 2010 primary NER × 2020 population and omits secondary.
- *Resolution:* anchor the baseline on observed pupil–textbook ratios and procurement volumes. Cap the scenario
  at actual textbook budgets. Report net savings after reuse-programme costs. Drop or justify the high scenario.
  Label prices as "2008 SSA secondary benchmark".
- *Reproduced:* yes.

**M9. "US$5.8bn of public spending on schooling that does not become learning" is presented as a finding.**
- *Claim:* decision_framework §5, stated outside the scenario table.
- *Why it fails:* it is spending × (1 − HLO/625), so it inherits the C1 benchmark problem: at 625 even Singapore
  "wastes" 8%. It sums nominal US$ from 2010–2018 (Central African Republic 2010, Yemen 2011, South Sudan 2011 …)
  and assumes spending maps proportionally to learning. Pakistan alone is US$2.07bn (36%). Read literally, it
  says this money produced nothing.
- *Resolution:* move it into the scenario table. Rename it "spending associated with the below-benchmark learning
  shortfall (accounting allocation)". Use constant US$ and a common year. Show the Pakistan share.
- *Reproduced:* yes (5.79bn, 18 countries, per-country values).

**M10. The learning-years "recovered" figures are pure assumptions presented in outcome language.**
- *Claim:* "Learning-years recovered per cohort 6.4m / 12.8m / 25.7m"; Nigeria 1.3 / 2.6 / 5.3m.
- *Why it fails:* the numbers are quality leak × {5, 10, 20%} × cohort. The 1 : 2 : 4 range is exactly the
  assumed range. Nothing ties the 5–20% to any evidence on achievable effects or costs. "Recovered" implies an
  achievable outcome. The packet does say "scenarios", which is good, but the table headline does not.
- *Resolution:* rename to "if X% of the shortfall were closed". Tie the shares to published effect sizes for the
  named interventions (for example, LAYS-per-dollar estimates from the Global Education Evidence Advisory
  Panel's "Smart Buys" reports, with URL and access date), or present a single illustrative line.
- *Reproduced:* yes.

**M11. Misleading chart headlines (priority 4).** Each headline below was checked against the figure's own data.

| Figure | Headline | Problem | Fix |
|---|---|---|---|
| F1 | "Poorer countries lose school years to non-enrolment. Richer ones lose them inside the classroom" | In the chart, high-income countries lose the **fewest** years inside the classroom (2.6, against 3.4 low income, 4.1 lower-middle, 4.0 upper-middle). Only the *ratio* flips. Also C1 (benchmark) | "In poorer countries most lost years are non-enrolment; in richer ones most of a smaller loss is below-benchmark learning" |
| F2 | "across the Sahel the leak is children not enrolled; almost everywhere else it is school that doesn't teach" | Enrolment-dominant countries include Tanzania, Uganda, Ethiopia, Mozambique, Madagascar, Angola, Iraq and Pakistan, not only the Sahel (45 countries in total). "Doesn't teach" overstates a gap against the 625 benchmark | "Enrolment dominates in much of Sub-Saharan Africa; elsewhere the larger gap is below-benchmark learning" |
| N1 | "Nigeria's biggest leak is inside the classroom" | See M4: it flips with the 2017 EYS and is roughly tied using VIEW/WDI out-of-school data | Mark as contested |
| T1 | "Four leak types, four different fixes" | The matcher does not use the types (M7). The "Access gap" cluster's largest component is quality (46 vs 44) | "Four leak profiles" |
| P1 | "8 countries stay in the top 20 under at least 80% of possible weightings" | Holds only for the Dirichlet(1) prior (5–16 under other priors), and it includes the noisy stagnation component | Add "uniformly random" and the alternative-prior count |
| C6 | "19 countries get almost every child into primary, then lose a fifth or more before secondary" | "Lose" is a cohort claim. This is a cross-sectional NER gap, and secondary NER excludes over-age pupils still in primary, which is common in Mozambique and Burundi. "A fifth" means 20 *points*, not 20% of children. The subtitle disclaims this, but the headline does not | "…then secondary net enrolment is 20+ points lower" |
| A2 | "In the Sahel, two in three people still have no formal education" | Only Mali, Niger and Burkina Faso are at 64% or more. Chad is 56%, Senegal 47%, and Liberia and Guinea are not Sahel. Age base not stated | "In Mali, Niger and Burkina Faso, about two in three…" |
| B4 | "In South Sudan, Niger and Mali, half or more of school-age children are out of school" | Present tense on 2015–2018 data. The rate is a UIS count ÷ WB population, which may differ in age basis | Add "(latest year)" |
| E10 | "The higher the level, the more often it is boys who fall behind" | Supported as a *country count*. Tertiary is gross. Fine with "in more countries" | Minor wording |
| D8, A1, B3, B5, F3 | Supported by the data shown | — | — |

- *Reproduced:* yes for the F1, F2, T1, P1 and A2 numbers. For C6 the over-age mechanism is not testable in the
  packet.

### MINOR

1. **Two different CIs for the same quantity:** diff CI 0.18–1.60 (M5, 2,000 draws) vs 0.13–1.51 (M6, 1,000
   draws). Use one. Reproduced: yes.
2. **Break-even ">25%" is point-estimate only.** On the CI, H1 loses significance at about a 3–4% overstatement
   (lower bound 0.13/3.80), and the ×0.8 stress already fails. Say so. Reproduced: yes (point); CI-based is my
   estimate.
3. **The country bootstrap describes composition, not uncertainty in HLO or EYS.** This is disclosed. Still,
   the CIs on a 169-country census with India and China at 34% of the weight are not sampling CIs. Excluding
   India and China already flips H1.
4. **Typology k selection:** the text says "chosen by bootstrap stability", but the code chooses the highest
   silhouette among k ≥ 4 with ARI p10 ≥ 0.6. k=6 has a higher median ARI (0.85 vs 0.81). k=3 has the best
   silhouette and median ARI but p10 0.39. n=7 for "Access gap" is small. Reproduced: yes.
5. **Gender component uses GPI from as early as 2010** (Nigeria primary GPI 2010, 6 of the 32 girls-focus
   countries have a primary GPI before 2015). Show the year.
6. **The 40 unranked countries** (about 30m school-age children, ~2% of the weighted total; Somalia, Syria,
   Eritrea, Venezuela …) are mostly enrolment-heavy, so H1 is slightly biased toward quality. Small effect,
   well handled in responsible_ai.
7. **Scale and severity are both functions of LAYS:** 70% of the default weight is on two transforms of the
   same variable (Spearman 0.44 between them; scale is mostly population). Disclose. Reproduced: yes.
8. **Tier 3 cut-off at 30% is knife-edge:** Rwanda 0.32 and Benin 0.31 are "prepare action"; Zambia 0.29 is
   "monitor". Show the survival share next to the tier.
9. **The retention-waste framing** ("primary investment without continuation") implies primary schooling has
   no value without secondary. Not in a headline table, but reword it in the app.

---

## C. What would make this defensible in front of an expert judge

1. Relabel the quality leak as a benchmark shortfall. Show dominance at the 625, 550 and 500 benchmarks. Keep
   only the claims that survive (C1).
2. Recast H2 as a descriptive accounting result ("≈ EYS above or below 10 years"). Move the originality claim to
   the country-level decision layer (C2).
3. Use one symmetric 6–17 frame for all headline numbers, or report both frames everywhere (M2, M3).
4. Drop or repair stagnation. Re-run the tiers under ≥2 weight priors. Act-tier membership = stable under all
   of them (M5, M6).
5. Make the matcher's triggers learning-level based so it stops recommending low-income pedagogy to all
   high-income countries (M7).
6. Ground the materials and learning scenarios in observed baselines and cited effect sizes, net of costs. Drop
   the high materials case unless anchored (M8–M10).
7. Mark Nigeria's dominant leak as contested and show the EYS vintage jump (M4).
8. Fix the headlines listed in M11.
