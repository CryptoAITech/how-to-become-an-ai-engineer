"""Builds the TRAINING tickets from templates I wrote (40 per queue). The test tickets are separate and hand-written."""
import json, random
random.seed(8)
P = {   # device / item fillers
 "dev": ["laptop", "Aero 14", "tablet", "Pulse earbuds", "phone", "monitor", "smartwatch", "speaker", "keyboard", "headphones"],
 "n": ["2", "3", "5", "7", "10", "12"], "order": ["#48213", "#50977", "#61204", "#33310", "#70452", "#58841"],
 "when": ["yesterday", "last week", "on Monday", "two days ago", "this morning", "last month"],
 "pay": ["Visa", "Mastercard", "PayPal", "debit card", "gift card", "Amex"],
}
T = {
"billing": ["I was charged twice for order {order}", "my {pay} got declined at checkout", "why is there a charge from Northwind I don't recognize",
 "can I pay with {pay}?", "the promo code SAVE10 isn't working", "I need an invoice for my {dev} purchase", "you billed me {when} but I cancelled",
 "how do I change the card on file", "checkout says payment failed, error E-402", "the price went down {when}, can I get the difference?",
 "is sales tax included in the price?", "my {pay} was charged but the order shows unpaid", "can I split a payment across two cards",
 "got charged the wrong amount for {order}", "where can I see my payment history"],
"shipping": ["where is my order {order}?", "my package was supposed to arrive {when}", "tracking hasn't updated in {n} days", "do you ship to Hawaii",
 "can I change the delivery address for {order}", "how long does express shipping take", "the courier says delivered but nothing is here",
 "how much is next-day delivery", "can I pick up my {dev} in store", "my order {order} is stuck in transit", "how long do you hold a pickup order",
 "the box arrived but the {dev} is missing from it", "do you deliver on weekends", "I need my {dev} by Friday, what are my options", "can I get a tracking number for {order}"],
"returns": ["I want to return my {dev}", "how do I send back the {dev} I bought {when}", "can I exchange the {dev} for a different color",
 "I need a return label for {order}", "what's the return window for a {dev}", "I returned my {dev} {when}, when do I get my refund",
 "can I return opened {dev}", "the {dev} doesn't fit my needs, can I send it back", "do I have to pay for return shipping",
 "can I return an item I bought in store by mail", "I got the wrong {dev} and want to swap it", "is it too late to return something from {when}",
 "how do I start a return", "my refund for the returned {dev} is missing", "can I return a gift without the receipt"],
"account": ["I forgot my password", "the password reset link expired", "my account is locked", "I'm not getting the two-step code",
 "how do I change the email on my account", "I lost my backup codes", "how do I delete my account", "someone else may have logged into my account",
 "can't sign in, it says wrong password", "how many rewards points do I have", "my points expired {when}", "how do I turn on two-step verification",
 "I want to change my username", "the sign-in page keeps looping", "how do I merge two accounts"],
"tech_support": ["my {dev} won't turn on", "how do I connect the {dev} to Wi-Fi", "the {dev} keeps restarting", "my {dev} shows error E-217",
 "how do I update the software on my {dev}", "the {dev} won't pair over Bluetooth", "screen flickers on my {dev}", "the {dev} is running really slow",
 "how do I set up my new {dev}", "no sound from my {dev}", "the {dev} won't charge past {n}%", "how do I factory reset my {dev}",
 "the touchpad on my {dev} stopped responding", "the {dev} app crashes on startup", "my {dev} disconnects every few minutes"],
"warranty": ["is my {dev} still under warranty", "how much is CarePlus for a {dev}", "my {dev} cracked, does CarePlus cover it", "I need a repair for my {dev}",
 "how long does a repair take", "the battery on my {dev} is dying after {n} months, can you replace it", "can I add CarePlus to my {dev} bought {when}",
 "my {dev} is faulty and I want a replacement under warranty", "how do I file a CarePlus claim", "does the warranty cover water damage",
 "I dropped my {dev}, can it be fixed", "how much is a battery replacement outside warranty", "where do I send my {dev} for repair",
 "my repaired {dev} broke again", "can I transfer CarePlus to a new owner"],
}
OPEN = ["", "", "", "hi, ", "hello, ", "hey ", "Hi there. ", "quick question: ", "urgent: "]
CLOSE = ["", "", "", " thanks", " thank you!", " please help", "??", " asap", ". Order {order}."]
def fill(s): return s.format(**{k: random.choice(v) for k, v in P.items()})
def noisy(s):
    s = random.choice(OPEN) + s + fill(random.choice(CLOSE))
    if random.random() < 0.3: s = s.lower()
    if random.random() < 0.15:                      # one typo: swap two letters
        i = random.randrange(1, max(2, len(s) - 2)); s = s[:i] + s[i+1] + s[i] + s[i+2:]
    return s.strip()
rows = []
for q, ts in T.items():
    seen = set()
    while len([r for r in rows if r["queue"] == q]) < 40:
        t = noisy(fill(random.choice(ts)))
        if t not in seen: seen.add(t); rows.append({"ticket": t, "queue": q})
random.shuffle(rows)
with open("train.jsonl", "w") as f:
    for r in rows: f.write(json.dumps(r) + "\n")
print(len(rows), "training tickets,", len(T), "queues,", sum(len(v) for v in T.values()), "templates")
