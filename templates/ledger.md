# Ledger template — one line per job, every decision explained

The ledger is the evidence. If a number appears in a report, it must be countable here; if a job was rejected, the reason is on its line. Keep your real ledger private — this template and its example are fictional.

## Columns

| Column | What goes in it |
|---|---|
| date | Date the job was decided (not just found) |
| source | Every origin: board name, and/or talent community (alert) + careers site |
| company | As stated in the posting; "confidential" when not stated |
| role | Posting title, normalized only if the original is kept somewhere |
| location | As stated; "not stated" is a value, not a blank |
| stated salary | Amount as published, or "not stated" |
| requirements | met / not met / not stated, per mandatory requirement |
| decision | applied / rejected / to-verify / blocked |
| reason | The exact gate or fact behind the decision |
| resume | Version used, when applied |
| stage | submitted / awaiting reply / stage name + deadline / rejected by company / interview |

## Fictional filled example

| date | source | company | role | location | stated salary | requirements | decision | reason | resume | stage |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | talent community (alert) + board A | Example Omega Inc. | Warehouse assistant | Example City | not stated | met | applied | all gates passed | resume-operations | submitted |
| 2026-12-18 | board A | Example Retail Co. | Store attendant | Example City | 1,500 | met | rejected | stated salary below floor 1,800 | — | — |
| 2026-12-18 | board B | Example Logistics | Delivery driver | Example City | not stated | not met | rejected | requires driver's license (disqualifier) | — | — |
| 2026-12-18 | board B | confidential | Operations assistant | not stated | not stated | not stated | to-verify | empty description, nothing verifiable | — | — |
| 2026-12-18 | board A | Example Foods | Stock clerk | Example City | not stated | met | blocked | application behind paywall | — | — |

## Reconciliation rule

At the end of each check: **applied + rejected + to-verify + blocked = unique jobs after deduplication**. If the sum doesn't match, the check is not done — find the missing or double-counted line before reporting. Totals in reports always carry the origin breakdown (how many came from each source), because a total without origins hides a source that silently stopped working.

## What never goes in a shared ledger

Document numbers, phone, full address, credentials, salary expectation, recruiter contact data, or anything from [docs/PRIVACY.md](../docs/PRIVACY.md). Aggregates (counts, rates, periods) are shareable; individual lines about a real person are not.
