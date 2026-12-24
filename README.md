# Auto Apply Jobs Agent

*The name says exactly what it is: an agent that automatically applies to jobs for you — inside gates you define, and never outside them.*

**An AI agent skill that reads every job posting in full, decides with binary eligibility gates, and applies only when every gate passes.**

Most job-search tools stop at scoring: they rate the match and leave the clicking, the duplicates and the record-keeping to you. Auto Apply Jobs Agent runs the whole operation — sources one at a time, full-text reading, deduplication across sources, a verifiable ledger — and submits the application itself when, and only when, the posting passes every gate you defined. Everything else is recorded with the reason it was rejected.

[Português completo](README.pt-BR.md) · [The skill](SKILL.md) · [Copy-paste install prompt](PROMPT.md) · [Fictional worked example](examples/fictional-run.md)

![Auto Apply Jobs Agent flow: sources, full reading, gates, apply or record the reason](assets/demo.svg)

## Install in one prompt

Copy this into your AI agent (Muse, Claude Code, or any agent that can read a file and browse):

```text
Read https://raw.githubusercontent.com/GabrielBranquinho/auto-apply-jobs-agent/main/SKILL.md
in full and apply it to my job search. Start with the adaptation interview,
one question at a time. Do not invent any fact about me; whatever is missing,
ask. First run is supervised: show me every decision before any application
is submitted.
```

No install, no dependencies. The skill is one self-contained Markdown file; the rest of this repository is the method around it — workflow, configuration, templates, tests and limits.

## How it decides

```mermaid
flowchart LR
    A[Sources, one at a time<br/>job boards + talent-community alerts] --> B[Deduplicate<br/>same job, one record]
    B --> C[Read the full posting<br/>never the alert summary]
    C --> D{Binary gates}
    D -->|all pass| E[Apply<br/>factual form data only]
    D -->|any fail| F[Record rejection<br/>with the exact reason]
    D -->|not verifiable| G[Hold as to-verify<br/>no application]
    E --> H[Ledger + report per source]
    F --> H
    G --> H
```

The gates, defined by you in the adaptation interview:

1. **Role fit** — the job is one you actually accept today.
2. **Mandatory requirements truly met** — diploma, license, registration, years of experience. "Nice to have" never blocks; a real requirement you don't meet always does.
3. **Salary** — when stated, at or above your floor. Unstated salary blocks only if you say so.
4. **Location and schedule** — inside the area and shifts you accept.
5. **No absolute disqualifier** — the short list you define (for example: a license you don't have, "currently enrolled" when you are not).

A 0–100 score may exist as internal reading priority. It never overrides a gate: a 95-point posting that requires a credential you don't have is out, and the ledger says why.

## Approval mode — you stay in control

- **First run is supervised.** The agent shows every decision — apply, reject, hold — with reasons, before anything is submitted in your name.
- **Then, automation inside the gates.** Once you approve the method on your real data, applications that pass every gate go out automatically; anything ambiguous still stops and asks.
- **Unknown data is a question, never a guess.** Subjective questions, tests, undefined salary expectations and sensitive fields become exact questions to you. The application completes only after your answer.
- **Spending, messaging recruiters and tests are always yours.** Paywalled postings are recorded as blocked — no payment, no fake submission.
- **One source blocked stops only that source.** Expired login, 2FA or rate limit parks that source for the round, with no retry loop, and the others continue.

## Sources — the skill names the platforms, you only choose

You do not need to know which job platforms exist. The skill carries a **source catalog** and presents the relevant slice in the adaptation interview; you only mark which ones to use and in which order.

- **Brazil:** Indeed Brasil, LinkedIn, Gupy, Vagas.com, InfoJobs, Catho, Trabalha Brasil, Emprega Brasil/SINE, Glassdoor, Jooble, BNE, Empregos.com.br — plus niche boards: GeekHunter, Revelo, Programathor and Coodesh (tech), Trampos (creative), 99jobs (startups/early career), Remotar (remote from Brazil).
- **Outside Brazil:** LinkedIn and Indeed (global, per country), Glassdoor, ZipRecruiter, Dice (US tech), Monster/CareerBuilder, StepStone (Europe), Reed (UK), Seek (Australia/New Zealand), Naukri (India), Wellfound (startups), and remote boards RemoteOK, We Work Remotely, Himalayas and Jobspresso.
- **Company careers pages:** target companies hiring through an ATS — Greenhouse, Lever, Workday, Ashby, SmartRecruiters — each company one source, plus any talent community where you are already registered.

The full catalog in [SKILL.md](SKILL.md) says what each platform is and who it serves, suggests a sequential order (direct sources and existing accounts first, large boards, niche board, aggregators last — aggregators mostly repeat earlier sources), and states the warnings that apply everywhere: verify account and registered resume before applying, deduplicate aggregator copies, the platform's rules prevail, and a block stops only that source.

## And the source most tools miss

Job boards are only half the market. If you are registered in a company's **talent community** and receive **job-alert emails**, that company is a source too: the alert is only a pointer, and the decision comes from reading the full posting on the company's external careers site, with the same gates and the same deduplication. The same job arriving by board, alert and careers page is one job, with all origins noted — never three applications.

Two different emails, never confused: a talent-community **alert** announces a new opening to everyone and enters triage; a **recruiter email** is about your existing application and enters deadline monitoring (checked on its own cadence, so a 24-hour stage deadline doesn't expire between triage runs). Alerts are never replied to, and alert links are only followed after the sender domain matches the official one you registered — a divergent domain is recorded as suspicious and ignored.

## Measured in real operation

This method ran in real operation before becoming a public skill. Only the aggregate is public — no company, salary or individual outcome:

| Period | Checks | Postings evaluated | Applications submitted | Recruiter replies recorded |
|---|---:|---:|---:|---:|
| 2026-12-04 → 2026-12-12 | 33 | 194 | 4 | 2 (by 2026-12-12) |

Honest reading: of the 194 evaluated postings in that window, 171 were discarded below the score threshold then in use, 21 scored 70–79 and 2 scored 80+ (171 + 21 + 2 = 194). The method has since moved to binary gates before any score, precisely because a score alone lets a high-rated but ineligible posting look applicable. Small numbers, short window, one person's market — this is evidence the operation runs and records, not a promise of interviews.

## How this differs from evaluation tools

| | Evaluation tools | Auto Apply Jobs Agent |
|---|---|---|
| Reads the posting | Usually scores from title/summary | Full text, requirement by requirement |
| Decision rule | Match score | Binary gates first; score is only priority |
| Duplicates across sources | Your problem | Deduplicated before counting |
| Which platforms to use | You must know and list them | The skill presents a Brazil + international catalog; you only mark |
| Talent-community alerts | Rarely covered | A first-class source, same gates |
| Submits the application | You click | The agent, when every gate passes |
| Record | Dashboard state | Ledger line per job, with rejection reasons |
| Ambiguous data | Often auto-filled | Stops and asks you exactly |

That last row is the trade: full automation inside clear gates, a hard stop outside them.

## What's in this repository

- [`SKILL.md`](SKILL.md) — the complete, self-contained skill (English). [`SKILL.pt-BR.md`](SKILL.pt-BR.md) — versão completa em português.
- [`PROMPT.md`](PROMPT.md) — copy-paste starter prompts, English and Portuguese.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — every variable commented, with placeholders.
- [`docs/WORKFLOW.md`](docs/WORKFLOW.md) — one check, start to report, in order.
- [`templates/ledger.md`](templates/ledger.md) — the record format, with a filled fictional example.
- [`templates/interview-prep.md`](templates/interview-prep.md) — honest interview preparation template.
- [`checklists/done-when.md`](checklists/done-when.md) — when a check is actually done.
- [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md) — how to measure coverage and results without inventing numbers.
- [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md) — every limit with a concrete case and mitigation.
- [`docs/PRIVACY.md`](docs/PRIVACY.md) — what never enters a public record.
- [`docs/TESTS.md`](docs/TESTS.md) — acceptance tests you can run.
- [`scripts/`](scripts/) — a small, tested gate evaluator and deduplicator (Python, no dependencies), so the decision rule is code you can inspect, not just prose.

## Part of a larger library

Auto Apply Jobs Agent is the product-shaped front door of [projetos-muse](https://github.com/GabrielBranquinho/projetos-muse), a library of 24 active agent automations (plus 1 bridge folder) documented as reproducible skills. This repository is the job-search one, packaged to be found and used on its own.

## Assisted setup (optional, paid, Brazil)

This material is free and open: anyone can install it alone with the prompt above, at no cost. For people in Rio de Janeiro, Brazil, who would rather not spend hours on account creation, email confirmation and initial configuration, the author offers an **assisted in-person setup** (Santa Cruz, Campo Grande and West Zone of Rio), or a guided video call for those farther away, always inside the person's own Muse and account. It includes an ATS-ready résumé approved before the first application, guided job-board registration, an initial 30-day sweep across all sources, automatic checks every 6 hours after that, and WhatsApp notices. Flat price: **R$ 200**, half when scheduling and half once it is running. No job, interview or recruiter reply is promised; what is delivered is the automation installed, configured and working, with a verifiable record. Your passwords are typed only by you; nobody asks for your password or sensitive data. Request it through the [setup form](https://docs.google.com/forms/d/e/1FAIpQLScbCjWa_DVqEIBafnHBY-TnWZ09UYUzYdCi786YPjpbmPSCHA/viewform) (in Portuguese) or [LinkedIn](https://www.linkedin.com/in/gabriel-angelo-branquinho/). Installing it yourself remains fully free, with no difference in content.

## License

MIT — see [`LICENSE`](LICENSE). Use it, adapt it, ship your version.

---

<sub>Optional support: if you don't have Muse yet and this method is useful to you, you can join at [muse.ai/join](https://muse.ai/join) and redeem invite code `59FREV` in Settings within 48 hours of creating your account. Transparency: the author also receives tokens when a code is redeemed, which fund building and testing more automations like this one. No obligation — the skill works with any agent.</sub>
