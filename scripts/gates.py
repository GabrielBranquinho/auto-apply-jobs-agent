#!/usr/bin/env python3
"""Auto Apply Jobs Agent — binary gate evaluator and deduplicator.

The decision rule of the method as inspectable code: a posting is applied
to only when every binary gate passes. A score, if present, is reading
priority only and never overrides a gate.

Usage:
    python3 gates.py --check          # run the built-in fictional example
    python3 -m unittest test_gates    # run the test suite

No dependencies. Python 3.10+.
"""

from dataclasses import dataclass, field


@dataclass
class Profile:
    accepted_roles: set
    refused_roles: set = field(default_factory=set)
    salary_floor: float | None = None
    unstated_salary_blocks: bool = False
    accepted_locations: set = field(default_factory=set)  # empty = anywhere
    accepted_schedules: set = field(default_factory=set)  # empty = any
    disqualifiers: set = field(default_factory=set)  # requirement names


@dataclass
class Posting:
    title: str
    company: str
    location: str | None = None
    stated_salary: float | None = None
    mandatory_requirements: dict = field(default_factory=dict)
    # requirement name -> True (met) / False (not met) / None (not stated)
    verifiable: bool = True
    paywalled: bool = False
    schedule: str | None = None
    score: float | None = None  # priority only; never decides
    origins: list = field(default_factory=list)


@dataclass
class Decision:
    outcome: str  # "applied" | "rejected" | "to-verify" | "blocked"
    reason: str


def evaluate(posting: Posting, profile: Profile) -> Decision:
    """Apply the binary gates in order. First failure decides, with reason."""
    if posting.paywalled:
        return Decision("blocked", "application behind paywall")
    if not posting.verifiable:
        return Decision("to-verify", "posting not verifiable (empty or confidential)")
    role = posting.title.strip().lower()
    if role in {r.lower() for r in profile.refused_roles}:
        return Decision("rejected", f"role refused: {posting.title}")
    if profile.accepted_roles and role not in {r.lower() for r in profile.accepted_roles}:
        return Decision("rejected", f"role not in accepted list: {posting.title}")
    for name, met in posting.mandatory_requirements.items():
        if name in profile.disqualifiers and met is False:
            return Decision("rejected", f"disqualifier requirement: {name}")
        if met is False:
            return Decision("rejected", f"mandatory requirement not met: {name}")
        if met is None:
            return Decision("to-verify", f"mandatory requirement not stated: {name}")
    if posting.stated_salary is None:
        if profile.unstated_salary_blocks:
            return Decision("rejected", "salary not stated and unstated blocks")
    elif profile.salary_floor is not None and posting.stated_salary < profile.salary_floor:
        return Decision(
            "rejected",
            f"stated salary {posting.stated_salary:g} below floor {profile.salary_floor:g}",
        )
    if profile.accepted_locations:
        if posting.location is None:
            return Decision("to-verify", "location not stated")
        if posting.location.strip().lower() not in {
            loc.lower() for loc in profile.accepted_locations
        }:
            return Decision("rejected", f"location not accepted: {posting.location}")
    if profile.accepted_schedules:
        if posting.schedule is None:
            return Decision("to-verify", "schedule not stated")
        if posting.schedule.strip().lower() not in {
            sch.lower() for sch in profile.accepted_schedules
        }:
            return Decision("rejected", f"schedule not accepted: {posting.schedule}")
    return Decision("applied", "all gates passed")


def deduplicate(postings: list) -> list:
    """One record per title+company+location; origins merged, order kept."""
    seen = {}
    unique = []
    for posting in postings:
        key = (
            posting.title.strip().lower(),
            posting.company.strip().lower(),
            (posting.location or "").strip().lower(),
        )
        if key in seen:
            seen[key].origins.extend(
                o for o in posting.origins if o not in seen[key].origins
            )
        else:
            seen[key] = posting
            unique.append(posting)
    return unique


def run_check(postings: list, profile: Profile) -> dict:
    """Deduplicate, decide, and reconcile. Totals must sum to unique."""
    unique = deduplicate(postings)
    counts = {"applied": 0, "rejected": 0, "to-verify": 0, "blocked": 0}
    decisions = []
    for posting in unique:
        decision = evaluate(posting, profile)
        counts[decision.outcome] += 1
        decisions.append((posting, decision))
    assert sum(counts.values()) == len(unique), "totals do not reconcile"
    return {"found": len(postings), "unique": len(unique),
            "counts": counts, "decisions": decisions}


def _fictional_example() -> None:
    profile = Profile(
        accepted_roles={"warehouse assistant", "store attendant"},
        salary_floor=1800,
        accepted_locations={"Example City"},
        disqualifiers={"driver's license"},
    )
    postings = [
        Posting("Warehouse assistant", "Example Omega Inc.", "Example City",
                None, {"stock experience": True}, origins=["talent community alert"]),
        # Same job again from a board: must deduplicate into one record.
        Posting("Warehouse assistant", "Example Omega Inc.", "Example City",
                None, {"stock experience": True}, origins=["board A"]),
        Posting("Store attendant", "Example Retail Co.", "Example City",
                1500, {}, origins=["board A"]),
        Posting("Warehouse assistant", "Example Logistics", "Example City",
                None, {"driver's license": False}, score=95, origins=["board B"]),
        Posting("Store attendant", "Confidential", None,
                None, {}, verifiable=False, origins=["board B"]),
        Posting("Warehouse assistant", "Example Foods", "Example City",
                None, {}, paywalled=True, origins=["board A"]),
    ]
    result = run_check(postings, profile)
    print(f"found={result['found']} unique={result['unique']} counts={result['counts']}")
    for posting, decision in result["decisions"]:
        print(f"  {decision.outcome:9s} {posting.title} @ {posting.company}"
              f" via {', '.join(posting.origins)} — {decision.reason}")
    assert result["unique"] == 5
    assert result["counts"] == {"applied": 1, "rejected": 2,
                                 "to-verify": 1, "blocked": 1}
    print("check OK: totals reconcile, score 95 did not override the gate")


if __name__ == "__main__":
    import sys
    if "--check" in sys.argv:
        _fictional_example()
    else:
        print(__doc__)
