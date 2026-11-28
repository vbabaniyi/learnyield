# Competition brief: extracted requirements (Mission 0)

Sources: `competition/Education.docx` (organiser original, **authoritative**) and `competition/brief.md`
(participant's combined brief, which merges the original with a dataset profile and project decisions).
Where they conflict on a rule, `Education.docx` wins.

Legend: **VERIFIED** = quoted from `Education.docx`. **BRIEF-DECISION** = a choice recorded in `brief.md`
(the participant's own planning decision, adopted unless evidence says otherwise). **ASSUMED** = not stated
anywhere; assumption logged in `DECISIONS.md`. **USER** = confirmed by the participant in session, 2026-11-28.

## Objective

| Item | Status | Evidence |
|---|---|---|
| Theme: SDG 12 (Responsible Consumption and Production), education | VERIFIED | "Achieving SDG 12 (Responsible Consumption and Production) requires an informed, resource-literate citizenry…" |
| Problem | VERIFIED | "hundreds of millions of children remain out of school—particularly at the secondary level—while millions more attend school without achieving basic literacy or quality learning outcomes, resulting in inefficiently utilized educational resources and a critical sustainability literacy gap" |
| Core objective | VERIFIED | "analyze global trends across basic education access, learning quality, out-of-school populations, and gender parity to build data-driven insights, predictive models, or decision-support tools that minimize educational resource waste, optimize primary-to-secondary retention, and pinpoint where targeted sustainability curricula and reusable learning materials can drive the highest impact for SDG 12." |
| Expectations | VERIFIED | Problem identification aligned with SDG 12; solution development ("A functional prototype, AI model, dashboard, or software application"); data-driven insights; impact measurement ("Defined metrics showing potential environmental and operational impact") |
| Solution: LearnYield decision-support tool, Q1 where it leaks / Q2 who is left behind / Q3 where to act | BRIEF-DECISION | `brief.md` §1–3 |
| Audience: ministry planners and funders | BRIEF-DECISION | `brief.md` §2 |

## Deliverables

| # | Deliverable | Status | Evidence |
|---|---|---|---|
| 1 | Project proposal: problem statement, objectives, proposed solution | VERIFIED | Deliverables list item 1 |
| 2 | Dataset: raw and/or processed | VERIFIED | item 2 |
| 3 | Jupyter notebook / Python scripts: cleaning, EDA, analysis, model development | VERIFIED | item 3 |
| 4 | Machine learning model: trained model, "where applicable" | VERIFIED | item 4 |
| 5 | Interactive dashboard (Power BI, Tableau, Streamlit or other) | VERIFIED | item 5. Streamlit = BRIEF-DECISION |
| 6 | Working prototype / application | VERIFIED | item 6 (the Streamlit app serves 5 and 6) |
| 7 | GitHub repository: source code, README, project documentation | VERIFIED | item 7 |
| 8 | Impact assessment: "Evidence or estimates of waste reduction, resource optimization, or environmental benefits" | VERIFIED | item 8 |
| 9 | Final presentation: "PowerPoint slides explaining the problem, approach, solution, and impact" | VERIFIED | item 9; see submission format |
| 10 | Demo video: "strictly capped at 10MB in MP4, MOV, Mkv format" | VERIFIED | item 10. Participant records it (USER/BRIEF) |
| — | Data collection & preparation: documents relevant datasets and sources | VERIFIED | |
| — | Project documentation: problem, methodology, solution, expected outcomes | VERIFIED | |
| — | Final presentation: "A working demo and pitch highlighting the solution's scalability and sustainability" | VERIFIED | |

## Submission format and rules

| Rule | Status | Evidence |
|---|---|---|
| All deliverables, analysis, scripts and visualisations publicly accessible | VERIFIED | "must be publicly accessible" |
| README must explain deployment | VERIFIED | "GitHub repositories must contain a comprehensive readme markdown file explaining your deployment." |
| No late submissions; portal locks at deadline hour | VERIFIED | |
| Title slide: team name and all contributing members | VERIFIED | Team **Snickers**, member **Victor Babaniyi** (USER) |
| Pitch deck: single compiled PDF, max 12 slides, executive conclusions | VERIFIED | "single, compiled PDF file. The slide length is strictly capped at 12 slides" |
| Every chart footer "Source: Our World in Data / World Bank (see README). LearnYield analysis." | BRIEF-DECISION | `brief.md` §10 |
| App deployed at a public URL | BRIEF-DECISION (consistent with the public-access rule) | |

## Deadline

| Item | Status | Value |
|---|---|---|
| Submission lock | **ASSUMED** (USER instructed "assume 24h from now") | **2026-11-29, ~23:00 local** |
| Live presentation | VERIFIED | Day 2, "Each Participant has 10 mins to present" |

## Evaluation

There is **no quantitative leaderboard metric**. The competition is judged by panel against the criteria below.
**No weights are given** for any criterion: VERIFIED by absence. Provisional equal weights are used and
tested for sensitivity (Master Mission §22).

**Day 1 (submission), VERIFIED:**
1. Problem Relevance & Understanding: "Is the problem clearly defined?"
2. Innovation & Creativity: "Is the solution innovative?"
3. Technical Implementation: "Does the prototype actually work?"
4. Impact & Scalability: "Does it have measurable social or economic impact?"
5. User Experience & Product Design: "Does the design effectively solve the users problem?"
6. Presentation & Pitch: "Do you convincingly explain why the solution matters?"

**Day 2 (live, 10 minutes), VERIFIED:**
1. Understanding of the case study
2. Participant eloquence
3. Time management (10 minutes each)
4. Ability to respond to questions with conviction
5. Quality of insights and recommendations: "depth, originality, and effectiveness"

## Data-use restrictions

| Item | Status | Evidence |
|---|---|---|
| No restriction on external data stated | VERIFIED by absence | Original requires documenting "relevant datasets and sources" |
| External data limited to cited public World Bank / UIS / GEM sources in `brief.md` §6; never invent a factor | BRIEF-DECISION | |
| Supplied data are public OWID country aggregates, no personal data, publishable | BRIEF-DECISION; consistent with Mission 1 profiling | |

## Conflicts between the brief and the Master Mission (brief wins)

1. The Master Mission's seven generic criteria give way to the six Day-1 and five Day-2 organiser criteria.
   The scorecard is built on the organiser criteria.
2. The Master Mission's full ML-benchmarking and causal missions are scoped down: `brief.md` §12 asks for N/A
   or a light version (country-level observational data).
3. Presentation: "PowerPoint slides" (deliverable 9) plus "single, compiled PDF" (rule). Both are produced: slides
   compiled to one PDF of 12 slides or fewer.
