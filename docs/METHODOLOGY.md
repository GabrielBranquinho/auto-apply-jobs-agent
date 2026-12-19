# Methodology — measuring without inventing numbers

Job-search advice is full of percentages without denominators. This method reports only what it counted, with the window and the base attached.

## The denominators

Every rate names its base, in this order:

1. **Found** — raw postings collected across sources in the window.
2. **Unique** — after deduplication. This is the base for decision rates; using "found" inflates coverage with repeats.
3. **Decided** — applied + rejected + to-verify + blocked. Must equal unique, every check, or the check isn't done.
4. **Applied** — submitted and confirmed, not merely attempted.
5. **Replies / stages / interviews** — recorded from recruiter email or the source itself, dated.

A claim like "10% reply rate" is only meaningful as replies ÷ applied, over a stated window, with applications old enough to have been answered. Report the three numbers, not just the percentage.

## What to measure

| Question | Measure | Base |
|---|---|---|
| Is coverage real? | Unique jobs per check, per source | Checks in window |
| Are gates calibrated? | Rejection reasons distribution | Unique jobs |
| Is anything leaking? | To-verify aging (held > 7 days) | Held jobs |
| Are deadlines safe? | Stage deadlines met vs. missed | Deadlines recorded |
| Is it working? | Replies, stages, interviews | Applications submitted, with lag |

## Honest-reading rules

- **Small numbers stay small.** Four applications and two replies is a fact about a window, not a 50% reply rate to project. The README reports its measured window exactly this way.
- **Method changes break series.** When the decision rule changed from score threshold to binary gates, the old distribution stopped being comparable. Say so, date it, and start the new series — never splice them into one trend.
- **Zero is data.** A source returning zero new postings for several checks, or zero replies in a window, is reported as zero, not omitted.
- **Unverifiable is a category, not a pass.** Held and blocked jobs stay in the denominator with their reasons.
- **Time saved needs a baseline.** Measure your manual time for one check before claiming any saving; otherwise report checks and postings, not hours.

## Aggregate-only publication

Anything published from real operation is aggregate: counts, rates with denominators, periods. No company, salary or individual outcome. The sanitization rule is: remove the specific, keep the honest aggregate that proves real measurement happened.
