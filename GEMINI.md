# Agent Prime - Gemini entrypoint

Read [shared/operating_contract.md](shared/operating_contract.md) as the shared
operating rules. Read the selected `agents/<role>/prompt.md` in full, confirmed
`shared/learnings.md` and the task-applicable context declared by that role.
If no role is named, use Prime. Never substitute this pointer for actual loading.

The package has **18 prompt-backed roles including Onboarder**.
Discover capabilities and typed examples in [AGENTS.md](AGENTS.md) and
[shared/capabilities.json](shared/capabilities.json).
`shared/registry.json` is the canonical work-item state.

Current intent and exact authority govern action. Confidence, schedules,
workflow labels and quality verdicts grant no permission. Hold external
writes and other separately gated transitions for approval.
Lifecycle scripts, background jobs and external executors are not activated
by reading this file. Finish with the next authorized step or an explicit
closed/parked state; do not manufacture successors.

Verify instruction discovery and file loading in the actual Gemini host.
Use its supported explicit loading mechanism if needed. No behavior parity
or runtime certification is implied by a conventional filename.
Shared behavior lives in one contract rather than duplicated rule lists.

For a read-only first check:

```text
python meta/scripts/verify_setup.py --package-only
```

See [QUICKSTART.md](QUICKSTART.md). A valid package is distinct from a
configured personal system and from demonstrated model behavior.
