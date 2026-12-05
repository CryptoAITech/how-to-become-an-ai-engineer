"""Checks the math behind every Module 2 demo (run: python tests/test_module2.py)."""
import math, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
def run(lesson, f):
    return subprocess.run([sys.executable, f], cwd=ROOT / lesson, capture_output=True, text=True, check=True).stdout
def softmax(z):
    e = np.exp(z - z.max()); return e / e.sum()
checks = 0
# cosine: same direction = 1, right angle = 0, length does not matter
a, b = np.array([1.0, 2.0]), np.array([10.0, 20.0])
assert abs(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)) - 1) < 1e-12; checks += 1
assert "cos(short, other)  = 0.0" in run('lesson_2_1', 'length.py'); checks += 1
assert run('lesson_2_1', 'search.py').splitlines()[0].endswith("How to reset your password"); checks += 1
# softmax sums to 1; temperature sharpens / flattens
z = np.array([6.0, 3.5, 3.0, 0.5])
assert abs(softmax(z).sum() - 1) < 1e-12; checks += 1
assert softmax(z / 0.2)[0] > softmax(z)[0] > softmax(z / 2.0)[0]; checks += 1
assert "['Paris', 'Lyon']" in run('lesson_2_2', 'top_p.py'); checks += 1
# percentiles and A/B
out = run('lesson_2_3', 'latency.py')
p95 = int(out.split('p95')[1].split(':')[1].split()[0]); med = int(out.split('median')[1].split(':')[1].split()[0])
assert p95 > 4 * med; checks += 1
assert "p=0.279" in run('lesson_2_3', 'ab_test.py'); checks += 1
assert abs(1.96 * math.sqrt(0.8 * 0.2 / 100) - 0.078) < 0.001; checks += 1
print(f"{checks} checks passed")
