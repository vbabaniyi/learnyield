# Research strategy (Mission 3), v3 after the second independent critique

> **v3 (2026-11-29). This box is authoritative and supersedes the v2 thesis below.** The Mission 12 critic showed
> that the "quality leak" is relative to the HCI's 625 benchmark (TIMSS advanced). At a 550 standard the World
> comparison reverses. Which leak dominates by income is close to a restatement of the HCI construction (one
> expected-years cut-off near 10 reproduces 98.8% of classifications).
>
> **Current thesis.** "The 257 million out of school are half the story."
> - Worldwide, years lost to low learning are **0.7–1.3× the years lost to non-enrolment** under every learning
>   standard tested (500–625). An out-of-school-only strategy addresses about half the loss.
> - In **low-income countries, non-enrolment is the larger leak under every standard** (95–100%).
> - Elsewhere, which leak is larger depends on the learning standard, so LearnYield shows both leaks, lets the planner
>   pick the standard, and matches interventions using a leak typology.
> - The income pattern is offered as a transparent triage rule (expected years ≳10 means low learning is the larger
>   leak at 625), not as a discovery.
>
> Resolution: `review/review_resolution.md`.

## v2 record (superseded)

> **v2 (2026-11-28):** the v1 flagship ("the data goes dark where the children are") was rejected by the
> independent critic (`review/critic_m3.md`). Its central claim, that these children are invisible to
> country-level data, is contradicted by WDI/UIS primary-age data for 51 of the 70 "invisible" countries, and
> the "access–quality trap" is an algebraic consequence of HCI construction. The resolution is in
> `review/review_resolution.md`. Section 0 supersedes the v1 record below it.

## 0. v2 selection (authoritative)

**Flagship question:**
> *Of the 14 years of school a child could get, how many become learning, and is the leak mainly children
> not enrolled or children enrolled but not learning?*

**Method:** the 14-year yield decomposition, an accounting identity on World Bank HCI components
(172 countries):
`14 = LAYS (learning) + (EYS − LAYS) (quality leak) + (14 − EYS) (enrolment leak: access + retention)`.

The **LearnYield** score is `LAYS / 14`, the share of possible school years that become learning.

**Thesis:**
> The headline problem ("257m out of school") is the smaller leak. Child-weighted, a school-age child loses
> about 3.9 years to schooling that doesn't produce learning and about 3.0 years to not being enrolled. Which
> leak dominates shifts with development:
> - Enrolment dominates in 95% of low-income countries.
> - Quality dominates in 89% of upper-middle-income countries and in all high-income ones.
> - Lower-middle-income countries are split (51% quality-dominant), so a single global prescription
>   misallocates.
>
> LearnYield diagnoses each country's leak and matches it to an intervention type.
> (Exploratory figures; confirmed with uncertainty in Mission 6.)

**Supporting investigations:**

1. **S1. Within the enrolment leak: access or retention?**
   - Source: the supplied OOS rates and same-year primary→secondary drop-off.
   - Gives: the "retention-leak" list (19 countries with primary ≥90% and drop-off ≥20 points), and an access
     list (high OOS rate, low primary NER).
   - Coverage is stated for every country.
2. **S2. Who is left behind (brief Q2), reported straight.**
   - Parity by level: World near parity; girls the majority of out-of-school children in SSA and the Sahel;
     boys lag more often at secondary and tertiary.
   - Gender gaps feed the priority index. No novelty claim.
3. **S3. Fragility of the priority ranking.**
   - Rank stability under random weights.
   - Inclusion or exclusion of countries lacking OOS data.
   - Pre-primary years in or out of the enrolment leak.
   - The spending-vs-income check is reported as inconclusive (CV, CI).

**Caveats stated up front:**
- The decomposition is an identity: it attributes, it does not explain causes.
- Ages 4–5 count toward the enrolment leak (pre-primary is often optional).
- HLO test vintages differ by country.
- EYS 2020 is carried forward from 2018 for 80 countries.
- Child weights use WB school-age population, with the latest available year where 2020 is missing.

**Rescored after critique** (same 10 criteria, max 50):
- v2 flagship: 41. Originality 3: the decomposition is simple, but framing it as a yield ledger is new for this
  brief. Statistical defensibility 5: an identity, uncertainty only from inputs. Data 5: 172 countries.
- v1 C1 (visibility): falls to 29, because originality, defensibility and data scores were cut after C1–C4.
- C2: withdrawn as a "discovery". C4 (gender reversal): withdrawn (fails at World level).

# v1 record (superseded)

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
