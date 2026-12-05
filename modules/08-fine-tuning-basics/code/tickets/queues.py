"""The six support queues and the routing rules a human agent follows."""
QUEUES = ["billing", "shipping", "returns", "account", "tech_support", "warranty"]

GUIDE = """billing: charges, declined cards, payment methods, invoices, promo codes, double charges
shipping: delivery times, tracking, late or lost packages, address changes, store pickup
returns: sending an item back, exchanges, return labels, refunds for a return
account: passwords, sign-in, two-step verification, locked accounts, email changes, rewards points
tech_support: setting up or troubleshooting a device, error messages on a device, software updates
warranty: CarePlus, repairs, replacing a broken or faulty device, battery replacement"""
