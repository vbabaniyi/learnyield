# Statistical confirmation and robustness (Mission 6)

> **Update after the Mission 12 critique (2026-11-29).** A learning-standard sensitivity is now part of
> `m06_statistics.py` (`benchmark_sensitivity`):
>
> | Standard | Low learning (y) | Not enrolled (y) | Ratio | Quality-dominant countries | EYS cut-off (accuracy) | Low-income enrolment-dominant |
> |---|---|---|---|---|---|---|
> | 625 (HCI default) | 3.80 | 2.85 | 1.33 | 127/172 | 10.05 (0.99) | 0.95 |
> | 575 | 3.16 | 2.85 | 1.11 | 118 | 10.17 (0.95) | 1.00 |
> | 550 | 2.80 | 2.85 | 0.98 | 100 | 10.57 (0.87) | 1.00 |
> | 500 | 2.01 | 2.85 | 0.70 | 51 | 13.94 (0.70) | 1.00 |
>
> **Revised verdicts:**
> - **H1** (World: low learning > non-enrolment) is **not robust**: it holds at 625 and 575 and flips at 550. It is
>   replaced by the magnitude claim (ratio 0.7–1.3).
> - **H2** is **robust only for low-income countries** (enrolment-dominant under every standard). For middle and high
>   income it depends on the standard, and the income pattern largely follows from the HCI construction, so it is
>   presented as a triage rule.
> - The ages 6–17 variant is withdrawn: the adjustment was asymmetric (critic M2).
> - H3–H6 are unchanged.


Reproduce: `scripts/m06_statistics.py`, which writes `artifacts/m06_results.json` and
`artifacts/m06_robustness.csv`. Bootstrap = 1,000 country resamples (5,000 for medians). Confirmatory p-values
are Holm-adjusted together. Everything here is **association and accounting, not causation**.

## Verdicts

| ID | Claim from Mission 5 | Verdict | Evidence |
|---|---|---|---|
| **H2** | **Which leak dominates depends on income: enrolment in low-income countries, quality in upper-middle and high income** | **CONFIRMED, robust in all 9 variants** | Share of countries where enrolment dominates: low income 0.65–1.00; upper-middle 0.06–0.18; high 0.00–0.02 |
| H2b | Lower-middle-income countries are split | **CONFIRMED as contested** | Enrolment-dominant share swings 0.19–0.64 across variants. This group needs country-level diagnosis |
| **H1** | Child-weighted World: quality leak > enrolment leak | **CONDITIONAL** | Ages 4–17: +0.95 years (CI 0.13–1.51), but it fails when India and China are excluded (CI −0.16 to 1.11), when the EYS carry-forward countries are excluded (CI −0.26 to 1.80, n=91), and under a 20% HLO error stress. Break-even: the quality leak would have to be overstated by **>25%**. **Ages 6–17** (pre-primary shortfall removed with SE.PRE.ENRR): **3.81 vs 2.06 years, CI of difference 1.05–2.27, robust** |
| H3 | Learning did not improve 2017 → 2020 | **NULL RESULT** (no detectable change) | Median −0.054 (95% CI −0.161 to +0.056), 47% improved, Wilcoxon p=0.11 (Holm 0.23), n=137. 2017 → 2018: +0.04, p=0.07 |
| H4 | Fewer countries where girls lag at primary than in 2000–04 | **CONFIRMED** | 34 → 14 of the same 110 countries; 21 improved, 1 worsened; McNemar exact p=1.1e-5 (Holm 3.3e-5) |
| H5 | Boys' primary → secondary drop-off exceeds girls' | **CONFIRMED** (small effect) | Median boys − girls = +1.3 pts; boys larger in 91 vs 34 countries; Wilcoxon p=8e-8 (Holm 3e-7), n=125 |
| H6 | Spending per student carries information about LAYS beyond GDP | **INCONCLUSIVE** (cannot be separated) | 10×20 repeated CV MAE: GDP 0.919 vs GDP + spending 0.931 (no gain); coefficient 0.32 (CI −0.72 to 1.36), p=0.55; corr(log GDP, log spending)=0.95; n=111, same-year spending and GDP 2014–18 |

## H1/H2 robustness grid

| Variant | n | Quality leak | Enrolment leak | Diff (CI) | H1 holds | Low-income enrolment-dominant | Lower-middle | Upper-middle | High |
|---|---|---|---|---|---|---|---|---|---|
| Baseline (HCI 2020, child-weighted, ages 4–17) | 169 | 3.80 | 2.85 | 0.95 (0.13, 1.51) | yes | 0.95 | 0.48 | 0.10 | 0.00 |
| Unweighted | 172 | 3.47 | 2.71 | 0.77 (0.37, 1.14) | yes | 0.95 | 0.49 | 0.10 | 0.00 |
| Excluding India and China | 167 | 3.72 | 3.25 | 0.47 (−0.16, 1.11) | **no** | 0.95 | 0.49 | 0.10 | 0.00 |
| Excluding the 80 EYS carry-forwards | 91 | 3.92 | 2.95 | 0.97 (−0.26, 1.80) | **no** | 0.92 | 0.54 | 0.11 | 0.00 |
| Excluding the 20 LAYS carry-forwards | 149 | 3.73 | 2.68 | 1.05 (0.17, 1.71) | yes | 0.93 | 0.45 | 0.09 | 0.00 |
| HCI 2018 wave | 163 | 3.71 | 2.95 | 0.76 (0.02, 1.40) | yes | 1.00 | 0.53 | 0.09 | 0.00 |
| **Ages 6–17 (pre-primary shortfall removed)** | 167 | 3.81 | 2.06 | 1.74 (1.05, 2.27) | yes | 0.74 | 0.29 | 0.08 | 0.00 |
| Bound: enrolment leak − 2 years | 169 | 3.80 | 1.24 | 2.56 (1.80, 3.02) | yes | 0.65 | 0.19 | 0.06 | 0.00 |
| Stress: quality leak × 0.8 | 169 | 3.04 | 2.85 | 0.19 (−0.57, 0.83) | **no** | 1.00 | 0.64 | 0.18 | 0.02 |

**Pre-primary adjustment:**
- HCI approximates enrolment at ages 4–5 with the pre-primary enrolment rate.
- Expected pre-primary years ≈ 2 × min(GER, 100)/100, using the latest SE.PRE.ENRR value from 2010–2020.
- The shortfall (2 − that) is removed from the enrolment leak. This is an approximation of the HCI construction.

## What this changes in the story

1. **The headline is H2, not H1.** "The leak changes with development, so the prescription must too" survives
   every test. The claim "worldwide, quality is the bigger leak" is stated only for **school ages 6–17**,
   alongside its ages 4–17 counterpart and its dependence on India and China. *This choice was made after
   seeing results*, and it is reported here as such (D031).
2. The "learning stalled" claim becomes a **null result**: no detectable change 2017–2020.
3. The spending question gets an honest **"the data cannot tell"**, not "spending doesn't matter".
4. Gender: two confirmed, modest findings. Primary parity against girls has improved sharply; boys drop off
   slightly more between primary and secondary.

## Limitations of these tests

- Country bootstrap treats countries as exchangeable draws, which they are not (a census of countries). The
  CIs describe sensitivity to composition, not sampling error.
- HLO measurement error is not quantified by the source; the 20% stress is a scenario, not an estimate.
- The ages 6–17 adjustment depends on gross pre-primary ratios (which can exceed 100; clipped).
