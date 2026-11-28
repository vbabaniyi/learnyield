"""Mission 4: build processed analysis tables."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from learnyield.build import build_all

r = build_all()
print({k: v.shape for k, v in r.items()}, "full_profile:", int(r["latest"].full_profile.sum()))
