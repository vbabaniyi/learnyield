# LearnYield: project facts

Follow the Master Mission (`~/.ai/MASTER_MISSION.md`). Re-read `PLANS.md` at the start of every session.

- **Domain:** global education (access, retention, learning quality, gender parity), framed through SDG 12
  (education resources wasted when schooling doesn't become learning). Country-level, observational, public data.
- **Competition:** Education track hackathon. Authoritative rules: `competition/Education.docx`; extracted in
  `reports/competition_brief.md`. Project decisions: `competition/brief.md`.
- **Deadline:** ASSUMED 2026-11-29 ~23:00 local. No late submissions.
- **Metric:** none. Panel-judged. Day 1: problem relevance, innovation, technical implementation,
  impact & scalability, UX & product design, presentation & pitch. Day 2: 10-minute live pitch and Q&A.
  No weights published.
- **Hard constraints:** pitch is a single PDF of 12 slides or fewer, with team "Snickers" and member
  Victor Babaniyi on the title slide; demo video under 10 MB; public GitHub repo with deployment README;
  publicly deployed Streamlit app.
- **Live app:** https://learnyield.streamlit.app (Streamlit Community Cloud, main file `app/Home.py`). Repo: https://github.com/vbabaniyi/learnyield
- **Stack:** Python 3.12 (`.venv`), pandas, statsmodels, scikit-learn, plotly, Streamlit.
- **Data:** `data/raw/` is read-only (OS flag plus settings deny). Join on ISO3 `Code`, never on name.
  Drop aggregate rows except `OWID_WRL` and `OWID_KOS`. External downloads go to `data/external/` with a
  source URL and date.
- **Chart footer:** "Source: Our World in Data / World Bank (see README). LearnYield analysis."

## Commands (Windows; no venv activation needed)

```
.venv\Scripts\python.exe -m pytest
.venv\Scripts\python.exe -m streamlit run app/Home.py
.venv\Scripts\python.exe scripts/run_pipeline.py      # regenerate all artifacts
```
