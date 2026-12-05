"""The 60 TEST tickets, written by hand in a different voice from the training templates. Never used for training."""
import json
TEST = {
"billing": [
 "Hello, my bank statement shows two identical payments to Northwind on the 3rd but I only placed one order.",
 "Checkout keeps rejecting my Mastercard even though it works everywhere else.",
 "I'm a small business, can you send me a VAT invoice for the three monitors?",
 "Your site took the money but my order page still says awaiting payment.",
 "The discount code from your newsletter gives an 'invalid code' message.",
 "I bought headphones for $129 and today they're $99. Do you refund the difference?",
 "There's a $14.99 charge I don't understand on my last order.",
 "Can I use two gift cards and put the rest on my credit card?",
 "need to update my expired card so my next order goes through",
 "Why was I charged before my order even shipped?"],
"shipping": [
 "It's been 9 days and the package still says label created.",
 "I moved last week. Can my order be sent to my new address instead? It hasn't shipped yet.",
 "Tracking says delivered at 2pm but there's nothing at my door or with my neighbours.",
 "Do you offer delivery to Canada?",
 "My order was split into two boxes and only one has arrived.",
 "I chose in-store pickup. How long will the store keep my order?",
 "What does 'exception' mean on my tracking page?",
 "I'll be away until Thursday, can you delay delivery?",
 "Is there a faster option than standard shipping for a gift I need by Saturday?",
 "The driver left my parcel in the rain and the box is soaked, but the laptop inside works fine. Can you tell drivers to use the side door?"],
"returns": [
 "The tablet is fine but I just don't use it. Can I still send it back after 20 days?",
 "I ordered the earbuds in white but want black instead, how do I swap?",
 "Where do I print the label to mail my speaker back?",
 "Sent the monitor back two weeks ago and still no money in my account.",
 "Do opened earbuds count as returnable if I didn't break the seal on the tips?",
 "My grandma gave me a keyboard as a gift and I'd like store credit for it.",
 "Can I bring an online order back to a store instead of shipping it?",
 "I received a smartwatch I never ordered, how do I give it back?",
 "Who pays the postage if I return something I changed my mind about?",
 "The laptop arrived and I don't like the keyboard feel. I want my money back."],
"account": [
 "I keep entering my password and it says it's wrong, but I'm sure it's right.",
 "The reset email never shows up, not even in spam.",
 "Your site says my account is locked after too many attempts.",
 "I changed phones and now I can't get the verification code.",
 "Please close my account and erase my data.",
 "I'd like to log in with my work email instead of my personal one.",
 "Got an email saying someone signed in from another country. That wasn't me!",
 "How many points do I need for a reward, and how many do I have now?",
 "Where are the security settings to set up an authenticator app?",
 "I created two accounts by accident, can you combine the order history?"],
"tech_support": [
 "My new Aero 14 gets stuck on the logo screen every time I boot it.",
 "The earbuds only play sound in the left ear.",
 "Tablet says 'E-217' when I try to install the latest update.",
 "How do I get my speaker on the 5 GHz Wi-Fi network?",
 "Laptop fan is extremely loud even when I'm just browsing.",
 "My smartwatch won't sync steps with the phone app anymore.",
 "Monitor says no signal when I plug in my laptop with HDMI.",
 "I can't figure out how to turn on the keyboard backlight.",
 "Phone gets really hot when charging, is that normal?",
 "The headphones' noise cancelling switch does nothing."],
"warranty": [
 "The screen on my laptop has a dead line across it after 8 months. Is that covered?",
 "How much would it cost to add CarePlus to the tablet I bought last week?",
 "My earbuds' battery lasts 20 minutes now. Can you swap the battery?",
 "I spilled coffee on my keyboard. Does CarePlus cover liquid damage?",
 "My phone has been at your repair center for 10 days, when will it be back?",
 "Can I get the cracked screen on my tablet fixed even though I don't have CarePlus?",
 "The replacement unit you sent under warranty has the same fault.",
 "How do I start a claim for my broken smartwatch?",
 "I sold my laptop, does the CarePlus plan go to the buyer?",
 "Is the hinge crack on my Aero 14 a manufacturing defect you'll repair for free?"],
}
with open("test_tickets.jsonl", "w") as f:
    n = 0
    for q, ts in TEST.items():
        for t in ts: n += 1; f.write(json.dumps({"id": f"t{n:02d}", "ticket": t, "queue": q}) + "\n")
print(n, "test tickets")
