# Test set: 18 questions the help center answers (with a phrase the right chunk must contain), 4 it doesn't.
IN_SCOPE = [
    ("How long is a password reset link valid?", "valid for 30 minutes"),
    ("My card was declined with error E-402. What should I do?", "E-402 means"),
    ("What does E-409 mean?", "E-409 means"),
    ("I see error E-311 when I check out.", "E-311 means"),
    ("Checkout shows E-604. What now?", "E-604 means"),
    ("How much does CarePlus cost for a laptop?", "$149 for laptops"),
    ("Can I send back a tablet after three weeks?", "Laptops and tablets can be returned within 14 days"),
    ("Tracking says delivered but my parcel isn't here.", "wait 48 hours"),
    ("Do you deliver to Toronto?", "do not ship to Canada"),
    ("How do I pair my earbuds?", "hold the button on the back for 3 seconds"),
    ("What time do stores close on Sunday?", "11 am to 6 pm on Sunday"),
    ("How many points do I need for five dollars off?", "100 points are worth $5"),
    ("Is express shipping free for Gold members?", "Gold members get free express delivery"),
    ("How do I factory reset the Aero 14?", "volume-down key for 10 seconds"),
    ("Can I return opened software?", "Opened software, digital downloads"),
    ("How long until my refund shows up?", "within 5 business days after the warehouse"),
    ("What happens after five wrong passwords?", "locked for 15 minutes"),
    ("When does a laptop battery count as worn out?", "less than 80 percent"),
]
OUT_OF_SCOPE = [
    "What is the capital of France?",
    "Do you sell electric scooters?",
    "Who is the CEO of Northwind?",
    "Can you recommend a good pizza place nearby?",
]
