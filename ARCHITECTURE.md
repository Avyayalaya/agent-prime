# Agent Prime architecture

**The repository supplies methods and user-owned files; a reasoning harness
performs the work.** It contains 18 prompt-backed roles including Onboarder,
not 18 running services.

## Actors and boundaries

1. The user supplies intent, source limits and authority.
2. The harness loads an entrypoint, [operating contract](shared/operating_contract.md),
   selected role prompt, confirmed learnings and task-required evidence.
3. The role applies its method to that input and produces a scoped result.
4. The harness performs authorized tools/checks and records actual outcomes.
5. The user reviews consequential choices. External action reaches the separate
   Emissary permission/executor boundary.

Missing required evidence stops dependent work. A deferred/rejected design
returns to the proposal or evidence gap. Failed code tests return to repair.
Unavailable external execution yields a local packet and hold.
File presence, a passed test and an ADOPT verdict are distinct evidence.
None proves prompt application or grants action authority.

## Components and ownership

| Owner | Inputs | Transformation / output |
|---|---|---|
| Shared contract | Accepted request and current policy | Task applicability, permission and continuity boundaries |
| Selected role | Declared evidence and context | Sequential method and task-specific artifact |
| Work registry | Explicit accepted work transitions | Canonical `shared/registry.json` state |
| Generated views | Registry and configured goals | Dashboard/briefing; regeneration is an explicit local operation |
| Research storage | Inspected sources and saved conclusion | Reusable summary, source ledger and index entry |
| Package validator | Manifest, contracts, role files and fixtures | Structural errors or scoped PASS |
| Emissary | Reviewed artifact, target and authority | Action packet; external execution only with configured integration |

`shared/context.md` begins neutral, registry items and goals begin empty.
Do not fill them with an author's identity or demo state merely to pass setup.
The research index begins empty; fictional sources stay in the example folder.
Read [research storage](shared/research/README.md) for retrieval and refresh.

## Roles and composition

The human [manifest](AGENTS.md) and machine
[manifest](shared/capabilities.json) declare the same 18 role paths.
Four new roles expose specific input/output schemas; existing methods retain
their specialist bodies with common task/result envelopes.

Researcher investigates a question, prior art or bounded watch. Scout finds
signals within an established topic. Synthesizer develops the argument.
Strategist reviews accepted horizons; Augmenter diagnoses demonstrated gaps;
Architect independently evaluates a proposal's six structural lenses.
These role distinctions do not assert independently executed review when one
assistant applies multiple methods.

Use the [research-to-build workflow](shared/workflows/research-to-build.yaml):
question -> inspected evidence -> four-stage plan -> six-lens recommendation ->
explicit build approval -> implementation/tests -> handoff or closed state.
The [complete case](getting-started/project-3-research-build/README.md) gives
supplied fictional evidence and an actually runnable local checker.
Its lens review is an authored illustration, not a historical agent run.

Workflows are documentation, not executable engines. A trigger, `auto` label
or successor does not activate a duty. Quiet time and legitimate waits remain
valid outcomes; no generic artifact quota or goal-velocity score is installed.

## Scripts and checks

| Script | Meaning |
|---|---|
| `verify_setup.py --package-only` | Package structure, roles, contracts and example records |
| `verify_setup.py` | Package checks plus personal configuration heuristics |
| `validate_public_package.py` | Direct package wiring check |
| `validate_research.py` | Offline record/index shape, dates, duplicates and references |
| `generate_dashboard.py`, `generate_briefing.py` | Local generated views; inspect their mutation behavior before use |
| `integrity_check.py` | Existing registry/path/staleness diagnostics |

New checks use Python 3.10+ standard library and read local files only.
The schema checker intentionally implements the keywords used by the bundled
contracts, rejecting unsupported keywords when encountered. It is not a
general JSON Schema implementation. Third-party consumers can use the published
JSON schemas with their own validator.
Code tests cannot verify source truth, comprehension or real-world value.
Personal setup is heuristic, not a completeness or correctness certification.

## Host and integration boundary

`CLAUDE.md`, `GEMINI.md` and `.github/copilot-instructions.md` point to the same
contract. Discovery depends on the active host, version, settings and policy.
Verify loaded files explicitly; no cross-model behavior parity is guaranteed.
Markdown/JSON methods are portable in design. Provider-backed advanced scripts
may need separate dependencies/configuration; none is started by the new path.

The package bundles no live external executor, scheduler, account integration
or automatic tier promotion. Reference guardrails describe checks and remain
subject to the operating contract's exact authority requirement.
Optional [Agent Council](https://github.com/Avyayalaya/agent-council) is a
separate project; an installation can require it externally without making
emitting roles depend on it. Quality approval and publication permission differ.

## Extending the package

Before adding a capability, inspect existing methods and relevant saved
research. Propose the smallest bounded change; preserve material tradeoffs.
Use Planner for nontrivial builds and Architect for structural review.
Update prompt, manifest/contracts, docs, dependency map and focused tests
together. Include a complete invocation and failure/hold outcome.
Keep confirmed guidance separate from agent-observed proposals.

## Quality Check

Inputs, actors, transformations, state ownership and stop/repair paths are
explicit. The complete fictional case supplies the concrete mechanism.
Configuration, observed execution, structural checks and actual benefit remain
separate; no comparative effectiveness or autonomous-runtime claim is made.
