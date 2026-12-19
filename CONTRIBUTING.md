# Contributing

Issues and pull requests are welcome, especially:

- **Real-use reports** — aggregates only (checks, unique postings, decisions by gate, window). No personal data, no company-by-company outcomes about a real person. See [docs/PRIVACY.md](docs/PRIVACY.md).
- **Gate or workflow defects** — a scenario where the method decides wrong, with the posting shape (fictionalized) and the expected decision.
- **Translations** — a new language version of the skill must be complete, not a summary, and must state how divergence with SKILL.md is handled.
- **Source patterns and catalog updates** — how a specific board or careers platform behaves (alert format, dedup keys, block behavior), and corrections to the skill's platform catalog (Brazil and international) when a platform appears, disappears or changes its rules, without credentials or account data. Catalog changes land in SKILL.md and SKILL.pt-BR.md together, with what the platform is and who it serves.

## Rules that keep this repository trustworthy

1. English and Portuguese versions change together. A change to SKILL.md without the same change to SKILL.pt-BR.md (and READMEs) is incomplete.
2. Numbers carry denominators and dates, or they don't merge. See [docs/METHODOLOGY.md](docs/METHODOLOGY.md).
3. Examples are fictional and labeled fictional. Masked identifiers use X masks, never realistic fakes.
4. The decision code stays dependency-free and tested: `cd scripts && python3 -m unittest test_gates` must pass.
5. No automation that violates a platform's rules, evades rate limits, or submits without the owner's approval mode. Supervised first run is not optional.
