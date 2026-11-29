# Likely questions and evidence-backed answers

Keep each answer under 30 seconds: answer, number, where it's shown.

### On the data

**1. "Which Nigeria out-of-school number is right?"**
None of them is "the" number; they count different things.
- **20m** covers ages 6–18, from the UIS/GEM model combining surveys with administrative data.
- **9.07m to 9.6m** cover primary age only.
- **Under 7m** is the Minister's January 2020 figure, method not stated. In 2022 a ministry spokesman described the
  government's general approach as births minus school-census enrolment. Both come via a newspaper, not an official
  release.

Only the 20m matches the supplied file's scope (primary and secondary). LearnYield shows all four and diagnoses Nigeria
from learning and enrolment data instead. *(App: Nigeria spotlight; sources in `data/external/SOURCES.md`.)*

**2. "Why is Nigeria missing from the dataset?"**
The supplied Our World in Data file simply has no Nigeria rows. It isn't alone: 22 Sub-Saharan countries lack a country
figure from 2015 on (e.g. DR Congo, Kenya, Tanzania). UIS publishes modelled regional totals, and the World Bank carries
a primary-age figure for Nigeria (9.07m, 2023). We don't claim the children are invisible to everyone, only to this
standard extract.

**3. "Why trust 2018 learning data for Nigeria?"**
It's the latest real value. The 2020 figure repeats 2018 for Nigeria and 19 other countries, so we never treat it as a
trend. And we say openly that the 2017→2018 jump (4.25 → 5.04) mostly reflects a revised enrolment estimate.

**4. "Primary minus secondary enrolment isn't a dropout rate."**
Correct, and we label it "enrolment drop-off". We compute it only from same-year pairs (125 countries). It's a proxy
for the retention leak, used to flag the 19 countries where it exceeds 20 points.

### On the method

**5. "Isn't 'years lost to low learning' just an artefact of the World Bank's 625 benchmark?"**
Partly, yes, and we show it.
- 625 is the TIMSS advanced benchmark, so even Singapore shows a small shortfall.
- We recompute everything at 575, 550 and 500, and the app has a selector.
- What survives every standard: low-income countries lose more years to non-enrolment.
- What survives as a magnitude: the learning loss is 0.7–1.3× the enrolment loss.

**6. "Isn't the income pattern just how the HCI is built?"**
Largely, yes. One cut-off near 10 expected years reproduces 99% of the classifications. We present it as a transparent
triage rule, not as a discovery. The value is having the rule, a typology and a matched intervention together in one
tool.

**7. "Why these index weights?"**
They are a value judgement, so we don't rely on them.
- Defaults are 0.4 scale, 0.4 severity, 0.2 gender gap.
- We drew 2,000 random weightings under four weighting schemes.
- Angola, Mali, Niger, Nigeria and Yemen are top 20 under all four.
- Action tiers come from how often a country stays in the top 20, not from one weight choice.

**8. "Why did you switch off 'stagnation'?"**
Learning change from 2017 to 2020 is statistically indistinguishable from zero (median −0.05 years, p = 0.11), and
country changes mostly reflect HCI data revisions. Weighting that would rank noise. It stays available as a slider.

**9. "Did you use machine learning?"**
Yes, as a test. Random forests and gradient boosting never beat a linear model on held-out countries (error 0.66 years).
Adding spending per student gave no measurable gain beyond income. That's inconclusive, not a null: the two
correlate at 0.95, so this data can't separate them. So we kept the simplest model, as a benchmark
only. It's never used to rank countries.

**10. "Is any of this causal?"**
No. The decomposition is an accounting identity, and the impact figures are scenarios with every assumption shown. We
say what is at stake, not what a programme will achieve.

### On impact and use

**11. "Where do the textbook and CO₂ numbers come from?"**
Two factors are sourced: US$4–6 per textbook (World Bank 2008) and 2.71 kg CO₂e per printed book (Wells et al. 2012).
Books per student and book life are assumptions you can change in the app, so the result is a range. The range is wide
mainly because book life isn't measured. Measuring it is our first recommendation.

**12. "How does this scale?"**
- It's open code with one command to regenerate everything from public data, and 31 automated tests.
- The method is generic: any table of expected years and learning-adjusted years by unit, plus enrolment, works. A
  sub-national version would need state-level learning data. It isn't built yet, and we say so.

**13. "What can't the data tell you?"**
- Anything below national level.
- Why learning is low.
- The effect of any intervention.
- Anything about 40 countries with no learning data, e.g. Somalia, Eritrea and Syria. We list those as a measurement
  gap, never as "not a priority".

**14. "What did the independent reviews change?"**
- The first review rejected our original thesis, "the data goes dark where the children are", because World Bank
  primary-age data covers most of those countries.
- The second showed the learning loss depends on the benchmark and that the income pattern is near-mechanical.
- We changed the headline both times. It's logged in `review/review_resolution.md`.

**15. "How is this SDG 12?"**
School years, teachers' time, textbooks and budgets are resources, and learning is their yield. Years in school
without learning consume those resources without the yield. Non-enrolment is a different loss: human potential never
developed. Textbook reuse is the direct materials lever: fewer books
printed, less paper and CO₂.
