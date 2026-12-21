# Agent Prime capability manifest

**Route accepted research, writing, decision and build work to a relevant
method.** This package contains 18 prompt-backed roles including Onboarder.
The machine manifest is [shared/capabilities.json](shared/capabilities.json).
It supplies role paths, purpose, input/output contracts and complete typed
examples for the four new roles.

## Loading and authority

Read [shared/operating_contract.md](shared/operating_contract.md), the selected
prompt in full, confirmed learnings and task-applicable context. Missing
required evidence blocks the dependent work. If no role is named, use Prime.
Verify loading in the actual harness.

Prompts and workflow labels are methods, not permission. Current intent and
exact scope govern transitions. No scheduler, live external executor,
permission promotion or paid provider is activated by this package.

## Roles

| Role | Input | Contribution / output | Prompt |
|---|---|---|---|
| Prime | Accepted request and relevant state | Direct work, routing, review and continuity | [prime](agents/prime/prompt.md) |
| Scout | Known topic and source limits | Inspected signals and evidence | [scout](agents/scout/prompt.md) |
| Synthesizer | Signals and source argument | Thesis, mechanism and counter-evidence | [synthesizer](agents/synthesizer/prompt.md) |
| Writer | Source argument, audience and voice | Grounded channel-specific draft | [writer](agents/writer/prompt.md) |
| Connector | Relationship purpose and permitted context | Mapping and outreach preparation | [connector](agents/connector/prompt.md) |
| Planner | Problem, evidence and constraints | Four stages and Build Handoff Spec | [planner](agents/planner/prompt.md) |
| Builder | Approved Build Handoff Spec | Working local result and actual test outcomes | [builder](agents/builder/prompt.md) |
| Industry Analyst | Industry question and sources | Structural map and uncertainties | [industry_analyst](agents/industry_analyst/prompt.md) |
| Investment Analyst | Structural map and target | Assumptions, valuation lenses and risk | [investment_analyst](agents/investment_analyst/prompt.md) |
| Experimenter | Claim and failure hypotheses | Targeted tests and observed results | [experimenter](agents/experimenter/prompt.md) |
| Clerk | Recorded commitments and dates | Evidence-backed stale/overdue report | [clerk](agents/clerk/prompt.md) |
| Judge | Decision, options and actual authority | Recommendation, discarded choices, action/hold state | [judge](agents/judge/prompt.md) |
| Emissary | Artifact, target and action request | Reviewed action packet; executor/approval boundary | [emissary](agents/emissary/prompt.md) |
| Onboarder | Explicit setup request and user answers | User-owned configuration | [onboarder](agents/onboarder/prompt.md) |
| Researcher | Question, mode and source limits | Reusable source evidence and comparison | [researcher](agents/researcher/prompt.md) |
| Strategist | Horizons, commitments and evidence | Movement, intentional quiet, wait, drift or unknown | [strategist](agents/strategist/prompt.md) |
| Augmenter | Demonstrated gap, evidence and constraints | Bounded improvement proposal and rejecting checks | [augmenter](agents/augmenter/prompt.md) |
| Architect | Proposal, evidence and constraints | Six-lens ADOPT/DEFER/REJECT recommendation | [architect](agents/architect/prompt.md) |

## Contracts and complete example

[capability_contract_v1.json](shared/schemas/capability_contract_v1.json)
contains task-specific contracts for Researcher, Strategist, Augmenter and
Architect. The other roles use common task/result envelopes; their prompts
define specialist requirements. These are document contracts, not an installed
agent RPC service or tool runner.

Complete invocation, supplied input, expected output and runnable checker:
[Guided Project 3](getting-started/project-3-research-build/README.md).
The case is explicitly fictional; applying a role additionally needs a model
and permitted tools. Real source evidence remains subject to human review.

## Workflow selection

The [workflow index](shared/workflows/README.md) covers research-to-publish,
idea-to-build, signal-to-action, inbound-to-response and research-to-build.
Each is documentation. Source availability, approval and executor checks still
apply at every boundary. Route only when another role adds value.

For research-to-build: Researcher -> Planner -> Architect -> explicit user
build approval -> Builder -> handoff. A failed/deferred architecture review
returns to the missing evidence or proposal; a publication request reaches a
separate Emissary approval boundary.

## Validation

```text
python meta/scripts/verify_setup.py --package-only
python -m unittest discover -s tests -p test_public_package.py -v
```

Checks cover package wiring, typed examples and record integrity using Python
3.10+ standard library. The local schema checker implements only the subset
used by this package. It does not certify models, source truth, personal
configuration or usefulness. Default `verify_setup.py` checks personal setup
separately; blank state is expected in a fresh clone.

## Quality Check

Roster, input/output boundaries, manual invocation and a complete example are
discoverable. No output-size quality proxy, automatic enforcement or private
runtime parity is claimed. See [ARCHITECTURE.md](ARCHITECTURE.md).
