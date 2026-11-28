# Research strategy (Mission 3)

Evidence used to score candidates: `artifacts/forensics.json` (Mission 2) and `artifacts/m03_sweep.txt`
(`scripts/m03_feasibility_sweep.py`). All Mission 3 numbers are **exploratory**. Mission 6 confirms them with
uncertainty.

## 1. What would other participants produce?

| Tier | Likely submission |
|---|---|
| Average | Charts of OOS totals, LAYS by country and enrolment by sex; a dashboard of descriptive tables; "Africa lags" conclusions |
| Competent | The same, plus rates per population, a k-means typology, and a ranked list of priority countries |
| Top tier | A clear SDG 12 waste framing, a priority index with interventions, impact estimates, and a polished app |
| **What is likely missed** | (1) The 257m headline is mostly **modelled**: the countries with the most out-of-school children have no recent country figure, so any ranking built on the supplied file silently drops them. (2) Absolute learning waste peaks in **middle-income** systems, not the poorest. (3) Spending per student adds almost no predictive information about learning beyond GDP. (4) The gender story **reverses** depending on whether you count countries or children. |

Overused approaches to avoid: unconditional correlation heatmaps; ranking countries by raw OOS counts
(population size dominates); presenting 2020 LAYS as a trend; any causal claim about spending.

## 2. Candidate research questions (12)

Scores are 1–5 (5 = best; for "Interpretation risk" and "Implementation", 5 = lowest risk or cost). They are
**subjective judgements** informed by the sweep, not measurements.

| # | Candidate | Discovery mechanism | Orig | Data | Stat | Stake | Pract | Feas | Diff | Viz | Risk | Impl | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | **How much of the out-of-school problem is invisible to country-level data, and does the blind spot coincide with the greatest waste?** | Missingness as information; data blind spots | 5 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 4 | 5 | **47** |
| C2 | Does absolute learning waste (EYS − LAYS) peak in middle-income systems (an access–quality trap)? | Threshold / nonlinear | 4 | 5 | 4 | 4 | 4 | 5 | 4 | 4 | 4 | 5 | **43** |
| C3 | Which leak dominates each country (access / retention / quality), and do leaks co-occur or substitute? | Hidden heterogeneity; typology | 3 | 4 | 3 | 5 | 5 | 4 | 3 | 4 | 3 | 4 | **38** |
| C4 | Does the gender gap reverse depending on whether we count countries or children? | Simpson-type aggregation | 4 | 4 | 4 | 4 | 4 | 5 | 4 | 4 | 4 | 5 | **42** |
| C5 | Does spending per student carry information about learning beyond national income? | Information value; conventional wisdom | 4 | 3 | 3 | 5 | 4 | 4 | 4 | 3 | 2 | 4 | **36** |
| C6 | Which countries produce far less learning than their enrolment predicts (Ghana, Philippines, Nigeria) or far more (Singapore, Estonia)? | Contradictions between variables | 3 | 5 | 4 | 4 | 4 | 5 | 3 | 4 | 3 | 5 | **40** |
| C7 | Where is near-universal primary enrolment followed by a large secondary drop-off? (brief §5.7) | Brief requirement | 2 | 3 | 3 | 5 | 4 | 4 | 2 | 3 | 3 | 5 | **34** |
| C8 | How sensitive is the priority ranking to subjective index weights? | Fragility | 3 | 5 | 4 | 4 | 4 | 5 | 4 | 4 | 5 | 4 | **42** |
| C9 | Where do low learning and fast school-age population growth combine (the sustainability-literacy gap)? | Stakeholder decision | 3 | 4 | 3 | 4 | 4 | 4 | 3 | 4 | 3 | 4 | **36** |
| C10 | Do the Nigerian out-of-school estimates disagree because of age range and method, and what does each imply for resource planning? | Information asymmetry | 3 | 2 | 2 | 5 | 4 | 3 | 4 | 3 | 3 | 3 | **32** |
| C11 | Did out-of-school numbers stagnate after 2010 while rates fell? (a population-growth treadmill) | Divergence | 3 | 3 | 3 | 4 | 3 | 3 | 3 | 4 | 3 | 4 | **33** |
| C12 | Does the no-formal-education share predict current out-of-school rates (intergenerational persistence)? | Lagged structure | 3 | 3 | 2 | 3 | 3 | 4 | 3 | 3 | 2 | 4 | **30** |

## 3. Selection

**Flagship (C1, with C2 as the waste measure):**
> *Where are school years being wasted, and how much of that waste sits where the data cannot see?*

**Thesis:**
> Education's biggest yield losses sit where measurement is weakest. The supplied out-of-school data backs only
> 28% of the 2019 global total with a country figure from 2015 or later (62% from 2010 on), and the missing
> countries have the lowest learning. A planner who ranks countries from the visible data alone would direct
> money away from the largest leaks. LearnYield therefore ranks countries **and** flags the ones where the
> first investment should be measurement.

**Supporting investigations (at most three):**

1. **S1. Leak typology and the access–quality trap (C3 + C2 + C6).**
   - What it shows: which leak dominates each country, and evidence that absolute learning waste peaks at
     middle income.
   - Why it matters: it explains why "enrol more children" alone moves countries into the quality leak.
   - Feeds: the intervention matcher.
2. **S2. Who is left behind depends on what you count (C4).**
   - Countries: boys lag more often (secondary and tertiary; boys are the majority out of school in 51
     countries against 17 for girls).
   - Children: girls lag where most out-of-school children live (Sub-Saharan Africa: 54.4m girls, 48.0m boys).
   - Recommendation: gender targeting by country type, not a global rule.
3. **S3. How fragile is the priority ranking? (C8 + C5.)**
   - Weight-sensitivity of the index.
   - Whether spending adds information beyond income. It is shown as a null or weak result: **association
     only, no causal claim**.
   - This answers the "Complexity Dividend / Information Value" requirement honestly.

**Required by the brief and kept as building blocks, not as separate stories:** C7 (retention-leak list),
C9 (sustainability-literacy reach), C10 (Nigeria estimate range).

**Rejected or deferred:**
- C11: ragged OOS panels make the numbers-vs-rates decomposition unreliable for the countries that matter.
- C12: weak identification, low decision value.

## 4. Competitive differentiation matrix

| Conventional approach | LearnYield approach | Originality | Defensible | Feasible | Practical | Complexity | Cost | Pitch value | Criteria served |
|---|---|---|---|---|---|---|---|---|---|
| Rank countries by OOS count | Rank by a rate-based leak index **plus** a "visibility" flag; count invisible children explicitly | High | High (arithmetic on published aggregates) | High | High | Low | Low | Very high (the opening hook) | Problem relevance, Innovation, Insights |
| Report LAYS by country | Lost learning years and the % of schooling wasted, shown as an inverted-U across income | Med–High | High | High | High | Low | Low | High | Problem relevance (SDG 12), Insights |
| k-means on everything | Three interpretable leak scores → 4–6 named types, with bootstrap stability | Medium | Medium–High | High | High | Medium | Medium | High | Technical, UX |
| Fixed-weight index | User-adjustable weights, with rank stability across 1,000 random weightings | Med–High | High | High | High | Medium | Low | High | Technical, Q&A defence |
| "Girls are left behind" | Country-weighted vs child-weighted parity, side by side | High | High | High | Medium–High | Low | Low | High | Insights, Case understanding |
| Predict LAYS with ML | Show that spending carries little information beyond income; the simplest model is enough | Medium | Medium (association only) | High | Medium | Low | Low | Medium | Technical, Interpretation |
| Point impact numbers | Low / central / high ranges with every assumption on screen | Medium | High | Medium (needs cited factors) | High | Low | Medium | High | Impact & scalability |

## 5. Risks to the thesis

- **Visibility ratio:** countries' latest values from different years are set against a 2019 aggregate.
  Mitigation: report both cutoffs, show the per-region breakdown, and call it an approximate share.
- **The countries missing OOS data might just be ones UIS chose not to publish.** That is still the point: a
  planner using published country data cannot see them.
- **The middle-income peak in lost years could be mechanical** (you need years in school to lose them).
  Mitigation: show both absolute years and share, and say that the mechanism is the point (access gains
  without quality turn into waste).
- **Spending-vs-income is association only** (n = 134; endogeneity, reverse causality).
