# Evidence packet: Mission 12 (analysis, statistics, decision framework, responsible AI)

Project: "LearnYield", a decision-support analysis for an education / SDG 12 hackathon. The judges are a panel.
The project's central claims are in research_strategy.md §0 and statistical_findings.md.

Contents:
- eda_findings.md: the required descriptive analyses and the flagship 14-year decomposition
- statistical_findings.md: robustness grid and hypothesis tests
- prediction_experiments.md: the light predictive check
- decision_framework.md: typology, priority index, action tiers, intervention matcher, impact scenarios
- responsible_ai.md: fragility and responsible-AI checks
- *.json, *.csv: raw outputs
- figures/*.png: every chart that will appear in the app and slides

Code (runnable with .venv/Scripts/python.exe): scripts/m05_eda.py, m06_statistics.py, m07_prediction.py,
m10_decision.py, m12_responsible.py; src/learnyield/*.py. Processed data: data/processed/. Raw: data/raw/
(read-only). External: data/external/ (provenance sidecars and SOURCES.md).

Review question: are the central claims, the index, the tiers and the impact scenarios defensible in front of
an expert judge? Are any chart headlines stronger than their evidence? What is misleading, wrong or missing?
