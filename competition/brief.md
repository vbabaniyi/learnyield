# LearnYield: Combined Challenge Brief

**Education Track · SDG 12 (Responsible Consumption and Production)**
**Solution name:** LearnYield · **Tagline:** *Turn school years into learning, not waste.*

Participant: [NAME] · Team: [TEAM NAME] · Submission lock: [DEADLINE DATE AND TIME] (plan assumes 24 hours)

> **How to read this brief.** It merges `Education.docx` with a profile of the four supplied datasets.
> **[RULE]** items are verified organiser requirements and cannot be changed. **[DECISION]** items are choices
> made for this project where the source was silent. **[DATA]** items were verified by profiling the files.
> If this brief conflicts with `Education.docx` on a rule, the original wins.

---

## 1. The problem in one sentence

**Where are school years and education resources being wasted, through children out of school, students lost
between primary and secondary, and schooling that doesn't produce learning, and where would targeted action
recover the most learning per dollar and per unit of material?**

This sharpens the organisers' problem statement: hundreds of millions of children out of school, millions more in
school without learning, and inefficiently used educational resources, framed through SDG 12 **[RULE]**.

## 2. What LearnYield is

A decision-support tool for an education ministry, donor or NGO deciding where to put limited money and
materials. For every country, it shows:

1. **Where learning leaks:** access (out of school), retention (primary → secondary drop-off), or quality
   (years in school that don't become learning).
2. **Who is left behind:** girls or boys, at which level.
3. **Where to act first, and how:** a priority ranking, the intervention type that fits each country's
   leak, and the estimated learning, money and materials recovered.

**Audience [DECISION]:** education ministry planners and funders. Every finding needs a number and a stated
method.

## 3. The three questions LearnYield must answer

These come from the organisers' core objectives **[RULE]**. Everything in the project should serve one of them.

| # | Question | Output |
|---|---|---|
| Q1 | **Where is education leaking most, and at which stage?** | A leakage profile per country (access / retention / quality), and a country typology grouping similar profiles |
| Q2 | **Who is left behind?** | Gender parity at primary, secondary and tertiary level; where girls lag and where boys lag |
| Q3 | **Where would targeted action yield the most?** | A transparent priority index; each priority country matched to an intervention: retention programmes, foundational learning, sustainability curricula, reusable learning materials |

## 4. The supplied data [DATA]

All four files are Our World in Data extracts of real, public, country-level statistics. They hold no personal
data, so they can be published in the repository as the rules require.

| File | Rows | Coverage | Measures |
|---|---|---|---|
| `out_of_school_children.csv` | 2,580 | 182 countries + 10 aggregates, 1970–2019 | Out-of-school children, adolescents and youth of primary and secondary school age: male and female **head counts** |
| `learning_adjusted_years.csv` | 637 | 174 countries + 11 aggregates; **only** 2010, 2017, 2018, 2020 | Learning-Adjusted Years of School (LAYS): years of schooling adjusted for how much students actually learn |
| `gender_edu_gap.csv` | 9,228 | 208 countries + 19 aggregates, 1820–2021 | Net enrolment rate, primary and secondary, by sex; gross tertiary enrolment ratio, by sex |
| `basic_edu_share.csv` | 468 | 167 countries for **2015 and 2020 only**; 8 OECD regions + World back to 1820 | Share of population with no / some formal education |

**Joining:** use the ISO3 `Code` column, never the country name. Only **104 countries** appear in all four files
with recent data, so state the coverage of every comparison.

### Data traps to respect in every claim

- **Aggregates are mixed in with countries.** Rows with no `Code` are regions or income groups, and each file uses
  a different regional scheme (World Bank `(WB)`, OECD `(OECD)`, Our World in Data continents). Filter to ISO3
  codes for country analysis. Keep `OWID_WRL` (World) and `OWID_KOS` (Kosovo) on purpose. Never compare regions
  from different schemes.
- **Out-of-school figures are counts, not rates.** Large countries dominate. Turning them into rates needs
  school-age population (section 6).
  - World total: **257.0 million in 2019** (129.3m boys, 127.7m girls).
  - Sub-Saharan Africa: **102.4m**, where **girls outnumber boys** (54.4m vs 48.0m).
  - South Asia: **93.5m**.
  - 2019 has only 55 country rows, so use each country's latest year and report the year.
- **LAYS has been carried forward for 20 countries.** Their 2020 value is identical to 2018, including Nigeria,
  DR Congo, Angola and South Sudan. Don't report these as "no change" or include them in trend analysis.
- **`gender_edu_gap` is really enrolment by sex**, not a pre-calculated gap. Compute parity yourself as the
  female ÷ male ratio.
  - Values before about 1950 are historical reconstructions in 5-year steps, with many zeros. Use 2000 onward for
    analysis, and earlier years only for long-run context.
  - Tertiary figures are **gross** ratios and can exceed 100.
  - Each country's latest year varies widely (some end in 1980), so apply a recency cut-off (latest value from
    2010 or later) and report it.
- **`basic_edu_share` has a series break.** Regional values rise between 2000 and 2010 (World 18.5% → 21.5%;
  Sub-Saharan Africa 34.6% → 41.6%). This is a change in source, not a reversal of progress. Use the
  country-level 2015 → 2020 change for analysis, and the 1820–2010 series only for the historical opening slide.
- **Nigeria is poorly covered, and Nigeria is the focus of this pitch.** See section 7 for how to handle it.
- **Primary-minus-secondary enrolment is a proxy for retention,** not a measured transition or dropout rate.
  Label it "enrolment drop-off".

## 5. Required analyses [DECISION]

The organisers name four themes: basic access, learning quality, out-of-school populations and gender parity.
Cover each with a measured number and a labelled chart.

**A. Basic education access**
1. Long-run context: World share with no formal education, 1820 → 2020 (82.8% → 13%). One chart, opening slide.
2. Countries with the highest share with no formal education in 2020, and their 2015 → 2020 change.

**B. Out-of-school children**
3. World and regional totals over time. Where is the stock of out-of-school children concentrated?
4. Countries with the largest numbers (latest year), and out-of-school rates once population is added.
5. Sex split: where girls are the majority of out-of-school children, and where boys are.

**C. Retention (primary → secondary)**
6. Enrolment drop-off (primary net enrolment minus secondary net enrolment) by country and by sex, latest
   value from 2010 or later.
7. Countries with near-universal primary enrolment but a large secondary drop-off. These are the
   retention-leak countries.

**D. Learning quality**
8. LAYS by country and income group, 2020. Change since 2017, excluding carried-forward values.
9. Lost learning years: expected years of school minus LAYS (section 6). These are years in school that don't
   become learning.

**E. Gender parity**
10. Female ÷ male ratios for primary, secondary and tertiary enrolment. Where girls lag, where boys lag, and
    how this has changed since 2000.

**Null results are valid findings.** If a pattern you test for isn't there, say so and name the cut you used.

## 6. Added data (cited, public) [DECISION]

Only add what turns counts into rates and gaps into waste. Download each dataset with a script, save the raw
file in `data/external/` with its source URL and download date, and describe it in the README. Before use,
check each indicator code below against the World Bank data catalogue.

| Need | Source (World Bank WDI / Human Capital Index) | Used for |
|---|---|---|
| School-age population | Population of official primary and secondary school age (UIS, via WDI: `SP.PRM.TOTL`, `SP.SEC.TOTL`) | Out-of-school **rates** |
| Expected years of school | Human Capital Index: expected years of school (`HD.HCI.EYRS`) | Lost learning years = expected years of school − LAYS |
| Education spending | Government expenditure per student, primary and secondary, % of GDP per capita (`SE.XPD.PRIM.PC.ZS`, `SE.XPD.SECO.PC.ZS`), and GDP per capita | Spending that doesn't become learning |
| Nigeria out-of-school estimates | UNESCO UIS / GEM Report (VIEW platform); UIS / World Bank | Nigeria spotlight (section 7) |
| Material footprint (optional) | Published per-textbook carbon or paper factors and textbook life-cycle studies | Materials and emissions saved through reuse |

If a source can't be found or verified, leave that measure out and say so. **Never invent a factor or a
figure.**

## 7. Nigeria spotlight [DECISION]

Nigeria is the centre of the pitch. The supplied data covers it only partly, so this section sets out what can
be said, from which source, and how strongly.

### What the supplied files show for Nigeria [DATA]

| Measure | Nigeria value | Caveat |
|---|---|---|
| Out-of-school children | **No rows at all** in `out_of_school_children.csv` | The country with one of the world's largest out-of-school populations is missing from the standard dataset |
| Learning-Adjusted Years of School | 4.25 (2017), **5.04 (2018)** | The 2020 value repeats 2018, so use 2018 as the latest real value |
| Share with no formal education | **28% (2015) → 23% (2020)** | Real progress, but more than one in five people still has no formal education |
| Primary net enrolment, girls vs boys | **58.1% vs 69.9% (2010)** | A 12-point gap against girls; the latest year is 2010 |
| Secondary net enrolment | **No data** | The retention leak can't be measured from the supplied files |
| Tertiary gross enrolment, women vs men | **10.1% vs 14.0% (2018)** | Women still lag at tertiary level, unlike in many countries |

### Turn the gap into the opening insight

**"You can't target resources at children you can't count."** Open the Nigeria story with the fact that Nigeria
is absent from the standard global out-of-school dataset, and that the estimates that do exist disagree.
This is an SDG 12 point in itself: resource planning fails where measurement fails.

### Fill the gap with cited estimates, shown as a range

Estimates of Nigeria's out-of-school population differ by **age range and method**. Present them side by side,
never as one number:

| Estimate | Covers | Source |
|---|---|---|
| About 20 million (up from 13 million in 2010) | Children and youth of primary **and** secondary school age; model combining surveys and censuses | UNESCO Institute for Statistics and GEM Report, VIEW platform, 2022 release |
| About 9.1 million | Primary school age only | UIS / World Bank |
| "Over 10 million" | Varies | Nigerian government statements |

Rules:
- Before using any figure, verify it against the original UIS/GEM publication (the VIEW platform and the GEM
  blog post of 2 September 2022) or World Bank data, not news reports. Record the exact URL and access date.
- Explain why the estimates differ (age range, survey vs administrative data). The Federal Ministry of
  Education has publicly disputed the 20 million figure, so expect a judge to ask about it.
- Compare like with like: only compare Nigeria with the supplied file's figures when the age range and method
  match. The supplied file covers primary **and** secondary school age, like the UNESCO 20 million estimate.

### Put Nigeria in context

- **Regional share:** Nigeria's estimate as a share of Sub-Saharan Africa's out-of-school total (102.4m in the
  supplied 2019 aggregate). State the years and sources of both figures.
- **Peers:** compare with Ethiopia, Niger, Chad, Côte d'Ivoire, Ghana and Pakistan on LAYS, no-formal-education
  share and gender parity. These have better coverage in the supplied files.
- **Lost learning years:** expected years of school for Nigeria (World Bank Human Capital Index) minus LAYS.
  Pull the HCI value and its year from the World Bank; don't use a remembered figure.
- **Spending waste:** Nigeria's spending per student × its share of schooling that doesn't produce learning.

### Stretch goal: where in Nigeria (only if time allows)

A state-level view would make the pitch much stronger, because published figures concentrate out-of-school
children in northern states. Candidate sources are the Nigeria MICS 2021 survey (UNICEF / National Bureau of
Statistics), the 2018 Demographic and Health Survey, and Universal Basic Education Commission (UBEC) data.
Use only a source with a downloadable table and a clear method. If none can be verified in time, mention the
northern concentration as a cited fact on one slide and leave it out of the model.

### Where Nigeria appears in the deliverables

- **App:** a "Nigeria spotlight" page with the measures above, the estimate range, peer comparison and the
  recommended intervention mix.
- **Slides:** one or two of the 12 slides; Nigeria also as the worked example in the impact estimate.
- **Report:** a Nigeria section with every source and caveat listed.
- **Likely questions:** "Which out-of-school number is right?", "Why trust 2018 learning data?", "Why is
  Nigeria missing from the dataset?"

## 8. The SDG 12 lens: measuring waste [DECISION]

| Waste type | Measure | Presented as |
|---|---|---|
| **Learning waste** | Lost learning years = expected years of school − LAYS. Share of schooling not producing learning = lost years ÷ expected years. | "X of every 10 school years produce no learning" |
| **Spending waste** | Spending per student × share of schooling not producing learning | Estimated money spent on schooling that doesn't become learning (a range, labelled as an estimate) |
| **Retention waste** | Students lost between primary and secondary × the investment already made in their primary years | Primary investment with no secondary continuation |
| **Material waste and savings** | Students reached × materials per student, under single-use vs reusable scenarios, with cited factors | Textbooks, paper and emissions saved by reusable or digital materials |
| **Sustainability literacy gap** | Countries combining low LAYS, high out-of-school rates and high growth in school-age population | Where sustainability curricula reach the most future citizens |

Show low / central / high ranges, and state every assumption on the impact page of the app and in the report.

## 9. Models [DECISION]

Build only what answers Q1–Q3, and keep each one explainable to a ministry audience.

1. **Leakage profile and typology (Q1):**
   - standardised access, retention and quality scores per country;
   - k-means or hierarchical clustering into 4–6 named types (e.g. "Access gap", "Retention leak", "In school,
     not learning", "On track");
   - show cluster stability.
2. **Priority index (Q3):**
   - a transparent, weighted composite of leak size (absolute and per capita), lost learning years, gender gap
     and trend (improving or stagnating);
   - weights shown in the app, adjustable by the user;
   - a test of how much the ranking changes under different weights.
3. **Intervention matcher (Q3):** rules that map each leakage type to an intervention, with expected learning,
   money and materials recovered.
4. **Predictive model (optional, only if it adds value):** predict LAYS or secondary drop-off from enrolment
   and spending indicators. Compare it with a simple baseline, and report it only if it clearly beats the
   baseline on held-out countries.

## 10. Deliverables and hard constraints

| Deliverable | Requirement | Source |
|---|---|---|
| **Project proposal** | Problem statement, objectives, proposed solution | [RULE] |
| **Dataset** | Raw and processed data, including the added external data and its sources | [RULE] |
| **Code** | Notebook or Python scripts: cleaning, EDA, analysis, models | [RULE] |
| **Trained model(s)** | Saved, with code to reproduce | [RULE] |
| **Interactive dashboard / prototype** | **LearnYield Streamlit app**, deployed at a public URL | [RULE]; Streamlit [DECISION] |
| **Impact assessment** | Section 8 estimates: learning, spending, retention and materials, as ranges | [RULE] |
| **Public GitHub repository** | Code, data, README explaining deployment. **All deliverables must be publicly accessible.** | [RULE] |
| **Project documentation** | Problem, methodology, solution, expected outcomes | [RULE] |
| **Pitch deck** | **Single compiled PDF, maximum 12 slides**, executive conclusions. **Team name and all members on the title slide.** | [RULE] |
| **Demo video** | **Under 10 MB**, MP4, MOV or MKV | [RULE] |
| **Chart footer** | Every chart: *"Source: Our World in Data / World Bank (see README). LearnYield analysis."* | [DECISION] |
| **Deadline** | **No late submissions.** The portal locks at the deadline hour. | [RULE] |

## 11. How it will be judged

**Day 1: submission [RULE]**

| Criterion | What wins it here |
|---|---|
| Problem relevance & understanding | The one-sentence problem (section 1), with SDG 12 made concrete through the waste measures in section 8 |
| Innovation & creativity | Framing education as a "yield" problem: leak types → matched interventions → resources recovered |
| Technical implementation | Deployed app that works first time; reproducible pipeline including the external data downloads |
| Impact & scalability | Learning years, money and materials recovered, as ranges; a method any ministry can rerun on its own data |
| User experience & product design | A planner picks a country and sees its leak, its rank, the recommended intervention and the expected payoff in under 2 minutes |
| Presentation & pitch | 12 slides, one story: 257 million out of school → Nigeria, the country the data can't see → where it leaks → where to act → what it recovers |

**Day 2: live presentation, 10 minutes [RULE]**

| Criterion | Preparation |
|---|---|
| Understanding of the case study | Know the data traps in section 4 and the Nigeria estimate range in section 7: which figure, which age range, which method |
| Eloquence | A rehearsed, timed script |
| Time management | Aim for 8–9 minutes |
| Answering questions with conviction | A likely-questions sheet: why proxies, why these weights, why external data, what the data can't show |
| Quality of insights and recommendations | 3–5 sharp findings, each leading to a specific action for a named country type |

## 12. Time plan (24 hours) [DECISION]

If time runs short, cut from the bottom of each block, never the deliverables marked ★.

| Hours | Work | Master Mission missions |
|---|---|---|
| 0–1 | Load, filter aggregates, join on ISO3, data quality checks | 0–2 |
| 1–2 | Download and document the external data (section 6) | 2 |
| 2–3 | Lock the story around Q1–Q3; outline the report and 12 slides | 3 |
| 3–7 | ★ Required analyses A–E (section 5), each with a number and a labelled chart | 5–6 |
| 7–11 | ★ Typology, priority index, intervention matcher; weight-sensitivity test | 7–9, 12 |
| 11–13 | ★ Waste and impact estimates with cited factors (section 8); Nigeria spotlight figures and estimate range (section 7) | 10–11 |
| 13–17 | ★ LearnYield Streamlit app: overview, country explorer, priority map, **Nigeria spotlight**, impact page. Deploy it publicly. | 14–15 |
| 17–19 | ★ Report, proposal, documentation; independent critical review of the main claims | 13, 16 |
| 19–21 | ★ 12-slide PDF, presentation script, likely-questions sheet | 17 |
| 21–22 | Demo video (you record it; under 10 MB) | — |
| 22–23 | ★ README with deployment steps; confirm everything is public; final checks | 19 |
| 23–24 | Buffer. Submit early. | — |

Skip or mark N/A: causal inference, survival analysis, extended ML benchmarking. Country-level observational data
can't support causal claims.

## 13. Open items for the participant

- [ ] Fill in [NAME], [TEAM NAME] and [DEADLINE DATE AND TIME] at the top of this brief.
- [ ] Put all four CSVs in `data/raw/`, unchanged.
- [ ] Before submitting, check that the repository, the app and every link are public.
- [ ] Record the demo video yourself, then check it is under 10 MB.
