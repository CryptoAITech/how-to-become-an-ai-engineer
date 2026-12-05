"""The CI gate. Reads the eval run for the version under test and fails if any category
scores worse than the baseline (the scores of the version on main), beyond a small tolerance."""
import json, os, sys
from collections import defaultdict
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"
sys.path.insert(0, str(ROOT / "assistant"))
from versions import ACTIVE
BASELINE = json.loads((EVALS / "baseline.json").read_text())
TOLERANCE = 0.05                                    # about one case in a category of 18-24
VERSION = os.environ.get("APP_VERSION", ACTIVE)          # which run to grade; CI grades the active version
@pytest.fixture(scope="module")
def scores():
    by = defaultdict(list)
    for line in open(EVALS / "runs" / f"{VERSION}.jsonl"):
        r = json.loads(line); by[r["type"]].append(r["passed"])
    return {t: sum(v) / len(v) for t, v in by.items()}

@pytest.mark.parametrize("category", sorted(BASELINE))
def test_no_category_gets_worse(scores, category):
    assert scores[category] >= BASELINE[category] - TOLERANCE, \
        f"{category}: {scores[category]:.0%}, baseline {BASELINE[category]:.0%}"
