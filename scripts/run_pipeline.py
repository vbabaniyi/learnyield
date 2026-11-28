"""Regenerate every analytical artifact from data/raw + data/external.

Usage: .venv/Scripts/python.exe scripts/run_pipeline.py [--download]
"""
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = ["m01_dataset_intelligence.py", "m02_forensics.py", "m03_feasibility_sweep.py", "m04_build.py", "m05_eda.py", "m06_statistics.py", "m07_prediction.py", "m10_decision.py", "m12_responsible.py"]
if "--download" in sys.argv:
    STEPS.insert(0, "m02_download_external.py")
for s in STEPS:
    if (HERE / s).exists():
        print(f"\n=== {s}")
        runpy.run_path(str(HERE / s), run_name="__main__")
