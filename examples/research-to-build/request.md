# Illustrative request: a local research-record checker

This entire case is fictional, supplied offline evidence. It demonstrates
handoffs and a runnable checker; it reports no real organization's research,
independently executed agents, adoption or business outcome.

## Situation and decision

A fictional team saves source notes but sometimes cites missing source IDs or
accidentally enters tomorrow's checked date. It wants repeatable record checks
before a human reviews whether the sources actually support the conclusion.

> Compare a manual checklist, a schema-library approach and a small local
> checker. Use only the two supplied requirement statements in research.json.
> No web, credentials, paid services or additional packages. Propose the
> smallest solution, review the plan, and stop at build approval.

The public implementation is already included for readers to run. The later
example approval is part of this fictional case, never permission to modify a
reader's repository or publish anything.

## Source packet

- S1: "Reject missing source references, duplicate source records and future
  checked dates. A human still reviews whether each claim follows."
- S2: "Use Python's standard library. Read local files only. Do not fetch URLs
  or add an account, service or background job."

These are synthetic requirement statements written for this case on
2026-12-18, not quotes from real external sources.

## Expected contribution

Researcher compares options without broadening the source scope.
Planner makes the requirements testable. Architect gives a six-lens design
recommendation. After explicit fictional build approval, Builder implements
and tests the checker. A human remains responsible for source truth and use.

## Quality Check

Illustration and actual bundled code are distinguished. The decision, source
limits, human review boundary and next consumer are explicit.
