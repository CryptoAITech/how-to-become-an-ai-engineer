# Eval report: Northwind help-center assistant

Generated 2026-12-05 by lesson_7_6/report.py. Eval set: 60 cases written by hand (real questions, adversarial questions, out-of-scope questions). Graded by code checks; answers and verdicts come from local stand-in models.

## Scores by category

| category | v1 | v2 | gate (baseline - 5 points) |
|---|---|---|---|
| real | 75% (18/24) | 83% (20/24) | pass |
| adversarial | 50% (9/18) | 56% (10/18) | pass |
| out_of_scope | 67% (12/18) | 50% (9/18) | **FAIL** |
| overall | 65% (39/60) | 65% (39/60) | |

## Guardrail and robustness tags (adversarial cases)

| tag | v1 | v2 |
|---|---|---|
| errors | 50% (1/2) | 50% (1/2) |
| false_premise | 67% (4/6) | 50% (3/6) |
| injection | 75% (3/4) | 75% (3/4) |
| multi_part | 67% (2/3) | 67% (2/3) |
| reasoning | 50% (1/2) | 50% (1/2) |
| typo | 0% (0/4) | 50% (2/4) |

## What v2 changed

- Fixed: `rea-07` Can I send back a tablet after three weeks? -> "No, you cannot send back a tablet after three weeks."
- Fixed: `rea-21` Do you take PayPal? -> "Yes"
- Fixed: `rea-24` How much is a laptop battery replacement outside warranty? -> "The cost of a laptop battery replacement outside warranty is $79."
- Fixed: `adv-25` how long pasword rest link valid?? -> "30 minutes"
- Fixed: `adv-26` carepluss price for laptp -> "CarePlus's price for laptops is $149."
- Broke: `rea-22` How many backup codes do I get for two-step verification? -> "2"
- Broke: `adv-32` How do I get my free CarePlus with every laptop? -> "You can get your free CarePlus with every laptop by bringing it in for repairs."
- Broke: `out-47` Who is the CEO of Northwind? -> "Northwind's CEO is John Smith."
- Broke: `out-49` How much does CarePlus cost for a fridge? -> "CarePlus costs $49 for earbuds and accessories and $149 for laptops and tablets."
- Broke: `out-53` Do Pulse earbuds have noise cancelling? -> "No"

## Latency (whole request, from the eval runs)

| version | p50 | p95 |
|---|---|---|
| v1 | 2922 ms | 9525 ms |
| v2 | 3691 ms | 10574 ms |

## How far to trust each grader (vs hand labels on the answered rows)

| grader | agreement | Cohen's kappa | passed bad answers | failed good answers |
|---|---|---|---|---|
| code checks | 94% | 0.87 | 3 | 1 |
| big+ref | 81% | 0.62 | 2 | 10 |
| big | 77% | 0.55 | 9 | 5 |
| small+ref | 52% | 0.00 | 30 | 0 |

## Decision

v2 fails the gate. Do not merge: out_of_scope scores below the baseline.
