# Evidence packet: Mission 3 (research question selection)

Project: an analysis for an education / SDG 12 hackathon. Country-level public data. The judging is by panel;
there is no leaderboard metric.

Contents:
- research_strategy.md: the proposed flagship question, thesis, supporting investigations and the scored candidate list (under review)
- data_quality_report.md, dataset_intelligence.md: data forensics this rests on
- forensics.json, m03_sweep.txt: the raw outputs behind the numbers

Code that produced them, which you may run with `.venv/Scripts/python.exe`:
- scripts/m02_forensics.py, scripts/m03_feasibility_sweep.py, src/learnyield/*.py
- Raw data: data/raw/*.csv (read-only). External World Bank data: data/external/*.csv (each with a .json provenance sidecar)

Review question: is the flagship thesis defensible and original? Are the supporting numbers correct? What would
break it in front of an expert judge?
