VAGUE = "Classify the customer message."

CLEAR = """You sort support messages for a software company.
Categories: billing (charges, refunds, invoices), bug (something broken),
account (login, password, email, profile), other (anything else).
Answer with exactly one word: billing, bug, account or other."""

EXAMPLES = [("I was billed after I cancelled.", "billing"),
            ("Please refund my order.", "billing"),
            ("The page freezes when I scroll.", "bug"),
            ("I can't log in to my account.", "account"),
            ("Is there a mobile app?", "other")]
FEW_SHOT = CLEAR + "\nExamples:\n" + "\n".join(f"Message: {m}\nCategory: {c}" for m, c in EXAMPLES)
