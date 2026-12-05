import math

def compare(a_ok, b_ok, n):
    pa, pb = a_ok / n, b_ok / n
    pooled = (a_ok + b_ok) / (2 * n)
    se = math.sqrt(pooled * (1 - pooled) * 2 / n)  # standard error of the diff
    z = (pb - pa) / se
    p_value = math.erfc(abs(z) / math.sqrt(2))  # two-sided
    print(f"n={n:5d}  A={pa:.0%}  B={pb:.0%}  diff={pb - pa:+.0%}  p={p_value:.3f}")

compare(78, 84, 100)  # 100 conversations per variant
compare(780, 840, 1000)  # same rates, 10x the traffic
