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

## Mission 12: scientific critic (`review/critic_m12.md`)

The project's `scientific-critic` agent ran in a fresh context on `review/evidence_packet_m12/`. It found 2 critical,
11 major and 9 minor issues. **It reproduced 16 groups of headline numbers exactly**, so the problems are interpretive,
not arithmetic. The two critical issues were checked independently before acting.

| # | Severity | Issue | Checked? | Resolution |
|---|---|---|---|---|
| C1 | Critical | The "years in school without learning" leak is relative to the HCI's 625 benchmark (TIMSS advanced). At 550 the World comparison reverses (2.80 vs 2.85); at 500 only 51 countries are quality-dominant | **Yes**: 625 → 3.80, 575 → 3.16, 550 → 2.80, 500 → 2.01 vs 2.85; Singapore 8% "loss" | Relabelled everywhere as **"years lost to low learning (below the HCI benchmark)"**. Benchmark sensitivity added to `m06` and to the app (a **learning-standard selector** on the Overview). The H1 World claim is dropped as a headline. The new headline is the magnitude: **low-learning years are 0.7–1.3× non-enrolment years under every standard**, so "out of school is half the story" |
| C2 | Critical | H2 is near-mechanical: quality dominates iff EYS > 14/(2 − HLO/625); one EYS > 10.04 cut classifies 98.8% | **Yes**: best cut 10.05, accuracy 0.988 | Reframed as a **transparent triage rule** that follows from HCI construction, not a discovery. The app shows the cut-off and its accuracy for each standard. The only claim called robust is the one that survives all standards: **low-income countries are enrolment-dominant (95–100%)** |
| M1 | Major | 14 − EYS is a synthetic-cohort construct incl. optional pre-primary; 80 EYS carry-forwards; vintage jumps | Accepted | Stated on the Overview ("What this measure is, and isn't") and in limitations |
| M2/M3 | Major | The 6–17 adjustment is asymmetric; age frames mixed; stale thesis numbers | Accepted | The 6–17 World claim is withdrawn. The thesis is rewritten (research_strategy v3) |
| M4 | Major | Nigeria's diagnosis flips with the 2017 HCI EYS (8.18); the VIEW and WDI figures imply roughly a tie | Accepted | Nigeria is now "**both leaks large and close**: foundational learning and access together". The chart and page state the vintage sensitivity |
| M5 | Major | The stagnation component is mostly HCI revision noise yet drives the tiers | Accepted | **Stagnation is off by default** (weights 0.4 / 0.4 / 0.2 / 0); it stays available as a slider |
| M6 | Major | "8 robust" depends on the weight prior | Accepted | 4 priors tested; **robust under all: Angola, Mali, Niger, Nigeria, Yemen**, shown on the priorities page and in the P1 title |
| M7 | Major | The matcher barely discriminates (foundational in 150/172 incl. all high income); typology unused | Accepted | **Primary intervention now comes from the typology** (Access gap → Access, …, On track → Maintain and monitor). Foundational needs ≥30% below benchmark; materials exclude high income. Primary counts: Foundational 84, Maintain 38, Retention 27, Access 23 |
| M8 | Major | Materials high case unrealistic (1.02bn books; 26% of public budgets); gross only; price out of scope | Accepted | Ranges tightened (books 2–4, baseline life 2–3 y, reuse 5–6 y): priority-country gross savings US$0.19–1.45bn/yr. Labelled **gross, before programme costs**; the price is flagged as an SSA-secondary proxy |
| M9 | Major | US$ "spent on schooling not becoming learning" inherits the benchmark; mixed years | Accepted | Relabelled "indicative public spending associated with the learning shortfall". Per country only; never a headline |
| M10 | Major | "Learning-years recovered" are pure assumptions | Accepted | Reworded "learning-years **at stake** if X% of the shortfall were closed (assumption, no evidence anchor)" |
| M11 | Major | Chart headlines overstated (F1, F2, N1, T1, P1, C6, A2, B4) | Accepted | All eight rewritten to match the evidence |
| minor | Minor | Two CIs for one quantity, break-even at the point estimate, k-selection wording, old GPI years, knife-edge 30% tier, two LAYS-based components | Accepted | k-selection and tier thresholds are documented as decision rules. The duplicated CI is removed with H1. The rest are listed in limitations |

## Mission 16: final review of the full submission

Three reviewers read the same packet (`review/evidence_packet_final/`) independently, without seeing each other's output:

- **primary critic** (fresh context, same model): `review/final_primary_review.md`, 1 critical, 11 major
- **second-model critic** (Sonnet): `review/final_second_model_review.md`, 0 critical, 7 major
- **judging-panel simulation**: `review/judge_simulation.md`

Numbers re-derived: primary 31 (27 matched), Sonnet 15 (all matched); the judge confirmed slides 2, 9 and 11 against the artifacts.
**Reviewer agreement:** all three flagged the missing app URL and demo video; two flagged the Impact-page vs slide-11 mismatch;
two flagged "top 20 every time" wording.

| Issue | Raised by | Checked | Resolution |
|---|---|---|---|
| No live app URL / demo video | All three | Yes | **Open: participant action** (Streamlit Cloud deploy needs the participant's login; the participant records the video). README and demo guide give exact steps |
| Impact page defaults ≠ slide 11 (US$1.09bn central, 5.4bn high) | Judge, primary | Yes | Slider→scenario mapping now reproduces `decision.Scenario()` exactly; a **regression test** locks the default totals to `m10` |
| Impact page led with the US$12.5bn spending figure | Primary | Yes | Removed from headline metrics; relabelled "indicative spending linked to the learning shortfall (not a saving)" |
| "Top 20 every time / under every scheme" overstates | Primary, Sonnet | Yes | Reworded everywhere: "top 20 in ≥80% of weightings under each of four weighting schemes" |
| "19 countries" retention claim with wrong examples (Ethiopia, Ghana not in the 19) | Primary | Yes | The 19 are defined explicitly (primary ≥90% and drop-off ≥20); examples changed to Mozambique, Burundi, Sierra Leone, Rwanda; the 19-figure is no longer attached to the retention cluster |
| "Girls lag in 14 countries" conflates the matched panel with current status | Primary | Yes | Slide 12: 22 countries (latest data); script: "of 110 comparable countries, 34 → 14" |
| Chad named as access-gap | Primary | Yes | Replaced by South Sudan (typology member) |
| SDG 12 framing counted non-enrolled years as resources consumed | Primary | Yes | Script, deck and Q&A: only years in school without learning consume resources; non-enrolment is lost human potential |
| "Middle-income countries lose learning" overstates (lower-middle are split) | Primary | Yes | F1 and slide 5 titles say "richer countries"; slide 5 states the lower-middle split |
| Pre-primary ages inside "years not enrolled" not disclosed on slides | Primary, Sonnet | Yes | Slide 2 note; slide 5 adds "74% if pre-primary excluded" |
| Slide 2 3.8/2.9 shown without the standard caveat | Sonnet | Yes | Slide 2 note: "2.0–3.8 y across standards 500–625; 2018 values carried forward for 80 countries" |
| <7m Nigeria figure given a method the source doesn't state | Primary | Yes | Deck, app and Q&A: "method not stated"; the 2022 spokesman description is attributed separately |
| Q&A overclaims (spending "no information", sub-national "swap in") | Primary | Yes | Reworded: inconclusive (corr 0.95); sub-national "not built yet" |
| responsible_ai.md numbers stale | Sonnet | Yes | Regenerated (`m12`) and updated: Spearman 0.93/0.79, 11 stable, robust set of 5 |
| Tier 5 "Not a priority" too strong for wide rank ranges | Sonnet | Yes | Renamed "Lower priority on current evidence" |
| Nigeria app "Low learning" vs deck "both" | Judge | Yes | Country page shows **"Both (close)"** when the leaks are within 1.5 years |
| Typology called "stable"; access-gap cluster has a large learning leak | Sonnet | Yes | "Moderately stable" (ARI median 0.81); the access-gap card says "with learning support" |
| "Independent reviews" are AI agents in the same workflow | Sonnet | Yes | Slide 12 and script say "independent fresh-context AI reviewers" |
| Slide 7 overflow; small chart text on slides 8–9 | Judge | Yes | Slide 7 fixed; the 8–9 charts were enlarged (further gains need re-rendered charts: minor, accepted) |
| South Africa "Act now" at 80.6% vs an 80% cut-off | Judge | Yes | Accepted as a knife-edge; disclosed here. The cut-off is a decision rule |
| Sustainability-curricula flag is thin | Judge | Yes | Accepted limitation: the flag is a simple reach heuristic, documented as such |
| Impact shares (5–20%) have no evidence anchor; no programme costs | Judge, Sonnet | Yes | Already labelled assumptions and gross; kept |
