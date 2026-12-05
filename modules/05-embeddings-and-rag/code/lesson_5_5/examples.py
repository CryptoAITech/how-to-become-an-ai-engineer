from hybrid import cs, hybrid, keyword, vector

for q in ["Checkout shows E-604. What now?", "Can I send back a tablet after three weeks?"]:
    print(q)
    for name, search in [("keyword", keyword), ("vector", vector), ("hybrid", hybrid)]:
        best = cs[search(q)[0]]
        print(f"   {name:8} -> {best['doc']} / {best['section']}")
