# Project proposal: LearnYield

**Team Snickers · Victor Babaniyi · Education track · SDG 12 (Responsible Consumption and Production)**

## Problem statement

Hundreds of millions of children are out of school, and millions more attend school without reaching basic
learning. Every school year a child spends without learning uses up teachers' time, classrooms, textbooks and
public budgets, and those resources are effectively wasted. Every child who never enrols is human potential the
system never develops. Planners mostly see one number, the 257 million children and youth out of school
(UNESCO UIS, 2019). They rarely see the second leak, learning that doesn't happen inside school. They also rarely
see which of the two leaks to fix first in a given country. Where measurement fails, as in Nigeria (absent from the
standard global out-of-school dataset), resource planning fails with it.

**Problem in one sentence:** where are school years and education resources being wasted, through children out of
school, students lost between primary and secondary, and schooling that doesn't produce learning, and where would
targeted action recover the most?

## Objectives

1. **Where does education leak?** Measure, for each country, the years lost to non-enrolment and to low learning,
   and classify leak types (access, retention, quality).
2. **Who is left behind?** Gender parity at primary, secondary and tertiary level, and the sex split of out-of-school
   children.
3. **Where would targeted action yield the most?** A transparent priority index whose uncertainty is quantified, an
   intervention matched to each country's leak, and the learning, money and materials at stake, as ranges.
4. **Be honest about uncertainty.** Test every headline under alternative learning standards and weightings, and flag
   the countries the data cannot rank.

## Proposed solution

**LearnYield** is an open decision-support tool (a Streamlit web app plus a reproducible Python pipeline) for education
ministries, donors and NGOs.

- **The 14-year lens.** A child could spend 14 years in school (ages 4–17). World Bank Human Capital Index data split
  those years into learning-adjusted years, years lost to low learning, and years not enrolled. This puts access and
  quality in one currency for 172 countries, Nigeria included.
- **Country explorer.** A planner picks a country and, in under two minutes, sees:
  - its leak and its priority rank, with the rank's uncertainty range;
  - an action tier;
  - the recommended intervention mix (access, retention, foundational learning, reusable learning materials,
    sustainability curricula, girls' or boys' focus);
  - scenario payoffs.
- **Where to act first.** A priority ranking with user-adjustable weights. Action tiers come from rank survival
  across 2,000 random weightings, and countries with no learning data are listed separately.
- **Nigeria spotlight.** The out-of-school estimates side by side (7m–20m, by age range and method), a peer
  comparison, and a diagnosis.
- **Impact scenarios.** Learning-years at stake, and the textbooks, money and emissions saved by reuse. Every
  assumption is adjustable and only sourced factors are presented as facts.

## Data

- Four supplied Our World in Data files (UIS out-of-school counts, LAYS, enrolment by sex, share with no formal
  education).
- World Bank API indicators, downloaded by script with provenance: school-age population, HCI expected years,
  spending per student, GDP, pre-primary enrolment.
- Cited Nigeria estimates (UIS/GEM 2022, World Bank).
- Textbook cost and life (World Bank 2008), and a carbon factor per book (Wells et al. 2012).

## Expected outcomes

- A ranked, uncertainty-aware shortlist of where to act first. Angola, Mali, Niger, Nigeria and Yemen are in the
  top 20 in ≥80% of weightings under each of four weighting schemes.
- A matched intervention type for each country's leak, so access money goes where children aren't enrolled and
  learning money goes where they are enrolled but not learning.
- Quantified, assumption-transparent stakes: learning-years per cohort, plus textbooks, US$ and tCO₂e saved by reuse.
- A pipeline any ministry can rerun on its own data, as open code with 31 automated tests and continuous integration.

## Scope and limits

National averages only; no causal claims; impact figures are scenarios, not forecasts. LearnYield supports human
decisions and does not automate allocation. Full limitations are in the README and the app's Evidence page.
