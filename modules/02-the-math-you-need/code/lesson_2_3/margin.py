import math

def margin(acc, n):
    # 95% margin of error for an accuracy measured on n questions
    return 1.96 * math.sqrt(acc * (1 - acc) / n)

for n in [50, 100, 1000]:
    print(f"80% accuracy on {n:4d} questions: +/- {margin(0.8, n):.1%}")
