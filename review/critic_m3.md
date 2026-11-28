# Independent review: Mission 3 evidence packet

Reviewer roles: applied statistician, education-economics reviewer, hackathon judge.
Scope: `review/evidence_packet_m3/*`, the raw and external data, `scripts/m02_forensics.py`, `scripts/m03_feasibility_sweep.py`
and `src/learnyield/*`. My re-derivation scripts are in `review/critic_m3_work/r1.py` to `r5.py`. Run them from the
repo root with `.venv/Scripts/python.exe`. No file outside `review/` was modified.

## Verdict

The headline numbers are arithmetically correct. The flagship thesis does not follow from them. These four points would
break it in front of an expert judge:

1. The project's own external file contradicts "invisible to country-level data". It holds recent UIS country figures
   for most of the "invisible" countries.
2. The 28% share depends on a single country, India, sitting on the wrong side of a cutoff.
3. The claim that "missing countries have the lowest learning" disappears within regions.
4. The "waste" measure is a mechanical rescaling of the HCI identity. It ignores children who are out of school.

The thesis needs to be reframed, not polished.

## Reproduction summary

| Claim | Packet value | My value | Reproduced |
|---|---|---|---|
| World 2019 OOS | 257.0m (129.3 boys / 127.7 girls) | 257.04m (129.33 / 127.72) | yes |
| Visible share, latest ≥2015 | 71.9m, 28%, 139 countries | 71.9m, 0.280, 139 | yes |
| Visible share, latest ≥2010 | 160.2m, 62%, 161 | 160.2m, 0.623, 161 | yes |
| SSA visible ≥2015 / ≥2010 | 38% (39.1/102.4), 49% | 0.382, 0.487 | yes |
| South Asia visible ≥2015 / ≥2010 | 0.9% / 78% | 0.009 / 0.778 | yes |
| LAYS: no OOS data (n=19) | 6.79 | 6.79 (n=19) | yes |
| LAYS: stale (<2015) vs current OOS | 6.71 vs 8.42 | 6.71 (n=32) vs 8.42 (n=116) | yes, but the n is misreported (see m6) |
| Median lost years by income | H 2.67, L 2.87, LMI 3.83, UMI 4.04 | identical, n = 59/20/43/50 | yes |
| corr(EYS, LAYS) | 0.924 | – | not re-run (taken from sweep output) |
| Spending beyond GDP | R² 0.798 vs 0.788, p = 0.374, n=134 | identical; coef 0.479, 95% CI [−0.58, 1.54] | yes |
| OOS boys-majority 51 vs girls-majority 17 | n=140 | 51 / 17 with n=139 (my filter requires both sexes) | yes |
| SSA girls 54.4m vs boys 48.0m | | 54.39 / 48.01 | yes |
| Max OOS rate | – | 0.821 (NER 1999) | yes |

---

## Critical issues

### C1. "Invisible to country-level data" is contradicted by the project's own external file
- **Claim** (research_strategy §1, §3; DQR §2.1). The countries with the most out-of-school children "have no recent
  country figure". The thesis says waste sits "where the data cannot see".
- **Why it fails.**
  - `data/external/wb_SE.PRM.UNER.csv` comes from UIS via WDI and was downloaded by this project. It has a country value
    from 2015 or later for **52 countries** that lack a ≥2015 figure in the supplied file. These include:
    - NGA 9.07m (2023)
    - PAK 5.43m (2024)
    - SDN 3.17m (2019)
    - AGO 2.28m (2023)
    - TZA 2.01m (2024)
    - BGD 0.92m (2024)
    - KEN 0.47m (2023)
    - IND 1.72m (2023)
  - The supplied OWID extract ends in 2019 and omits these countries. What the packet measured is a property of **one
    extract**, not a property of the world's education data.
  - An expert will also note that UIS regional aggregates are built from country-level imputations. UIS models these
    children; they are not "unseen". Many such imputations are withheld from publication under UIS rules, but they exist.
  - The packet's Risk 5 rebuttal ("a planner using published country data cannot see them") is false for primary-age
    children. WDI publishes them.
- **Caveat.** SE.PRM.UNER covers primary age only and the supplied series covers primary plus secondary, so the two are
  not drop-in substitutes. The existence argument still holds.
- **Resolution.**
  - Reframe the claim as a statement about recency and vintage of the supplied file, or about the primary+secondary
    indicator specifically.
  - Report, per country, which source has a recent figure: the supplied file, WDI primary, or neither.
  - The defensible residual is "no country-published primary+secondary figure". That set is much smaller, and the packet
    must recompute it.
- **Reproduced:** yes (r2.py).

### C2. The 28% figure depends on one country and one cutoff
- **Claim.** 28% visible at ≥2015, 62% at ≥2010.
- **Why it fails.**
  - India's only OOS row is 61.17m in 2013, which is 23.8% of the World 2019 total. India plus Bangladesh (10.68m, 2010)
    account for 71.9 of the 88.3m jump between the two cutoffs.
  - The "28%" therefore mostly records that India's figure is from 2013 rather than 2015.
  - The cutoff choice is arbitrary. With no cutoff at all, latest values sum to 178.2m, or 69%.
  - Coverage by school-age population is 37.8% at ≥2015 and 65.3% at ≥2010. China, 14.3% of the world's school-age
    population, has no OOS data at all, and the packet never mentions it. The East Asia aggregate is 32.8m.
- **Fairness of the construction.** Comparing latest values from different years with a 2019 modelled total is not a
  "visibility share". Two problems:
  - It mixes years. India's 2013 value is not a 2019 value.
  - It understates visibility for the same-year reason and overstates it for staleness, in unknown net direction.
- **Better constructions.**
  - A year-matched ratio, sum of countries reporting in year *t* ÷ World(*t*). This is never above 38% in 2010–2019:
    - 2013: 37.9%, driven by India
    - 2018: 16.5%
    - 2019: 7.2%
  - A population-weighted coverage share.
  - A per-country "years since last figure" distribution, weighted by modelled OOS.
  - Show the curve across all cutoffs, not two points, and name India explicitly as the swing country.
- **Reproduced:** yes (r1.py, r2.py).

### C3. The coverage-bias claim is a regional composition effect
- **Claim.** "The missing countries have the lowest learning". Mean LAYS is 6.79 for the 19 with no OOS data, and 6.71
  for stale vs 8.42 for current. "Missing data is not random."
- **Why it fails.**
  - The raw gap is real: 6.74 vs 8.42, Welch t = −4.4, p < 0.001, n = 51 vs 116.
  - Conditional on region, the gap shrinks to −0.60 LAYS (HC3 SE 0.32, p = 0.058). Conditional on income group it is
    −0.35 (p = 0.23).
  - Within Sub-Saharan Africa, where the thesis lives, invisible countries have mean LAYS **5.12** (n=18) against
    **4.97** (n=23) for visible ones (p = 0.98). Within SSA the "blind spot" is not where learning is lowest.
  - The 19 "no OOS" countries are mixed. They include JPN, CHN, VNM, BIH and TUN.
  - The data support "missingness is concentrated in poorer regions". They do not support "within comparable systems,
    the unmeasured are worse".
- **Resolution.**
  - Report the within-region and within-income contrasts with CIs.
  - Drop "lowest learning" from the thesis, or restrict it to the cross-regional statement.
- **Reproduced:** yes for the packet numbers; the conditional tests are new (r3.py, r5.py).

### C4. The blind spot does not coincide with the "greatest waste" on the packet's own waste measure
- **Claim.** The flagship asks whether "the blind spot coincides with the greatest waste". The thesis says
  "education's biggest yield losses sit where measurement is weakest". Lost years (EYS − LAYS) is the waste measure (C2).
- **Why it fails.**
  - Mean lost years is 3.66 for invisible countries and 3.39 for visible ones (Welch p = 0.08). Conditional on region
    the gap is +0.13 (p = 0.40).
  - The packet's own S1 finding is that lost years peak in **middle-income** systems, while the blind spot is
    concentrated in low-income SSA and South Asia.
  - The two halves of the flagship pull in opposite directions, and the packet never puts them side by side.
- **Resolution.**
  - Test the coincidence directly: lost years, OOS rate and an access-inclusive waste measure against the visibility
    flag, with n and CIs.
  - Otherwise drop the "coincides" clause.
- **Reproduced:** yes (r4.py, r5.py).

### C5. "Lost learning years" is a mechanical rescaling that excludes out-of-school children and depends on an arbitrary benchmark
- **Claim.** Absolute learning waste peaks in middle income (an "access–quality trap"). "Enrol more children" moves
  countries into the quality leak.
- **Why it fails.**
  - By HCI construction, LAYS = EYS × HLO/625, so lost years = EYS × (1 − HLO/625). Implied HLO ranges from 305 to 575.
  - The inverted U is the product of a factor that rises with income (EYS) and one that falls with income
    (1 − HLO/625). It is an algebraic consequence of the identity, not a discovered trap.
  - The measure counts only enrolled years. Out-of-school children reduce EYS and therefore *reduce* measured waste:
    - Niger (EYS 5.50) "wastes" 2.82 years and Chad 2.48.
    - Nigeria wastes 5.15.
    - Singapore wastes 1.11.
  - A planner reading this metric would conclude that keeping children out of school lowers waste. That conflicts
    directly with the access leak in the flagship.
  - The 625 benchmark is the TIMSS "advanced" level. "Waste" relative to it is a normative choice, not a measured loss.
  - Statistically the peak is weak:
    - LMI 3.83 vs UMI 4.04: Mann–Whitney p = 0.16.
    - Low income n = 20, bootstrap 95% CI of the median [2.49, 3.77], which overlaps high income [2.44, 2.94].
  - The share of schooling wasted (0.44, 0.39, 0.34, 0.20) is **monotone**, not inverted-U. The "middle-income" headline
    depends on choosing years over share.
  - A quadratic in log GDP peaks at about $3,750 per capita (n=171). That is a single-peak fit, not a test of a
    threshold.
  - Income groups come from *current* WB metadata, while the data are from 2018–2020. For example, Indonesia is
    labelled upper-middle; it was lower-middle in 2018.
- **Resolution.**
  - State the identity explicitly and stop calling the peak a finding.
  - Present lost years together with an access-inclusive measure, for example the full-cohort expected years lost
    including never-enrolled children (14 − LAYS, or 14 − EYS plus lost years).
  - Use income classifications from the data year.
  - Put CIs on group contrasts.
- **Reproduced:** yes (r3.py).

---

## Major issues

### M1. The gender "reversal" is mis-specified and partly contradicted at world level
- **Claim.** Countries: boys are the majority out of school in 51 countries against 17 for girls. Children: girls lag
  where most out-of-school children live (SSA 54.4m vs 48.0m). The packet calls this a Simpson-type reversal.
- **Why it fails.**
  - **World level contradicts it.** The child-weighted World 2019 total is 129.3m boys vs 127.7m girls, a boys majority.
    South Asia is 48.4m boys vs 45.1m girls. "Girls lag where most OOS children live" is true for SSA only.
  - **Inconsistent sourcing.** The SSA split comes from the same modelled aggregate the flagship calls invisible. Among
    visible SSA countries the split is 20.7m girls vs 18.5m boys.
  - **Small countries drive the count.** The 51 boys-majority countries hold only 8.4m OOS children in total, with a
    median of 24,046 children per country. Their shares are noisy, mostly in rich systems, and carry little decision
    weight. The 17 girls-majority countries hold 12.5m.
  - **Wrong reference point.** The ±0.45/0.55 thresholds are measured against 0.5. They should be measured against the
    female share of the school-age population (about 0.49).
  - **Not Simpson's paradox.** Simpson's paradox is a reversal of an association under aggregation. Counting countries
    versus counting children is just unit weighting.
  - **Conventional.** Boys lagging at secondary and tertiary (a tertiary GPI median of 1.226) is a well-established
    "reverse gender gap" and will not read as original.
- **Resolution.**
  - Compare the female OOS share with the female population share.
  - Report a size-weighted distribution.
  - Drop the Simpson label and the global framing.
- **Reproduced:** yes (r4.py).

### M2. "Spending adds little beyond GDP" is an underpowered null presented as information
- **Claim** (C5, S3). Spending per student "adds almost no predictive information about learning beyond GDP".
- **Why it fails.**
  - The arithmetic is correct: R² 0.798 vs 0.788, coefficient 0.479, p = 0.374, n = 134.
  - **Mechanical overlap.** `spend_usd = sp/100 × gdp`, so log(spend_usd) contains log(gdp). The model is identical to
    regressing on log(spending share) with a GDP coefficient of 1.434. corr(log gdp, log spend_usd) = 0.957.
  - **Wide uncertainty.** The 95% CI is [−0.58, +1.54] LAYS per log unit. The point estimate implies +0.88 LAYS per
    1 SD of log spending, a large effect. The data cannot distinguish "no information" from "substantial".
  - **Predictive versus in-sample.** In my 10-fold CV, GDP-only has RMSE 1.171 and GDP+spend 1.188. The CV supports
    "no out-of-sample gain". The packet itself reports only in-sample R².
  - **Mismatched years.** Spending is the latest value from 2010–2018 (49 of 134 from 2016, 6 from 2010). GDP is 2018.
    LAYS is 2020 (effectively 2017/18 and earlier test vintages).
  - **Narrow measure.** It covers primary spending only.
  - **Selection.** 38 of 172 countries are dropped, including Nigeria.
  - **Not new.** The weak link between spending and learning, conditional on income, is long-standing conventional
    wisdom in education economics (Hanushek's production-function reviews, the 2018 World Development Report). Claiming
    it as "what is likely missed" overstates originality.
- **Resolution.**
  - Report CIs and the CV result.
  - Phrase it as "cannot be distinguished from zero; the data cannot rule out a large effect".
  - Align years.
  - Drop the originality claim.
- **Reproduced:** yes (r4.py).

### M3. "The 257m headline is mostly modelled" is stated as a discovery but is standard UIS documentation
- UIS publishes the OOS aggregates as model-based estimates with imputation for non-reporting countries. A domain judge
  will see "mostly modelled" as a known feature, not a hidden finding.
- The novelty can only lie in quantifying how much recent observed data underpins each regional aggregate, done
  correctly (C2), and in the decision consequence. That consequence is asserted, not shown: "a planner … would direct
  money away from the largest leaks".
- **Resolution.** Run a counterfactual. Rank countries using only visible data, then using imputed or WDI-filled data,
  and report the rank changes and the share of OOS reallocated.
- **Reproduced:** n/a.

### M4. The recommendation ("the first investment should be measurement") is stronger than the evidence
- It rests on C1–C4. As shown above, recent country data exists for most of the flagged countries (C1), and the blind
  spot is not demonstrably where learning or waste is worst within region (C3, C4).
- There is no value-of-information analysis showing that better OOS data would change any allocation decision.
- **Resolution.** Make the flag conditional on "no figure in any source in the last N years". Show the ranking change
  produced by filling in that data (see M3).

### M5. The candidate scoring is subjective and self-favouring
- C1 scores 47/50, with 5s on originality, practicality, feasibility, differentiation and visualisation. These scores
  were assigned before the C1–C4 problems above were found.
- The table admits the scores are "subjective judgements". Even so, it is used to justify selection.
- C2's "access–quality trap" (C5 above) and C4's "reversal" (M1) both rest on weaker evidence than their scores imply.
- **Resolution.** Re-score after the tests above, or present the selection as a judgement with stated reasons rather
  than a total.

---

## Minor issues

- **m1. Region mixing.** South Asia uses a legacy 8-country list, while SSA membership uses *current* WB metadata
  against a WB-defined aggregate of unknown vintage. Acknowledged for South Asia only. Check that SSA membership matches
  the aggregate's definition (for example, Sudan's classification). Reproduced: could not verify the aggregate's
  membership.
- **m2. Mismatched indicator ages.** The denominator for OOS rates covers ages for primary and secondary, but the OOS
  indicator includes upper-secondary youth. Rates should be described as such.
- **m3. Mislabelled forensics key.** `oos_rate_gt_0.6_from2010` lists rates above 0.5.
- **m4. Undated external figure.** "Nigeria primary OOS 9.07m (2023)" comes from WDI (sidecar present). The UNER series
  also shows implausible jumps, for example India 1.72m (2023) then 0.12m (2024). External country series need the same
  jump screening applied to the supplied file.
- **m5. SDG 12 framing.** Learning outcomes belong to SDG 4. The "waste/yield" link to SDG 12 is a metaphor and needs to
  be argued, not assumed. Check it against the brief, which I did not read.
- **m6. Misreported n.** `oos_recency_vs_lays` reports `size` 139/41, which counts rows with missing LAYS. The means
  are computed on n = 116/32. Report the n used.
- **m7. Inconsistent n for the gender count.** The packet reports n=140 and I get 139. The sweep filters only on
  `oos_m` non-null, so one row has a missing female value and the share is NaN. Harmless, but n should be consistent.
- **m8. Inconsistent treatment of carried-forward values.** "LAYS level: 167 with real 2017/2018 (174 incl.
  carry-forward)", but the sweep uses `L[2020]` and `E[2020]`, which include the 20/80 carry-forwards. This is fine as a
  level, but the eligibility table and the code disagree on which wave is used.

## What would make the flagship defensible

1. Replace "invisible" with a three-way source audit per country: supplied file recent, WDI/UIS primary recent, or
   neither.
2. Recompute visibility as a curve over cutoffs and a year-matched ratio, naming India and China.
3. Test the coincidence of the blind spot with low learning or waste within region and income, with CIs. Keep only
   what survives.
4. Pair lost years with an access-inclusive measure, and disclose that the inverted U is an HCI identity.
5. Demonstrate the decision consequence with a ranking counterfactual before recommending measurement investment.
