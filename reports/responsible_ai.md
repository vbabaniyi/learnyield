# Robustness and responsible-AI assessment (Mission 12)

Reproduce: `scripts/m12_responsible.py`, which writes `artifacts/m12_results.json`. It complements the
robustness grid in Mission 6 (`reports/statistical_findings.md`) and the weight sensitivity in Missions 10–11.

## Context

- **Data:** public, aggregate, country-level. No personal data, no re-identification risk, no individual
  decisions.
- **Use:** the tool informs **where to look first and what kind of intervention fits**. The decisions it touches
  (allocation of donor and ministry resources across countries) are consequential. LearnYield is
  positioned as **decision support with human review**, never as an automated allocator.

## Fragility of the priority ranking

| Test | Result |
|---|---|
| 2,000 random weightings | Full-ranking Spearman: median 0.86, p5 0.41. **8 countries in the top 20 under ≥80% of weightings** |
| Drop one component | Top-20 overlap with the default: scale 14/20, severity 16/20, gender 18/20, stagnation 17/20 |
| Missing components set to worst / best instead of neutral | Top-20 overlap 18/20 and 16/20 |
| Most data-sensitive ranks | DR Congo 1–35, Angola 2–14, **Nigeria 4–16**, Iraq 6–26, South Sudan 5–21 |
| Does size dominate? | corr(log scale, score) = 0.74. A severity-only index keeps 13/20 and brings in smaller states (Liberia, CAR, Chad, Rwanda, Mauritania, Eswatini) |

The app exposes all of this. The weights slider updates live, each country page shows its rank range, and
the action tiers use rank survival, not the point rank.

## Who the tool cannot see (representation bias)

**40 countries are unranked** because they have no HCI 2020 learning data or school-age population. Six are
plainly needy on other evidence:

| Country | Other evidence |
|---|---|
| Somalia | 43% no formal education; latest OOS 1980 |
| Eritrea | OOS rate 45% (2018); primary NER 51% |
| Djibouti | OOS rate 49% (2015); primary NER 66% |
| Guinea-Bissau | OOS rate 54% (2000); 41% no formal education |
| Syria | OOS rate 41% (2013) |
| Equatorial Guinea | Primary NER 43% |

**Safeguard:** the app lists unranked countries separately as **"Unranked: no learning data"**. They are never
placed in tier 5 ("not a priority"). Conflict and fragile states are over-represented in this group.
Absence from the ranking is a measurement gap, not evidence of low need.

Also not fully covered:
- Nigeria has no typology class (no secondary NER), no spending waste and no retention waste.
- 63 of 172 HCI countries lack the full typology profile.

## Fairness and framing

- **Gender:** the gender component uses |1 − GPI|, so gaps against boys count equally to gaps against girls.
  In the top 20, 13 countries have a gap against girls and 4 against boys. Recommendations attach girls'
  focus or boys' focus explicitly (Mission 11: 32 and 28 countries).
- **Labels:** typology names describe **systems**, not people ("In school, not learning" describes a schooling
  system's output, not children's ability). The app explains that LAYS adjusts for test performance of the
  system's students.
- **Income proxies:** the predictive benchmark uses GDP. It is never used to rank or allocate, to avoid
  "poorer means lower expectations" framing.
- **Causality:** no output claims an intervention effect. Impact figures are labelled scenarios, with every
  assumption on screen.

## Human oversight requirements (stated in the app and README)

1. Rankings are a starting point for country-level diagnosis with national data. They are not an allocation
   formula.
2. Any country flagged "Act, and fill data gaps" needs the named data (trend, parity or drop-off) before
   committing funds.
3. Unranked countries need separate assessment from humanitarian and education-in-emergencies sources.
4. Materials investments need a measured baseline book life first (value-of-knowing result).
