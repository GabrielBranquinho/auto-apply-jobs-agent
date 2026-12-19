# Fictional worked example — one complete check

Every name, company and amount below is invented to show the method working. It is not anybody's data.

## Setup

A fictional person who works in customer service and stock defines:

- Accepted roles: "warehouse assistant", "store attendant". Refused: anything driving.
- Salary floor: 1,800 (currency units). Unstated salary does not block.
- One city, no relocation. Absolute disqualifier: requiring a driver's license, which they don't have.
- Three sources, in this order: board A, board B, and the talent community of the fictional Example Omega Inc., where they are registered and receive job alerts by email. Official alert domain registered in the interview. (In a real setup the boards are not invented names: the agent presents the skill's platform catalog for the person's country and field, and the person marks which platforms to use — here they stay fictional "board A/B" so the example carries nobody's real configuration.)
- Approval mode: this is not the first run; the method was approved supervised on real data, so all-gates-passed applications go out automatically. Unknown data still stops and asks.

## The check

**Collect.** Board A brings 14 new postings. Board B brings 11. Omega alerts point to 4 jobs. Raw total: 29. Before any alert link is followed, sender domains are checked against the registered official domain: all 4 match.

**Deduplicate.** Title + company + location matching finds 8 repeats across sources — including 2 Omega jobs that were also on board A. Unique total: **21 jobs**, not 29. Each surviving record notes all its origins.

**Read in full.** Every description is read completely. Omega jobs are read on Omega's external careers site, never from the alert summary. One Omega posting that looked perfect in the alert turns out, in the full text, to require a driver's license — exactly why the alert never decides.

**Gates.** Requirement by requirement:

- **4 applied** — every gate passed, resume version matched to the role family. One came from the Omega alert; the application went through the external candidate profile on the careers site.
- **10 rejected, reason recorded** — 5 require a driver's license (disqualifier), 3 state salaries below the floor (1,500, 1,650, 1,700), 2 are roles outside the accepted list.
- **5 to-verify** — empty description or confidential company with nothing checkable. No application sent for any of them.
- **2 blocked** — behind a paywall. Recorded as blocked; no payment, no fake submission.

**Reconcile.** 4 + 10 + 5 + 2 = 21, matching the deduplicated total. The report goes out per source, with origin breakdown.

**Between checks.** A fictional recruiter email opens a stage with a 24-hour deadline for one of the 4 applications. The recruiter-email monitoring, on its own 2-hour cadence in this example, records stage, company, role and deadline and alerts with emphasis — without replying to the recruiter and without starting any test, because replies and tests belong to the person.

## What this example proves and doesn't

It proves the arithmetic and the decision path: duplicates removed before counting, alert treated as pointer, disqualifier caught only in full text, every job accounted for exactly once. It does not prove outcomes: whether any of the 4 applications gets a reply is the market, not the method.
