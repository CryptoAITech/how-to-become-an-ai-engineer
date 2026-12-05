scores = {"doc_a": 0.91, "doc_b": 0.42, "doc_c": 0.77}
for i, (doc, score) in enumerate(scores.items(), start=1):
    if score >= 0.8:
        label = "strong"
    elif score >= 0.5:
        label = "ok"
    else:
        label = "weak"
    print(i, doc, score, label)

attempt = 0
while attempt < 3:
    attempt += 1
    print("attempt", attempt)
