from nw import embed

facts = ["Damaged parcels must be reported within 7 days.",
         "If tracking shows delivered but you cannot find the parcel, wait 48 hours.",
         "The reset link is valid for 30 minutes.",
         "Stores are open 11 am to 6 pm on Sunday.",
         "CarePlus adds accidental damage, including drops and spills."]
fvecs = embed(facts)

for q in ["my package never showed up", "I dropped my laptop in the pool", "weekend opening times"]:
    scores = fvecs @ embed([q])[0]
    best = scores.argmax()
    shared = set(q.lower().split()) & set(facts[best].lower().rstrip(".").split())
    print(f"{q!r}\n   -> {facts[best]!r}  score {scores[best]:.2f}, shared words: {sorted(shared) or 'none'}")
