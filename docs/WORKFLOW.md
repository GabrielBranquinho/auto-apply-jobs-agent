# Workflow — one check, start to report

This is the order one auto-apply check actually happens in. The rule set is [SKILL.md](../SKILL.md); this file is the timeline, so you can see where a decision is made and what evidence it leaves.

## Before the first check

1. **Adaptation interview** — ten questions, one at a time ([SKILL.md](../SKILL.md#adaptation-interview-mandatory-before-starting)). For sources, the agent presents the skill's platform catalog (Brazil and international) and the owner only marks which ones to use and in which order — never asked to name platforms from zero; account/registered-resume status and edit permission are recorded per chosen source. Answers become the configuration sheet ([CONFIG.example.yaml](../CONFIG.example.yaml)).
2. **Owner confirms the sheet.** Nothing is searched before this. An unanswered field stays empty and becomes an exact question when a posting needs it.
3. **Approval mode set.** First run supervised, always.

## Each check

| Step | What happens | Evidence left |
|---|---|---|
| 1. Open source 1 | Only one source is processed at a time, in the configured order | Source named in the report |
| 2. Collect | New postings since the last check, plus a sweep of recent unanalyzed ones if configured. For a talent community: alert emails collected **and** the external careers listing reviewed | Raw count per source |
| 3. Verify alert domains | Sender/domain checked against the registered official domain before any link is followed | Suspicious alerts recorded, links untouched |
| 4. Deduplicate | By posting id and title + company + location, across **all** sources, before any counting | Unique total; origins noted per job |
| 5. Read in full | Every unique posting read completely — careers-site text for company postings, never the alert summary | Requirement checklist per job: met / not met / not stated |
| 6. Apply gates | Role, mandatory requirements, salary, location/schedule, disqualifiers. Score, if any, only orders reading | Decision per job: apply / reject + reason / hold to-verify / blocked |
| 7. Supervised pause (first run) | Full decision list shown to the owner before any submission | Owner approval recorded |
| 8. Apply | Only all-gates-passed jobs; registered profile verified first; forms filled with known factual data only; unknown/subjective/sensitive/paid stops as an exact question | Submission confirmation per application |
| 9. Record | One ledger line per job ([templates/ledger.md](../templates/ledger.md)), totals reconciled: applied + rejected + held + blocked = unique total | Ledger updated, read back |
| 10. Report | Per source, with origin breakdown in every total; stage changes, approvals and interviews flagged immediately | Report on the configured channel |
| 11. Next source | Only after the previous source's record is closed and read back | Sequential order preserved |

A blocked source (expired login, 2FA, rate limit, paywall) parks at its step, is reported with its exact state, and the check continues with the independent sources. No retry loop, ever.

## Between checks

- **Recruiter-email monitoring** runs on its own cadence (example: every 2 hours), only for emails linked to recorded applications: progress, invitation, rejection, deadline. Novelty alerts immediately; no reply is sent and no test is started for you.
- **Daily consolidation** reconciles totals, lists applications awaiting reply, replies and interviews. Divergence between sources is written down, not averaged away.

## Worked miniature (fictional)

Sources: board A (14 new), board B (11 new), Example Omega talent-community alerts (4). Raw total 29. Deduplication finds 8 repeats — including 2 Omega jobs also on a board — so the unique total is 21. Full reading and gates: 4 applied, 10 rejected with reasons (5 require a driver's license the person doesn't have, 3 pay below the floor, 2 are refused roles), 5 held to-verify (empty or confidential descriptions), 2 blocked by paywall. 4 + 10 + 5 + 2 = 21: the check reconciles, and the report says so. Full narrative: [examples/fictional-run.md](../examples/fictional-run.md).
