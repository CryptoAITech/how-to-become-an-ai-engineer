# Module 2 code: The math you actually need

Every snippet shown in the Module 2 videos is in this folder and was actually run. The real outputs are recorded in `_outputs/<demo>.json` (written by `run_demos.py`).

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy          # recorded with numpy 2.5.5, Python 3.13
```

## Files
| Lesson | File | What it shows |
|---|---|---|
| 2.1 | `lesson_2_1/vectors.py` | dot product, vector length, cosine similarity (cat / kitten / pizza toy vectors) |
| 2.1 | `lesson_2_1/length.py` | cosine ignores length: `[3,4]` vs `[6,8]` gives cos 1.0 |
| 2.1 | `lesson_2_1/search.py` | tiny semantic search: normalize, one matrix multiply, sort |
| 2.2 | `lesson_2_2/softmax.py` | logits to probabilities |
| 2.2 | `lesson_2_2/temperature.py` | the same logits at T = 0.2, 1.0, 2.0 |
| 2.2 | `lesson_2_2/sampling.py` | 1,000 sampled tokens per temperature (seed 42) |
| 2.2 | `lesson_2_2/top_p.py` | top-p (nucleus) cutoffs 0.90 and 0.99 |
| 2.3 | `lesson_2_3/latency.py` | mean, median, p95, p99 on 1,000 simulated latencies (seed 7) |
| 2.3 | `lesson_2_3/margin.py` | 95% margin of error for an eval score |
| 2.3 | `lesson_2_3/ab_test.py` | two-proportion z-test, n = 100 vs 1,000 per variant |

## Tests
```bash
python tests/test_module2.py      # 9 checks
python run_demos.py               # re-runs every demo and rewrites _outputs/
```

Notes: the vectors are hand-made toy vectors, not real embeddings. The latency data is simulated. The A/B test assumes randomly split, independent traffic; for offline evals on the same question set, use a paired test.
