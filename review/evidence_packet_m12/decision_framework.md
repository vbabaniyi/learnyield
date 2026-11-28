# Decision framework: typology, priority index, intervention matcher, impact (Missions 10–11)

Reproduce: `scripts/m10_decision.py` (code in `src/learnyield/decision.py`). Outputs:
`data/processed/decision_table.{parquet,csv}`, `artifacts/m10_results.json`, `models/typology.joblib`,
`reports/figures/P1_priority_sensitivity.png` and `T1_typology.png`. Tests: `tests/test_decision.py`.

## 1. Leak typology (brief Q1)

The leak scores (higher = worse):
- **access** = 100 − primary NER
- **retention** = same-year primary − secondary NER (drop-off, floored at 0)
- **quality** = (EYS − LAYS)/EYS, %

Method: k-means on z-scores, k chosen from 3–6 by bootstrap stability (200 resamples). Clusters are named by
explicit ordered rules on centroids, shown in `decision.name_clusters`.

| k | Silhouette | Stability ARI median | ARI p10 |
|---|---|---|---|
| 3 | 0.48 | 0.89 | 0.39 |
| **4 (chosen)** | 0.42 | **0.81** | **0.70** |
| 5 | 0.41 | 0.78 | 0.69 |
| 6 | 0.40 | 0.85 | 0.70 |

| Type | n | Access | Retention | Quality | Examples |
|---|---|---|---|---|---|
| **Access gap** | 7 | 44 | 34 | 46 | CAR, Liberia, Mali, Niger, Pakistan, Sudan, South Sudan |
| **Retention leak** | 27 | 15 | 47 | 40 | Mozambique, Burundi, Ethiopia, Ghana, Côte d'Ivoire, Cameroon, Guatemala, Laos |
| **In school, not learning** | 37 | 9 | 14 | 35 | India, Indonesia, Brazil, Colombia, Dominican Republic, Iran |
| **On track** | 38 | 5 | 4 | 19 | Most high-income systems |

- **Coverage:** 109 countries (all three measures needed). Nigeria is **not** typed (no secondary NER), and the
  app says so. Nigeria's diagnosis uses the 14-year decomposition instead.
- **Consistency check:** 28 of 34 Access-gap and Retention-leak countries are enrolment-dominant in the
  decomposition. 74 of 75 In-school-not-learning and On-track countries are quality-dominant.

## 2. Priority index (brief Q3)

| Component | Default weight | Definition |
|---|---|---|
| Scale | 0.35 | Learning-years lost per cohort: (14 − LAYS) × school-age pop / 12 |
| Severity | 0.35 | 1 − LearnYield = share of the 14 possible years not becoming learning |
| Gender gap | 0.15 | max(|1 − GPI| at primary, secondary) |
| Stagnation | 0.15 | −(LAYS 2020 − 2017); carry-forwards = missing |

- Each component is percentile-ranked; a missing component is set to the median (neutral) and flagged.
- Weights are normalised and adjustable in the app.
- The default weights are a **judgement** (half on scale and severity of learning loss), not an estimate.

**Weight sensitivity** (2,000 Dirichlet(1,1,1,1) weightings, i.e. uniform over every possible combination):
- Spearman vs default ranking: median 0.86, 5th percentile 0.41. The full ranking is sensitive.
- **The top is robust: 8 countries are in the top 20 under ≥80% of weightings.** Tanzania 88%,
  Bangladesh 94%, Ethiopia 82%, Mali 94%, Angola 91%, Niger 83%, Yemen 90%, Nigeria 85%.

## 3. Uncertainty-to-action tiers

| Tier | Rule | Countries |
|---|---|---|
| 1 Act now | Top-20 in ≥80% of weightings and no data gaps | Tanzania, Ethiopia, Mali, Niger |
| 2 Act, and fill data gaps | Top-20 in ≥80% of weightings; missing trend, parity or drop-off | Bangladesh, Angola, Yemen, **Nigeria** |
| 3 Prepare reversible action | Top-20 in 30–80% of weightings | Sudan, South Sudan, Chad, DR Congo, Afghanistan, Cameroon, Uganda, Iraq, Philippines, Pakistan, Guinea, Madagascar, CAR, Rwanda, Liberia, Benin, Tajikistan |
| 4 Monitor | Top-20 in under 30% of weightings | 47 |
| 5 Not a priority on current evidence | Never in the top 20 | 97 |

The thresholds (80% and 30%) are decision rules, chosen so that "act" requires a ranking that survives most
reasonable value judgements. They are not statistical confidence levels.

## 4. Intervention matcher

Rules, all shown in the app:

| Intervention | Triggered when | Countries |
|---|---|---|
| Access | Primary NER <85% or enrolment leak > quality leak | 56 |
| Retention | Same-year drop-off ≥20 pts | 42 |
| Foundational learning | Quality leak > enrolment leak or ≥40% of schooling not learning | 150 |
| Reusable learning materials | Accompanies foundational learning or retention | 164 |
| Sustainability curricula | School-age pop growth ≥20% (2010–20) and LAYS below median | 38 |
| Girls' focus / boys' focus | GPI <0.97 at primary or secondary / boys' drop-off >2 pts above girls' with secondary GPI >1.03 | 32 / 28 |

**Primary intervention** = the one addressing the largest leak in years:
- Foundational learning: 127 countries
- Access: 38
- Retention: 7

## 5. Impact scenarios (brief §8)

**All are scenarios, not intervention effects.**

| Waste type | Method | Inputs |
|---|---|---|
| Learning | Quality leak × share closed (5 / 10 / 20%) × one cohort (school-age pop / 12) | HCI; scenario shares |
| Spending | Public spending per student × enrolled students × share of schooling not producing learning | WDI (latest ≥2010); proportional allocation assumed |
| Retention | Students lost at transition (one entry cohort × drop-off) × 6 years of primary spending | Proxy drop-off; WDI spending |
| Materials | Students × books per student × (1/baseline life − 1/reuse life); × US$4–6; × 2.71 kg CO₂e | **Sourced:** price (World Bank 2008), CO₂e (Wells et al. 2012). **Assumed:** books per student (2 / 4 / 6), baseline life (3 / 2 / 1 y), reuse life (5 / 5 / 6 y) |

**Tier 1–3 countries (25)** (low / central / high):

| Measure | Low | Central | High |
|---|---|---|---|
| Learning-years recovered per cohort | 6.4m | 12.8m | 25.7m |
| Books saved per year | 45m | 204m | 850m |
| US$ saved per year | 0.18bn | 1.0bn | 5.1bn |
| tCO₂e avoided per year | 0.12m | 0.55m | 2.3m |

Public spending on schooling that does not become learning: **US$5.8bn per year** in the 18 of those
countries with spending data.

**Nigeria:**
- Quality leak 5.15 years (51% of expected schooling).
- Learning-years recovered per cohort: 1.3m / 2.6m / 5.3m.
- Reuse savings: US$23m / 129m / 645m per year and 16k / 70k / 291k tCO₂e.
- Spending waste **not estimated**: no WDI spending-per-student data.
- Retention waste **not estimated**: no secondary NER.

**Value of knowing:** the materials range spans about 28×. Most of that comes from the unmeasured baseline
book life. Measuring current book life is the cheapest way to narrow it, and it should come before any
materials investment.
