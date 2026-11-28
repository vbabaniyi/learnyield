# Review resolution ledger

## Mission 3: scientific critic (`review/critic_m3.md`)

The reviewer was a fresh-context general-purpose agent given the `scientific-critic` instructions verbatim (D021),
reading only `review/evidence_packet_m3/`. It reported 5 critical, 5 major and 8 minor issues. Most headline
arithmetic was reproduced. **The flagship thesis was rejected as framed and has been replaced.**

| # | Severity | Issue (critic) | Independently checked? | Resolution |
|---|---|---|---|---|
| C1 | Critical | "Invisible to country-level data" is false: WDI/UIS `SE.PRM.UNER` (already downloaded) has a 2015+ primary-age figure for most "invisible" countries | **Yes**: 51 of 70 (NGA 9.07m 2023, PAK 5.43m 2024, TZA 2.01m) | **Thesis dropped.** The blind spot belongs to the supplied extract (primary + secondary age), not to the world's data. Coverage becomes a data-engineering point: LearnYield's core measure uses HCI enrolment (172 countries) and needs no OOS counts |
| C2 | Critical | 28% depends on India's 2013 value and an arbitrary cutoff; year-matched coverage is never above 38% | Accepted (arithmetic consistent with my outputs) | The visibility ratio is withdrawn as a headline. If shown, it appears only as a curve over cutoffs with its caveats (data-limitations page) |
| C3 | Critical | The coverage-bias LAYS gap is mostly regional (−0.60, p=0.058 controlling for region; −0.35 controlling for income) | Accepted | The claim "missing data is not random" is reworded to "missing data is concentrated regionally". No claim that the missing countries are worse within region |
| C4 | Critical | The blind spot does not align with waste (lost years 3.66 vs 3.39, p=0.08) | Accepted | Dropped with C1 |
| C5 | Critical | Lost years = EYS × (1 − HLO/625) is mechanical, so the inverted U is algebra; the middle-income peak is not significant | **Yes**: implied HLO = 625·LAYS/EYS lies in 305–575, inside the HCI scale | **The "access–quality trap" is withdrawn as a discovery.** The identity is used openly as an **accounting decomposition** of the 14 possible years (below). Share and years are both reported; there is no significance claim for the peak |
| M1 | Major | The gender "reversal" fails at World level (boys 129.3m vs girls 127.7m); it is not Simpson's paradox; boys lagging at higher levels is known | Accepted | "Reversal" framing dropped. Q2 is reported straight: World near parity; girls the majority in SSA (54.4m vs 48.0m) and in the Sahel countries; boys lag more often at secondary and tertiary. No novelty claim |
| M2 | Major | The spending null is underpowered (CI −0.58 to +1.54; collinear with GDP r=0.957); in-sample R² only; known result | Accepted | It becomes a minor, honestly framed check: "the data cannot distinguish a spending effect from income" (CV-based, CI reported). Not a headline |
| M3 | Major | "257m mostly modelled" is standard UIS documentation | Accepted | Not presented as a discovery |
| M4 | Major | "Invest in measurement first" is unsupported by any allocation analysis | Accepted | Recommendation removed. The only data recommendation kept is specific: Nigeria lacks secondary NER and spending data, so its retention and spending leaks cannot be sized |
| M5 | Major | Candidate scoring favoured the chosen question | Accepted | Rescored in research_strategy v2 after the critique, with C1's feasibility and statistical scores cut |
| m* | Minor | Region-definition inconsistency, key mislabel (0.6 vs 0.5), WDI series jumps (IND 1.72m → 0.12m), group n counted with NaNs, carried-forward 2020 used in code | Accepted | Fixed in Mission 4/5 code: key renamed; n now counts non-null; WDI OOS series used only for the Nigeria cross-check, never ranked; the decomposition uses the HCI 2020 wave consistently (D018), and the carry-forward is stated |

**New flagship (v2), built to survive C1–C5:**
the **14-year yield decomposition**. Every child could get up to 14 years of schooling between ages 4 and
17 (the HCI EYS ceiling). Those years split exactly into:
- years that become learning (LAYS),
- years in school without learning (EYS − LAYS, "quality leak"),
- years never enrolled (14 − EYS, "enrolment leak", covering access and retention).

The decomposition is presented as an accounting identity, not a discovered effect. The finding is
**which leak dominates where**:
- Child-weighted, quality loss (3.9 years) exceeds enrolment loss (3.0 years).
- Quality dominates in 112 of 156 countries.
- Enrolment dominates in 95% of low-income countries.

That directs a different intervention type to each country. This is the yield framing the brief asked for, and
it no longer depends on the patchy OOS counts.
