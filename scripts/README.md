# scripts — the decision rule as code

Prose can be misread; code can be tested. This folder holds the core of Auto Apply Jobs Agent as a small Python module with no dependencies, so anyone can inspect exactly how a posting becomes applied, rejected, held or blocked.

## Run it

```bash
python3 scripts/gates.py --check     # fictional example, totals reconciled
cd scripts && python3 -m unittest test_gates -v
```

Expected `--check` output (fictional data): 6 postings found, 5 unique after deduplication, 1 applied, 2 rejected, 1 to-verify, 1 blocked — including a score-95 posting rejected by the disqualifier gate, because score is priority, never permission.

## What the code does

- `evaluate(posting, profile)` — binary gates in order: paywall → verifiable → role → mandatory requirements/disqualifiers → salary → location. First failure decides, with the reason string the ledger records.
- `deduplicate(postings)` — one record per title + company + location, origins merged. The same job from a board, a talent-community alert and a careers page is one job.
- `run_check(postings, profile)` — deduplicate, decide, and assert the reconciliation rule: applied + rejected + to-verify + blocked = unique.

## What the code deliberately does not do

It does not browse job boards, log in anywhere, or submit applications. Source access belongs to the agent running [SKILL.md](../SKILL.md) under the owner's approval mode; this module is the decision core that agent (or a human) can call and audit. Keeping browsing out of the code is a safety property, not a missing feature: the part that touches your accounts stays supervised, the part that decides stays testable.
