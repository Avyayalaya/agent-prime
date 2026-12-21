# Illustrative four-stage plan: research-record checker

This is a fictional worked handoff. Its requirements come only from S1/S2 in
[research.json](research.json). It is not evidence that multiple agents ran.

## Stage 1 - Excavation

The problem is avoidable record errors, especially dangling source references,
duplicates and impossible checked dates. A successful checker reads a local
ledger, explains malformed records, returns nonzero on failure and never
claims source truth. Humans still judge support, relevance and missing evidence.

Out of scope: fetching, truth scoring, accounts, collection services and
recurring operation. Read-only validation needs no personal identity setup.

## Stage 2 - Research and alternatives

The saved research index starts empty. S1 and S2 are supplied requirements,
not independent claims about an external tool market.

| Option | Contribution | Limitation | Decision |
|---|---|---|---|
| Manual checklist | Handles meaning and context | Easy to miss repeatable reference/date errors | Retain human truth review; automate record checks |
| Third-party schema library | Can validate data shape | An added dependency violates S2; semantic date/reference checks still need design | Exclude for this constrained case |
| Small stdlib checker | Tests shape, local references and dates offline | Narrow scope; maintenance and tests required | Select for S1/S2 |

No external prior-art search was authorized or performed. This comparison
supports a local decision under S2, not superiority over existing products.

## Stage 3 - Architecture

`meta/scripts/validate_research.py` owns record validation. It accepts a ledger
or, with `--index`, an index referencing a saved summary and ledger.
Shared research storage docs define fields; package/setup checks call the same
functions rather than duplicate record logic.

Input -> parse JSON -> validate record shape -> check IDs/URLs/dates ->
check claim references -> report errors/exit 1, or scoped PASS/exit 0.
Missing or malformed files reach a readable failure. A source access problem
cannot be repaired by inventing a source. No network branch exists.

## Stage 4 - Critique

Risk: a green check could be mistaken for verified research.
Repair: PASS text and documentation name structural limits; no truth score.
Risk: index paths could accidentally read outside the accepted root.
Repair: reject absolute paths, parent traversal and symlink escapes.
Risk: fictional evidence could leak into real research.
Repair: fixture/source-type/claim-certainty boundaries are checked.

## Build Handoff Spec

Deliver the standard-library checker, research storage documentation,
empty starter index and focused regression tests in `tests/test_public_package.py`.
Portability design: Python 3.10+ and local files; actual host execution must be
tested. No runtime is installed by the plan.

Acceptance:
- Valid supplied ledger and empty index pass.
- Malformed/missing files, unknown references, duplicates, invalid/future dates
  and synthetic/real mixing fail with a readable message and nonzero CLI exit.
- Valid indexed files resolve within the root; escape attempts fail.
- Checks do not fetch URLs or mutate input/user-state files.

Rollback: remove the checker integration and its example/docs/tests together;
the original research content remains unchanged. This is a rollback proposal,
not permission to delete files.

## Approval boundary

Illustrative Architect ADOPT comes next. In the fictional case, the operator
then says: "Approved: implement and test the listed local checker and docs.
No external action." This statement is a teaching fixture, not the current
reader's instruction. A real user must approve their own exact build scope.

## Publish and distribution

For this case the accepted audience is a local reader of Guided Project 3.
Provide commands, expected outcomes and error cases beside the code.
No public launch, PR, message, schedule or promotion is authorized by the case.
First-use value would require observing a real user catch a meaningful error;
that outcome is unknown.

## Discoverability and Quality Check

The machine manifest routes the Researcher and Architect examples; the guided
project gives a complete request-to-result trace. Acceptance checks follow S1/S2,
not a checklist copied from a proposed implementation.
Self-review covered coherence, concrete evidence, failure handling and scope.
