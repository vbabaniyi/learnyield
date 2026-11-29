# Evidence packet: final submission review (Mission 16)

Review this as the complete hackathon submission "LearnYield" (Team Snickers), an education / SDG 12 hackathon.
The panel judges it; there is no leaderboard metric. The organiser criteria are in reports/competition_brief.md
(repository root).

What a judge sees (paths relative to the repository root C:\Users\USER\hackathons\learnyield):
- Pitch deck: presentation/LearnYield_pitch.pdf. **Read its source presentation/deck.html**, which has the same text,
  with figures in reports/figures/*.png. The PDF cannot be rendered in this environment.
- Live-pitch script and Q&A: presentation/presentation_script.md, presentation/judges_questions.md, presentation/demo_guide.md
- Project proposal: reports/project_proposal.md; README.md (deployment, method, limitations)
- App: app/Home.py and app/app_pages/*.py (Streamlit). You may run AppTest via `.venv/Scripts/python.exe -m pytest tests/test_app.py -q`
- Findings and methods: reports/statistical_findings.md, reports/decision_framework.md, reports/eda_findings.md,
  reports/responsible_ai.md, reports/prediction_experiments.md, reports/data_quality_report.md
- Code and data: src/learnyield/, scripts/, data/, artifacts/*.json
- Review history (part of the submission): review/review_resolution.md

Independence rule: do NOT open any file in review/ whose name starts with "final_" (other reviewers are writing there
in parallel), and do not read PLANS.md or DECISIONS.md.
