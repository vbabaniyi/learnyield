# Judge simulation: LearnYield (Team Snickers)

> **This is a simulation, not a prediction.** One reviewer played a demanding panel judge, scoring against the
> organiser criteria in `reports/competition_brief.md`. The organiser gives no weights, so none are applied and no
> total is computed. Real judges will differ in taste, time spent and what they click. Day-2 scores are inferred from
> the written script and Q&A sheet, because delivery cannot be observed on paper.

Reviewed on 2026-11-29 at commit `674f153` (HEAD = `origin/main`). Independence rule followed: no `review/final_*`
files, `PLANS.md` or `DECISIONS.md` were opened.

## What I looked at and ran

| Item | Evidence |
|---|---|
| Pitch PDF | `presentation/LearnYield_pitch.pdf`: **12 pages** (pymupdf), 960×540 pt, one file. I read the source `deck.html` and rasterised every page to check layout (slides 1, 4, 7, 8, 9, 11 viewed) |
| README | Deployment section (Streamlit Community Cloud, 5 steps), run-locally steps, sources, method, limitations |
| App | `streamlit run app/Home.py` boots (`/_stcore/health` = ok; `/country?country=Nigeria` = HTTP 200). AppTest renders Overview, Country, Impact, Nigeria and Evidence pages with no exceptions |
| Tests | `pytest`: **31 passed** in 16 s |
| Public access | `github.com/vbabaniyi/learnyield` returns HTTP 200 to an unauthenticated request (web and API), so the repo is public. The **live app URL does not exist yet**: README says "added after deployment"; the title slide says "App: see README" |
| Artifacts checked against the deck | `artifacts/m06_results.json`, `m10_results.json`, `m12_results.json`, `data/processed/decision_table.parquet` |
| Script, Q&A, demo guide, proposal | `presentation/presentation_script.md`, `judges_questions.md`, `demo_guide.md`, `reports/project_proposal.md`, `review/review_resolution.md` |

### Numbers I checked (deck vs artifacts vs app)

- Slide 2 headline (3.8 y low learning vs 2.9 y not enrolled; 0.7–1.3×): matches `m06` (3.80 vs 2.85). **Matches.**
- Slide 9 (5 robust countries; tiers 6 / 5 / 15): matches `m10.priority.robust_under_all_priors` and `tier_members`. **Matches.**
- Slide 11 (6.6m–26.3m learning-years; US$0.19–1.45bn; 131k–653k t CO₂e; 26 countries = tiers 1–3): matches
  `m10.impact_priority_countries`. **Matches.**
- **The app's Impact page at its default settings does not match slide 11.** AppTest shows: textbook savings
  "US$1.1bn/yr, range US$192.9m–5.4bn" and emissions "588k tCO₂e/yr, range 131k–2.5m". The slider default
  (4 books per student, so 2/4/6 across the range, with a 1-year low-case book life) recreates roughly the high case
  the second critic called unrealistic (`review_resolution.md`, M8: "ranges tightened … US$0.19–1.45bn"). The Country
  explorer uses the tightened defaults, so the pages also disagree with each other. A judge who opens the Impact page
  during the demo will see a top end almost four times the slide's.
- Nigeria: the slide says "both leaks large … split flips". The Country explorer shows a "Larger leak: **Low
  learning**" metric with no "close" flag (the gap is 1.4 years; the app's own "close" rule is under 1 year). Nigeria
  has no typology (no same-year secondary enrolment), so its primary intervention comes from the fallback rule
  (`primary_source = "larger leak"`).
- The spoken text in the script is about 1,030 words, including the demo narration. At 135 words a minute plus the
  demo that comes to about 8–9 minutes, which fits the stated 8:50 target.

## Hard rules

A broken rule counts as a failure, however good the rest is.

| Rule (source) | Status | Evidence / risk |
|---|---|---|
| Pitch deck at most 12 slides | **PASS** | 12 pages counted |
| Single compiled PDF | **PASS** | One PDF, `presentation/LearnYield_pitch.pdf`, tracked in git |
| Title slide: team name and all contributing members | **PASS** | "Team Snickers / Victor Babaniyi" on slide 1 (single-member roster as confirmed in the brief) |
| All deliverables publicly accessible (repo) | **PASS** | Repo public (HTTP 200 unauthenticated); HEAD pushed |
| All deliverables publicly accessible (**app**, deliverables 5 and 6) | **CURRENT FAILURE / OPEN RISK** | No public app URL yet. README: "_added after deployment_". If the submission locks before the app is deployed and the URL added to the README, the dashboard and prototype are not publicly accessible. A judge cannot click anything from the PDF today |
| README explains deployment | **PASS** | `README.md` "Deployment": Streamlit Community Cloud steps, main file path, Python version, no secrets |
| Demo video at most 10 MB, MP4/MOV/MKV | **PLAN PASS, DELIVERABLE OUTSTANDING** | `demo_guide.md` gives 1280×720, CRF-30 ffmpeg command, size check. **No video exists in the repository yet.** Until it is recorded, checked under 10 MB and submitted, deliverable 10 is missing |
| PowerPoint slides (deliverable 9) | Low risk | Only an HTML-generated PDF exists, no .pptx. The binding format rule asks for a PDF, so this is very likely fine |
| Every chart footer carries the source line (participant's own rule) | PASS | Present on slides 2–12 and in the figures |

**Verdict on rules as of this review: not yet compliant.** Two items are open: the public app URL and the demo video.
Both are participant actions, and both are blocking.

## Day 1 criteria (submission)

### 1. Problem Relevance & Understanding: "Is the problem clearly defined?" **8 / 10**

- **Evidence:** The problem statement is crisp: a school year is a resource, and both non-enrolment and low learning
  waste it. The 14-year identity puts both in one unit, and the deck tests it under four learning standards. The
  Nigeria hook (absent from the supplied out-of-school file; 7m–20m estimates explained by scope and method) shows real
  understanding of the data. It maps cleanly onto the brief's "minimise educational resource waste" and
  "primary-to-secondary retention" (19 countries with a 20+ point drop-off).
- **Strongest reason to mark down:** The SDG 12 link is mostly a metaphor ("years as resources"). The brief explicitly
  names a **sustainability literacy gap** and asks where **sustainability curricula** have the highest impact. The tool
  answers that with a thin heuristic: school-age population growth of at least 20% plus LAYS below the median
  (`src/learnyield/decision.py`, line 178). Nothing measures sustainability literacy or curriculum gaps.
- **Change that would raise it most:** One explicit slide and app section answering the brief's third clause: where
  do sustainability curricula and reusable materials have the highest impact? Base it on a defensible, cited
  indicator, or state plainly that no such data exist and what LearnYield uses as a proxy.

### 2. Innovation & Creativity: "Is the solution innovative?" **6 / 10**

- **Evidence:** Putting access and quality in one currency (school years) with a planner-facing triage rule, a leak
  typology that sets the primary intervention, and rank-survival action tiers across 2,000 weightings and four priors is
  a thoughtful package. Treating "unranked" as a measurement gap is a good design idea.
- **Strongest reason to mark down:** The core lens rearranges the World Bank HCI, which already publishes LAYS and the
  learning gap. The team itself concedes that the income pattern is "largely how the HCI is built" (a cut-off of about
  10 years reproduces 99%), that the access-quality pattern is algebra, and that the gender findings are known. The ML
  component is a linear benchmark and k-means. A judge looking for novelty sees careful repackaging.
- **Change that would raise it most:** Add one element nobody already publishes. For example, convert each country's
  dominant leak into a **cost per learning-year recovered** for its matched intervention, using cited
  cost-effectiveness evidence, so the tool ranks "where a dollar recovers the most". That turns an accounting split into
  an allocation insight.

### 3. Technical Implementation: "Does the prototype actually work?" **7 / 10**

- **Evidence:** The app boots and serves all six pages. 31 tests pass. CI is set up. A one-command pipeline uses
  provenance sidecars, raw files are hash-checked, and the app reads only precomputed artifacts (fast, demo-safe). It
  has shareable country URLs and alt text on charts. Requirements are pinned.
- **Strongest reason to mark down:** **A judge cannot use it today: there is no live URL.** The working prototype also
  shows numbers that contradict the deck: the Impact page defaults to a US$5.4bn / 2.5 Mt high case against the slide's
  US$1.45bn / 653k t. That points to a regression from the Mission 12 fix (the sliders were not updated).
- **Change that would raise it most:** Deploy now and put the URL in the README and on slides 1 and 12. In the same
  commit, set the Impact page defaults to the tightened scenario (books 2–4, baseline life 2–3 y) and add a test that
  the default Impact totals equal `m10.impact_priority_countries`.

### 4. Impact & Scalability: "Does it have measurable social or economic impact?" **5 / 10**

- **Evidence:** Slide 11 gives learning-years at stake (6.6m–26.3m per cohort), gross textbook savings
  (US$0.19–1.45bn/yr) and CO₂e (131k–653k t/yr). The two sourced factors are cited and everything else is labelled as
  an assumption. The value-of-information point (book life is unmeasured) is sharp. Open code and a rerunnable pipeline
  support the scalability claim.
- **Strongest reason to mark down:** None of the impact is measured, and the main lever is unanchored. "5–20% of the
  shortfall closed" has, in the team's own words, "no evidence anchor". There is no programme cost, so no net benefit.
  Savings are gross, before running costs. Up to 0.65 Mt CO₂e a year is modest. "A ministry can swap in sub-national
  data" is asserted but not shown. There is no user, pilot or partner.
- **Change that would raise it most:** Replace the arbitrary 5–20% with ranges taken from published effect sizes of
  the matched interventions (structured pedagogy, teaching at the right level, transfers), cited, and net them against
  published unit costs. Even one costed Nigeria scenario would make "measurable" credible.

### 5. User Experience & Product Design: "Does the design effectively solve the user's problem?" **7 / 10**

- **Evidence:** A clear page structure maps to the three questions. Nigeria is preselected. Rank, rank range, share of
  weightings and action tier sit side by side. Recommendations come with rationale. Assumptions are editable in forms.
  There is a learning-standard selector, a CSV download and honest "what this can't tell you" boxes.
- **Strongest reason to mark down:** It was designed without any contact with the stated users (ministry planners,
  funders). The pages are text-dense for a decision-maker. The two pages give inconsistent default impact numbers, and
  the Nigeria headline metric ("Larger leak: Low learning") contradicts the deck's "both leaks" message. A planner can't
  take away a one-page brief.
- **Change that would raise it most:** A downloadable one-page **country brief** (leak, rank and range, matched mix,
  data gaps, scenario table) with a "close call" flag shown whenever both leaks are within about 1.5 years. Ideally,
  mention one real planner's reaction.

### 6. Presentation & Pitch: "Do you convincingly explain why the solution matters?" **7 / 10**

- **Evidence:** It tells a coherent story (headline, then hidden leak, then the Nigeria hook, lens, three findings, who,
  where, Nigeria, impact, actions). It ends on a findings-to-actions table with named countries. Caveats are integrated
  rather than hidden. It is exactly 12 slides, with a consistent source footer.
- **Strongest reason to mark down:** The "why it matters" climax (slide 11) is the weakest slide. It is three
  scenario ranges with a lot of empty space and no single memorable SDG 12 number. Chart text on slides 8 and 9 is too
  small to read when projected. On slide 7 the retention callout runs into the footer line. Neither the title slide
  nor the closing slide has a live app link.
- **Change that would raise it most:** Rebuild slide 11 around one defensible, concrete payoff (for example, the
  Nigeria book-life measurement as the first step and what it unlocks). Put the live URL and a QR code on slides 1
  and 12.

## Day 2 criteria (live, 10 minutes; inferred from the script and Q&A sheet)

### 1. Understanding of the case study **8 / 10**

- **Evidence:** Nigeria is handled with nuance (four estimates, why they differ, the vintage flip, the data to collect
  first). The script handles the benchmark dependence and the accounting-not-causal point unprompted.
- **Strongest reason to mark down:** Nigeria's diagnosis rests on 2018 LAYS and a fallback matcher (no typology). There
  is no sub-national view for a federal country where the north-south gap is the real story.
- **Change that would raise it most:** One slide line or app note acknowledging the north-south split, and saying
  which national survey (for example MICS or DHS attendance) would fill it.

### 2. Participant eloquence **7 / 10** (cannot be observed on paper)

- **Evidence:** The script uses short, plain sentences and good signposting ("First finding", "Back to Nigeria"),
  with memorable lines ("You can't target resources at children you can't count").
- **Strongest reason to mark down:** It is number-dense (more than 30 figures in 9 minutes). Read verbatim, it will
  sound recited.
- **Change that would raise it most:** Rehearse it at least three times out loud. Cut it to one number per slide when
  spoken and leave the rest on screen.

### 3. Time management (10 minutes) **7 / 10**

- **Evidence:** The script has an 8:50 target with cumulative timings, explicit cut rules ("skip the weights step",
  "go straight to slide 12") and about 1,030 spoken words.
- **Strongest reason to mark down:** A live demo in the middle (4:35–6:05) depends on an app URL that does not exist
  yet. A slow cold start on Streamlit Cloud or a network failure eats the buffer.
- **Change that would raise it most:** Deploy, then warm the app before speaking. Rehearse the fallback switch to the
  local app or the video under a timer.

### 4. Ability to respond to questions with conviction **7 / 10**

- **Evidence:** 15 prepared, evidence-linked answers that are honest about limits (benchmark, mechanical income
  pattern, no causality, the reviews that changed the thesis).
- **Strongest reason to mark down:** Many answers open with a concession ("Partly, yes", "Largely, yes"). Without a
  firm "and here is why it still matters", that reads as low conviction. There is no prepared answer on cost, on users,
  on South Africa being "Act now", or on the app/deck impact mismatch.
- **Change that would raise it most:** Restructure each answer as concession, then the claim that survives, then the
  decision it changes. Prepare the four missing answers (see Q3, Q4, Q7 and Q9 below).

### 5. Quality of insights and recommendations ("depth, originality, effectiveness") **7 / 10**

- **Evidence:** Five findings map to five actions with named country groups. Robustness is unusually thorough: 4
  learning standards, 9 robustness variants, 2,000 weightings × 4 priors, and missing-data bounds. The
  measurement-gap handling for 40 countries and the "measure book life first" recommendation are effective.
- **Strongest reason to mark down:** Originality is limited. "Low-income countries: access first; others:
  foundational learning" restates GEM and World Bank learning-poverty messaging, and the team says it is near-mechanical.
  Recommendations ("places, fees, transfers") are generic, with no cost, sequence or owner beyond "ministry, donors".
- **Change that would raise it most:** For Nigeria, give a sequenced, owned plan for the first 12 months: what to
  measure, which states, which programme, at roughly what cost, and the decision each data point unlocks.

## Summary table (no weights; none given by the organiser)

| Day | Criterion | Score /10 |
|---|---|---|
| 1 | Problem Relevance & Understanding | 8 |
| 1 | Innovation & Creativity | 6 |
| 1 | Technical Implementation | 7 |
| 1 | Impact & Scalability | 5 |
| 1 | User Experience & Product Design | 7 |
| 1 | Presentation & Pitch | 7 |
| 2 | Understanding of the case study | 8 |
| 2 | Participant eloquence (inferred) | 7 |
| 2 | Time management (inferred) | 7 |
| 2 | Ability to respond to questions | 7 |
| 2 | Quality of insights and recommendations | 7 |

If the app is not publicly deployed by the lock, I would expect Technical Implementation and UX to drop by 2–3 points
each: a judge who cannot open the prototype marks it as unverified. A missing demo video would be a hard-rule failure.

## Top fixes before the lock, in order

1. **Deploy the app.** Put the URL in the README "Live app" line and, ideally, on slides 1 and 12, then regenerate the
   PDF (it must stay at 12 pages).
2. **Record and submit the demo video** at 10 MB or less, and verify the size.
3. **Fix the Impact page defaults** so they reproduce slide 11 (US$0.19–1.45bn, 131k–653k t). Add a test for it.
4. Add a "close call" flag on the Country explorer for Nigeria-type cases, so the demo matches the "both leaks"
   message.
5. Fix the slide 7 callout/footer overlap and enlarge chart text on slides 8 and 9.

## The 10 hardest questions I would ask in the Q&A

1. **Novelty.** "Your lens is the World Bank's own HCI (expected years and learning-adjusted years) rearranged, and
   you concede that the income pattern is mechanical. What does LearnYield tell a ministry that the World Bank's HCI
   country brief doesn't already?"
2. **Robustness of the headline.** "Your own robustness grid shows the learning-vs-enrolment gap losing significance
   when India and China are excluded, and when test scores have 20% error. If you drop the optional pre-primary ages
   4–5, the ratio is about 1.85×, outside your 0.7–1.3× range. Isn't 'half the story' a product of including
   pre-primary ages and India?"
3. **Inconsistency on screen.** "Your slide says US$0.19–1.45bn and 653k tonnes at most. Your app's Impact page, at its
   defaults, says up to US$5.4bn and 2.5 million tonnes. Which do you stand behind, and why does the app default to the
   case your own reviewer called unrealistic?"
4. **Impact evidence.** "Where does '5–20% of the learning shortfall closed' come from? What would it cost, per
   learning-year, in Nigeria, and how does that compare with what we know about structured pedagogy or teaching at the
   right level?"
5. **SDG 12.** "At most 0.65 Mt CO₂e a year from textbook reuse is small. The brief asks where sustainability
   curricula have the highest impact. Your flag is 'school-age population grew 20% and learning below median'. Why
   would that identify where sustainability education matters most?"
6. **Nigeria, for a decision-maker.** "Your app tells me Nigeria's larger leak is low learning, your slide says both,
   and the order flips with a different World Bank vintage. The learning data are from 2018. If I'm the Minister, what
   is the first naira I spend, and in which states?"
7. **Index validity.** "South Africa, an upper-middle-income country with near-universal enrolment, is 'Act now'
   alongside Niger and Chad. It is in the top 20 in 80.6% of weightings, just over your 80% cut. Isn't that a sign the
   tier is a knife-edge and the scale term dominates?"
8. **Typology.** "k = 3 has a higher silhouette and higher median bootstrap stability than your k = 4. Nigeria, your
   flagship, has no typology at all because secondary enrolment is missing. How much do the recommended primary
   interventions change if k changes, and why trust the fallback for Nigeria?"
9. **Users.** "Who has used this? Has any ministry planner or donor seen it? Name one decision that would have been
   made differently with LearnYield."
10. **Scalability claim.** "You say a ministry can swap in sub-national data with the same pipeline. Has that been
    done, even with a mock state-level file? And who maintains the tool when the HCI is next updated?"

*Simulation only. The scores reflect one demanding reviewer's reading of the organiser criteria against the evidence
listed above. They are not a prediction of the panel's result.*
