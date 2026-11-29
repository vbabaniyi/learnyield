# Decision framework: typology, priority index, intervention matcher, impact (Missions 10–11)

Revised after the Mission 12 independent critique (`review/review_resolution.md`).

- **Reproduce:** `scripts/m10_decision.py` (code in `src/learnyield/decision.py`).
- **Outputs:** `data/processed/decision_table.{parquet,csv}`, `artifacts/m10_results.json`,
  `models/typology.joblib`, `reports/figures/P1_priority_sensitivity.png` and `T1_typology.png`.
- **Tests:** `tests/test_decision.py`.

## 1. Leak typology (brief Q1)

Leak scores (higher = worse):

| Score | Definition |
|---|---|
| **access** | 100 − primary NER |
| **retention** | Same-year primary − secondary NER (enrolment drop-off, floored at 0) |
| **quality** | (EYS − LAYS)/EYS, %: share of expected schooling below the HCI learning benchmark |

The method is k-means on z-scores. k (3–6) is chosen by bootstrap stability over 200 resamples. Clusters are named by
explicit ordered rules on the centroids (`decision.name_clusters`).

| k | Silhouette | Stability ARI median | ARI p10 |
|---|---|---|---|
| 3 | 0.48 | 0.89 | 0.39 |
| **4 (chosen: most stable with p10 ≥ 0.6 among 4–6, best silhouette)** | 0.42 | **0.81** | **0.70** |
| 5 | 0.41 | 0.78 | 0.69 |
| 6 | 0.40 | 0.85 | 0.70 |

| Type | n | Access | Retention | Quality | Primary intervention | Examples |
|---|---|---|---|---|---|---|
| **Access gap** | 7 | 44 | 34 | 46 | Access | CAR, Liberia, Mali, Niger, Pakistan, Sudan, South Sudan |
| **Retention leak** | 27 | 15 | 47 | 40 | Retention | Mozambique, Burundi, Ethiopia, Ghana, Côte d'Ivoire, Cameroon, Guatemala, Laos |
| **In school, not learning** | 37 | 9 | 14 | 35 | Foundational learning | India, Indonesia, Brazil, Colombia, Dominican Republic, Iran |
| **On track** | 38 | 5 | 4 | 19 | Maintain and monitor | Most high-income systems |

Coverage is 109 countries, because all three measures are needed. Nigeria is not typed (no secondary NER), so its
primary intervention comes from the larger leak in years.

## 2. Priority index (brief Q3)

| Component | Default weight | Definition |
|---|---|---|
| Scale | 0.40 | Learning-years lost per cohort: (14 − LAYS) × school-age population / 12 |
| Severity | 0.40 | 1 − LearnYield: the share of the 14 possible years that are not learning-adjusted |
| Gender gap | 0.20 | max(|1 − GPI| at primary, secondary): gaps against either sex count |
| Stagnation | **0 (off)** | −(LAYS 2020 − 2017). Off because H3 is a null result and country changes mostly reflect HCI revisions (critic M5) |

- Each component is percentile-ranked. A missing component is set to the median (neutral) and flagged.
- The weights are a **value judgement**, adjustable in the app.

**Weight sensitivity** (uniform prior over the 3 active components, 2,000 draws):
- Spearman correlation with the default ranking: median 0.93, 5th percentile 0.79.
- 11 countries are in the top 20 under ≥80% of weightings.

**Prior sensitivity** (critic M6). Countries in the top 20 under ≥80% of weightings, by prior:

| Prior | Countries |
|---|---|
| Uniform, 3 components | 11 |
| Dispersed Dirichlet(0.5) | 9 |
| Concentrated near the defaults | 15 |
| Uniform including stagnation | 8 |

**Robust under all four priors: Angola, Mali, Niger, Nigeria, Yemen.**

## 3. Uncertainty-to-action tiers

| Tier | Rule (uniform prior, 3 components) | Countries |
|---|---|---|
| 1 Act now | Top 20 in ≥80% of weightings and no data gaps | Niger, Chad, Mali, Pakistan, Côte d'Ivoire, South Africa |
| 2 Act, and fill data gaps | Top 20 in ≥80%; missing trend, parity or drop-off | Angola, Yemen, **Nigeria**, Afghanistan, South Sudan |
| 3 Prepare reversible action | Top 20 in 30–80% | Ethiopia, Tanzania, Bangladesh, Sudan, Rwanda, Iraq, Guinea, DR Congo, Uganda, CAR, Liberia, Burundi, Benin, Philippines, Togo |
| 4 Monitor | Top 20 in under 30% | 18 |
| 5 Lower priority on current evidence | Never in the top 20 (rank ranges can still be wide) | 125 |
| *Unranked* | No HCI learning data | 40 countries, listed separately (e.g. Somalia, Eritrea, Syria) |

The 80% and 30% cut-offs are decision rules, not confidence levels.

## 4. Intervention matcher

Primary intervention comes from the **typology**. For untyped countries it comes from the larger leak in years.

| Intervention | Triggered when | Countries |
|---|---|---|
| Access | Primary NER < 85% or years not enrolled > years lost to low learning | 56 |
| Retention | Same-year drop-off ≥ 20 pts | 42 |
| Foundational learning | ≥ 30% of expected schooling below the HCI benchmark | 107 |
| Reusable learning materials | With foundational learning or retention, outside high income | 100 |
| Sustainability curricula | School-age population growth ≥ 20% (2010–20) and LAYS below median | 38 |
| Girls' / boys' focus | GPI < 0.97 at primary or secondary / boys' drop-off > girls' + 2 pts with secondary GPI > 1.03 | 32 / 28 |

Primary interventions: Foundational learning 84 · Maintain and monitor 38 · Retention 27 · Access 23.

## 5. Impact scenarios (brief §8). Scenarios, not intervention effects

| Measure | Method |
|---|---|
| Learning-years **at stake** | Learning shortfall × share closed (5 / 10 / 20%, **pure assumption**) × one cohort |
| Indicative public spending associated with the shortfall | Public spending per student × enrolled students × share below benchmark. Inherits the benchmark; mixed years; **not a saving, never a headline** |
| Retention | Students lost at transition × 6 years of primary spending (proxy drop-off) |
| Materials (**gross**, before reuse-programme costs) | Students × books (2 / 3 / 4) × (1/baseline life (3 / 2 / 2 y) − 1/reuse life (5 / 5 / 6 y)). × US$4–6 (World Bank 2008, an SSA-secondary proxy). × 2.71 kg CO₂e (Wells et al. 2012, paperback proxy) |

**Tier 1–3 countries (26)**:

| Measure | Low | Central | High |
|---|---|---|---|
| Learning-years at stake per cohort | 6.6m | 13.2m | 26.3m |
| Books saved per year | 48m | 163m | 241m |
| US$ saved per year (gross) | 0.19bn | 0.81bn | 1.45bn |
| tCO₂e avoided per year | 0.13m | 0.44m | 0.65m |

**Nigeria:**
- Learning-years at stake: 1.3m / 2.6m / 5.3m per cohort.
- Reuse savings: 5.7m / 19.4m / 28.7m books; US$23m / 97m / 172m; 16k / 52k / 78k tCO₂e a year.
- Spending and retention waste are **not estimated** (no data).

**Value of knowing:** current book life is unmeasured and drives most of the materials range. Measuring it
should come before any materials investment.
