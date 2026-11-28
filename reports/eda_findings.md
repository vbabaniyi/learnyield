# Exploratory findings: required analyses A–E and flagship (Mission 5)

> **Update after the Mission 12 critique (2026-11-29).**
> - "Quality leak" / "years in school without learning" now reads **"years lost to low learning (below the HCI
>   benchmark, 625)"**. The flagship claims are revised as in `reports/statistical_findings.md` (update box).
> - The chart headlines F1, F2, N1, C6, A2 and B4 were rewritten to match the evidence (see `review/review_resolution.md`).
> - Nigeria is now "both leaks large and close". Its split flips with the 2017 HCI enrolment estimate.


Reproduce: `scripts/m05_eda.py`, which writes `artifacts/m05_results.json` and `reports/figures/*.png`.
Every chart carries the footer *"Source: Our World in Data / World Bank (see README). LearnYield analysis."*
These findings are **exploratory**. Mission 6 adds uncertainty and robustness tests. Every n is the number of
countries with eligible data.

## Flagship: the 14-year yield decomposition

`14 = LAYS (learning) + (EYS − LAYS) (years in school without learning) + (14 − EYS) (years not enrolled)`.
This is an accounting identity on World Bank HCI 2020 components (D023). It attributes lost years; it does not
explain their causes.

| Finding | Number | n | Chart |
|---|---|---|---|
| A school-age child, child-weighted, gets **7.3 years that become learning** out of 14 | 7.35 (95% CI 6.62–8.05) | 169 countries, 1.49bn children | F1 |
| Child-weighted, the **quality leak exceeds the enrolment leak** | 3.80 (3.53–4.01) vs 2.85 (2.22–3.55) years; difference +0.95 (0.18–1.60); bootstrap share ≤0: 0.8% | 169 | F1 |
| Quality is the larger leak in **127 of 172** countries | | 172 | F2 |
| **The leak changes with income:** enrolment dominates in low-income countries (6.4 vs 3.4 years; 95% enrolment-dominant); quality dominates in upper-middle-income (4.0 vs 1.5 years; 90%) and in all high-income ones; lower-middle-income countries are split (51% quality-dominant) | | 20 / 42 / 49 / 58 | F1 |
| The 20 largest school-age populations (71% of the weighted children) range from 4.3 learning years (Uganda, Ethiopia) to 10.9 (Russia) | | 20 | F3 |
| **Nigeria:** 5.0 learning, **5.2 quality leak**, 3.8 enrolment leak (2018 values). Peers: Ghana has the largest quality leak (6.2 years); Niger and Chad lose 8.5–8.7 years to non-enrolment | | 7 | N1 |

CIs come from a country-resampling bootstrap (2,000 draws). They reflect which countries are included, not
measurement error in HLO or EYS.

## A. Basic education

| # | Finding | Number | n | Chart |
|---|---|---|---|---|
| A1 | World share with no formal education | 82.8% (1820) → 51.0% (1950) → 18.5% (2000) → 13.0% (2020). The 2010 value (21.5%) is a source change, not a reversal | World | A1 |
| A2 | Highest no-education shares (2020) | Mali 70%, Niger 67%, Liberia 65%, Burkina Faso 64%, Guinea 58%, Chad 56% | 166 | A2 |
| A2 | 2015 → 2020 change | Fell in 113 countries, unchanged in 53, rose in none. Median change among the top 15: −5 points. Values are integer-rounded | 166 | A2 |

## B. Out-of-school children

| # | Finding | Number | n | Chart |
|---|---|---|---|---|
| B3 | World total | 375.4m (2000) → 278.5m (2010) → 257.0m (2019). Progress slowed sharply after 2010 | UIS aggregates | B3 |
| B3 | Concentration | Sub-Saharan Africa 102.4m (**39.8%**), up since 2008; South Asia 93.5m, falling. SSA overtook South Asia around 2016. The 7 WB regions sum exactly to the World total (257.0m) | | B3 |
| B4 | Largest counts (latest from 2010) | India 61.2m (2013), Bangladesh 10.7m (2010), Ethiopia 10.3m (2015), Indonesia 7.0m (2018). These are counts, so size dominates | 161 | — |
| B4 | Highest rates (count ÷ WB school-age population, same year) | South Sudan 62% (2015), Niger 52% (2017), Mali 51% (2018), CAR 50% (2012), Djibouti 49% (2015) | 161 | B4 |
| B5 | Sex split, World 2019 | Boys 129.3m, girls 127.7m: near parity. **SSA: girls 54.4m vs boys 48.0m**; South Asia: boys 48.4m vs girls 45.1m | aggregates | B5 |
| B5 | Countries (2015+ figure) | Girls >55% of out-of-school children in 17 countries; boys >55% in 51 | 139 | B5 |
| — | Nigeria | **No rows** in the supplied file. External range (`data/external/SOURCES.md`): UIS/GEM VIEW 20m (ages 6–18, 2022 release); WDI/UIS primary-age 9.07m (2023) | | N-page |

## C. Retention (primary → secondary)

| # | Finding | Number | n | Chart |
|---|---|---|---|---|
| C6 | Enrolment drop-off (same-year pairs) | Median 14.1 points; 75th percentile 30.0 | 125 | C6 |
| C6 | By sex | Boys' drop-off is >2 points larger in 57 countries; girls' in 14 | 125 | — |
| C7 | **Retention-leak countries** (primary ≥90%, drop-off ≥20 points): 19 | Mozambique 72 pts, Burundi 65, Sierra Leone 63, Rwanda 59, Côte d'Ivoire 50, Togo 50, Lesotho 49, Cameroon 49, Nicaragua 46, Morocco 33, Laos 31, **India 31 (2013)**, Timor-Leste 30, Philippines 29, … | 125 | C6 |

Drop-off is a cross-sectional enrolment gap, not a cohort dropout rate (brief §4).

## D. Learning quality

| # | Finding | Number | n | Chart |
|---|---|---|---|---|
| D8 | Median LAYS by income | Low 4.34 · Lower-middle 6.13 · Upper-middle 8.01 · High 10.65 | 174 | — |
| D8 | **Change 2017 → 2020** (carry-forwards excluded) | Median **−0.05** years; only **47%** of countries improved. By income: high −0.21, upper-middle +0.03, lower-middle +0.14, low +0.10 | 137 | D8 |
| D9 | Lost learning years (EYS − LAYS) | Median 3.57 years, 33.7% of expected schooling | 172 | F1 |

The income-group pattern in lost years (a peak at middle income) follows mechanically from LAYS = EYS × HLO/625.
It is **not** claimed as a discovery (D024).

## E. Gender parity

| # | Finding | Number | n | Chart |
|---|---|---|---|---|
| E10 | Girls lag (GPI <0.97) / boys lag (GPI >1.03) | Primary 22 / 13 · Secondary 32 / 66 · Tertiary 46 / 127 | 153 / 166 / 180 | E10 |
| E10 | Change since 2000 (same countries) | Girls lagging at **primary: 34 → 14** countries (n=110); secondary 25 → 16 (n=109); tertiary 59 → 36 (n=142) | | — |
| E10 | Worst primary parity against girls | Angola 0.76 (2011), South Sudan 0.76, Chad 0.78, CAR 0.80, Guinea 0.83, **Nigeria 0.83 (2010)**, Pakistan 0.84 | | — |

## Insight register (ranked)

The scores are judgements (1–5), not calibrated probabilities. Evidence strength: **High** = identity or
complete aggregate; **Medium** = coverage gaps or proxy; **Low** = single source.

| Rank | Insight | Novelty | Evidence | Robust | Relevance | Practical | Status |
|---|---|---|---|---|---|---|---|
| 1 | The quality leak (3.8 y) exceeds the enrolment leak (2.9 y) child-weighted, while enrolment dominates in low-income countries. One prescription does not fit all | 4 | High | Mission 6 | 5 | 5 | Exploratory |
| 2 | Lower-middle-income countries are split 51/49, so the diagnosis matters most there (Nigeria, Pakistan, India, Bangladesh) | 4 | High | Mission 6 | 5 | 5 | Exploratory |
| 3 | 19 retention-leak countries lose ≥20 points between primary and secondary despite ≥90% primary enrolment | 2 | Medium (proxy) | Mission 6 | 5 | 5 | Exploratory |
| 4 | Learning stalled 2017–2020: median −0.05 years, 47% improved | 3 | Medium | Mission 6 | 4 | 4 | Exploratory |
| 5 | Girls lag at primary in 14 countries (from 34), concentrated in SSA conflict and Sahel states plus Nigeria and Pakistan. Boys lag at higher levels | 2 | Medium | — | 5 | 4 | Exploratory |
| 6 | Out-of-school progress slowed after 2010 (−97m in 2000–10, −21m in 2010–19); SSA rising | 2 | High (UIS aggregates) | — | 4 | 3 | Exploratory |
| 7 | Nigeria: the largest out-of-school estimate in the world (20m, VIEW) but no rows in the supplied file. Its biggest *measured* leak is quality (5.2 y) | 3 | Medium | — | 5 | 4 | Exploratory |
