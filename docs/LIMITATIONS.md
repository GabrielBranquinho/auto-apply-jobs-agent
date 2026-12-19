# Limitations — each one with a concrete case and a mitigation

A method that hides its limits will break your trust exactly when you need it. These are the real ones.

## It does not promise a job, an interview, or a reply

The method organizes coverage and decisions; companies decide hiring. Concrete case: three correct, well-matched applications can receive zero replies, and that is not a triage defect — it is the market. Mitigation: measure what the method controls (coverage, decision quality, deadlines met), per [METHODOLOGY.md](METHODOLOGY.md), and judge it on that.

## Coverage is only the configured, accessible sources

A posting behind a subscription is recorded as blocked; pretending it was submitted would falsify the ledger. A talent community only covers what the company publishes to external candidates: an alert never sent and a role never posted on the external careers site are not seen. Mitigation: configure every source you actually have access to, and read the per-source report — a source that silently returns zero for weeks is visible there. The skill's platform catalog (Brazil and international) is a starting menu for that choice, not a guarantee: a listed platform may be unavailable in your country, change its rules, or forbid automated submission, in which case that source runs supervised (agent prepares, you click) or is parked — the platform's rules prevail over this method, always.

## Full reading is slower than scoring — on purpose

Reading every description requirement by requirement costs more agent time than rating titles. Concrete case: the disqualifying requirement (a license, a registration, "currently enrolled") frequently appears only deep in the full text, while the title and summary look perfect. Mitigation: deduplication before reading, so the expensive step runs once per unique job; score only orders the reading queue.

## Automation inside gates is still automation in your name

After the supervised first run, all-gates-passed applications submit without you seeing each one. If your gates are wrong — a role you actually refuse, a floor below what you accept — the agent will faithfully apply the wrong rule at scale. Mitigation: supervised first run on real data, ledger with reasons you can audit, and any ambiguity stops and asks. Review the rejection reasons weekly at first; they are your gates made visible.

## Platforms can block, expire, or change

Expired login, 2FA, rate limits, layout changes and anti-automation rules can park a source mid-check. The method stops that source, reports the exact state, and continues the others — it never retries in a loop and never works around a platform's rules. Concrete case: a board session expires during a check; that board contributes zero that round, and the report says so instead of silently shrinking coverage. Mitigation: you re-authenticate; the next check picks the source back up, and deduplication prevents double applications.

## Alert emails can be spoofed

A talent-community alert is an email with a link — a classic phishing shape. Mitigation built into the method: sender and domain are checked against the official domain registered in the interview before any link is followed; a divergent domain is recorded as suspicious, ignored, and the job, if real, is found directly on the official careers site. Alerts are never replied to.

## Unverifiable postings stay unapplied

Empty descriptions and confidential companies without checkable detail are held as to-verify, even with a perfect title. Concrete case: applying blind spends your application on a role that may require your exact disqualifier, and pollutes the ledger with a decision nobody can explain. Mitigation: held jobs are re-read when the posting gains detail; the hold is a recorded decision, not a silent skip.

## Subjective questions and tests remain yours

Behavioral answers, assessments and salary negotiation are not factual form-filling. The method stops, asks you exactly, and completes only after your answer — or records the application as waiting on you. This caps full automation deliberately: an invented answer in your name is worse than a delayed application.

## Time saved is only real if you measure it

Without your own before/after measurement, any "hours saved" number is invention. Mitigation: [METHODOLOGY.md](METHODOLOGY.md) defines the denominators; the aggregate in the README is reported with its window and its small size, not extrapolated.
