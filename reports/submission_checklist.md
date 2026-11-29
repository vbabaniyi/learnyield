# Submission readiness checklist (Mission 19)

Checked 2026-11-29 against the organiser's rules (`reports/competition_brief.md`). **Evidence** shows how each item
was verified. The main branch is current on GitHub, and CI passes (32 tests).

## Hard rules

| Rule | Status | Evidence |
|---|---|---|
| Pitch deck is a single compiled PDF of 12 slides or fewer | ✅ | `presentation/LearnYield_pitch.pdf`: 12 pages (the build script asserts this) |
| Team name and all members on the title slide | ✅ | PDF page 1 text contains "Team Snickers" and "Victor Babaniyi" |
| All deliverables, analysis, scripts and visualisations publicly accessible | ✅ | Repo https://github.com/vbabaniyi/learnyield returns HTTP 200 anonymously; the PDF raw link returns 200 |
| GitHub README explains deployment | ✅ | README → *Deployment* (Streamlit Community Cloud steps) and *Run it locally* |
| Interactive dashboard / working prototype, public | ✅ | https://learnyield.streamlit.app: health endpoint `ok`; an anonymous browser session reaches `/nigeria` (HTTP 200) |
| Demo video under 10 MB, MP4/MOV/MKV | ✅ | `presentation/LearnYield_demo.mp4`: 3.13 MB, MP4 (H.264/AAC), 1280×720, 2:42. Recorded 2026-11-29 by a scripted browser on the live app, following `presentation/demo_video_script.md`, with synthetic (Windows TTS) narration. Every narrated number checked against the live app before recording; key frames inspected |
| No late submission | ⏳ **Participant** | Deadline assumed 2026-11-29 ~23:00 local (DECISIONS D001). Submit early |

## Deliverables (organiser list)

| # | Deliverable | Where |
|---|---|---|
| 1 | Project proposal | `reports/project_proposal.md` |
| 2 | Dataset (raw and processed) | `data/raw/` (4 supplied CSVs, unchanged, hash-checked), `data/external/` (World Bank downloads with provenance), `data/processed/` |
| 3 | Python scripts: cleaning, EDA, analysis, models | `scripts/m01…m17`, `src/learnyield/`; one command: `scripts/run_pipeline.py` |
| 4 | Trained models | `models/typology.joblib`, `models/lays_model.joblib` (code: `scripts/m10_decision.py`, `m07_prediction.py`) |
| 5 | Interactive dashboard | https://learnyield.streamlit.app |
| 6 | Working prototype | Same app: country explorer, adjustable priority weights, scenario calculator |
| 7 | GitHub repo with README and documentation | https://github.com/vbabaniyi/learnyield |
| 8 | Impact assessment | `reports/decision_framework.md` §5; the app's *Impact scenarios* page; slide 11 |
| 9 | Final presentation | `presentation/LearnYield_pitch.pdf`, `presentation/presentation_script.md`, `presentation/judges_questions.md` |
| 10 | Demo video (<10 MB) | `presentation/LearnYield_demo.mp4` (3.13 MB) |
| — | Data collection and preparation documented | `reports/data_quality_report.md`, `reports/transformation_ledger.md`, `data/external/SOURCES.md` |
| — | Project documentation (problem, methodology, solution, outcomes) | README, `reports/` (statistical findings, decision framework, responsible AI, prediction experiments) |

## Integrity checks

| Check | Status |
|---|---|
| Raw data unchanged | ✅ SHA-256 test (`tests/test_data.py`) |
| Every chart carries the source footer | ✅ shared `viz.style()` footer |
| Slide numbers match the analysis | ✅ the deck is generated from `artifacts/*.json`; reviewers re-derived about 50 numbers; mismatches were fixed (`review/review_resolution.md`) |
| App defaults match slide figures | ✅ regression test `test_impact_page_defaults_match_report_figures` |
| External figures sourced with URL and date | ✅ `data/external/SOURCES.md`, plus `.json` sidecars |
| Organiser's own document not republished | ✅ removed from git history before the first push (user decision) |
| No secrets or personal data in the repo | ✅ scan of tracked files (emails, tokens, local paths): none |
| Fresh-clone full pipeline rerun | ✅ 2026-11-29: a fresh clone of the public repo with a new venv ran all 10 pipeline steps (m01–m17, about 17 min total, 11.4 min of it prediction). Every regenerated file is **byte-identical** to the commit (tables, JSON, charts, trained models), except the pitch PDF, whose only difference is its embedded creation timestamp (text of all 12 pages and all images identical). 32/32 tests pass in the clone |

## Before submitting (participant)

1. Open https://learnyield.streamlit.app in a **private/incognito window** to confirm it loads without signing in.
2. Watch `presentation/LearnYield_demo.mp4` once with sound (3.13 MB, under the 10 MB cap). Optionally re-record with your own voice using `presentation/demo_guide.md`.
3. Upload the PDF, the video, the repo link and the app link to the portal well before the deadline.
