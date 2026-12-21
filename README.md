# Agent Prime

**Reusable AI methods with persistent, user-owned context and work state.**

Agent Prime is a Markdown, JSON and Python starter system for research,
writing, planning and building. It includes **18 prompt-backed roles including
Onboarder**, a PM skill library, reference guardrails and five documented
workflows. You choose the work and supply a reasoning harness; this repository
does not install an autonomous service.

## Start without personal setup

```text
git clone https://github.com/avyayalaya/agent-prime.git
cd agent-prime
python meta/scripts/verify_setup.py --package-only
python meta/scripts/validate_research.py examples/research-to-build/research.json
```

Python 3.10+; these checks need no third-party packages, model account or network.
A fresh starter should pass package validation. Default `verify_setup.py`
separately checks personal configuration and correctly reports the blank
identity, empty registry and unset goals as unconfigured.

Follow [Guided Project 3: research to build](getting-started/project-3-research-build/README.md)
for a complete offline case with source records, alternatives, a four-stage
plan, architecture review and a runnable checker.
See [QUICKSTART.md](QUICKSTART.md) for personal setup and existing trial options.

## What the roles contribute

| Need | Roles |
|---|---|
| Coordinate or configure | Prime, Onboarder |
| Find evidence and develop an argument | Scout, **Researcher**, Synthesizer |
| Write and prepare distribution | Writer, Connector, Emissary |
| Plan, build and test | Planner, Builder, Experimenter |
| Analyze a domain | Industry Analyst, Investment Analyst |
| Review decisions and commitments | Judge, Clerk, **Strategist** |
| Improve system capability and structure | **Augmenter**, **Architect** |

The four new roles preserve the useful public methods:
Researcher investigates questions and build alternatives; Strategist reviews
accepted commitments across explicit horizons; Augmenter diagnoses demonstrated
capability gaps; Architect assesses structural proposals across six lenses.
They require no private histories, personal feeds or background integrations.

The count includes all prompt-backed roles. Earlier versions counted 13
specialists and listed Onboarder separately, so the baseline was 14 roles.
Use only the roles that help the task; a simple request can stay with Prime.
See [AGENTS.md](AGENTS.md) for routing and
[shared/capabilities.json](shared/capabilities.json) for machine discovery.

## A complete first workflow

```text
Accepted question
  -> Researcher: inspect supplied evidence and compare alternatives
  -> Planner: requirements, research, architecture, critique and handoff
  -> Architect: six-lens recommendation
  -> User: approve an exact local build scope, or stop
  -> Builder: implement and test
  -> Prime: useful result and actual next step, or closed state
```

The [worked example](examples/research-to-build/request.md) uses explicitly
fictional offline evidence. The included checker is real code; its commands
and success/failure cases are reproducible. The role outputs are authored
teaching examples, not a claim that independent agents executed the case.
Publishing, scheduling and account access remain separate decisions.

## How it works

| Component | Purpose |
|---|---|
| [Operating contract](shared/operating_contract.md) | Task scope, source limits, authority, quality and continuity |
| `agents/*/prompt.md` | Sequential specialist methods and output expectations |
| `shared/context.md`, `shared/learnings.md` | User-supplied context and confirmed guidance |
| `shared/registry.json`, `prime/dispatch.md` | Accepted work and handoffs |
| [Research index](shared/research/README.md) | Reuse saved summaries and source evidence |
| [Skills index](shared/toolkits/skills/README.md) | PM/domain methods and applicability |
| [Workflow index](shared/workflows/README.md) | Documentation of possible routes, not an execution engine |

Read the selected prompt, operating contract and applicable context in your
harness. Conventional entrypoints are `CLAUDE.md`, `GEMINI.md` and
`.github/copilot-instructions.md`. Verify actual loading; a filename cannot
guarantee instruction injection, enforcement or equal behavior across models.
See [ARCHITECTURE.md](ARCHITECTURE.md) for boundaries and extensions.

## Validation and limits

```text
python -m unittest discover -s tests -p test_public_package.py -v
python meta/scripts/validate_public_package.py
python meta/scripts/validate_research.py shared/research/index.json --index
```

Package checks cover role wiring, typed examples, starter-state shape and local
research records. The four new roles have task-specific input/output schemas;
retained roles use common envelopes plus their specialist prompt methods.
The bundled schema checker supports only the keywords used in these contracts.

These checks do not prove source truth, prompt compliance, model quality or
actual-use value. No external executor, credentials, paid API, scheduler or
automatic permission promotion is installed. Emissary prepares reviewed action
packets; external execution needs a separately configured executor and authority.
[Agent Council](https://github.com/Avyayalaya/agent-council) is a separate
quality-review project, not bundled runtime; installations can require its
review before publishing. A quality verdict grants no action permission.

## Other examples

[AI robotics industry](examples/ai-robotics-industry/),
[product strategy](examples/product-strategy-figma/) and
[PM team performance](examples/pm-team-performance/) retain earlier pipeline
artifacts. They illustrate methods and handoffs. Their length, framework counts
and historical comparisons are not evidence of this release's effectiveness.
No new comparative benchmark or user-benefit claim is made here.

## Quality Check

The first-use path includes commands, complete inputs, handoffs and expected
failures. Personal configuration, package validity, authored examples and
observed usefulness are distinguished. Human judgment remains necessary for
evidence, decisions and external publication.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep changes focused, preserve privacy
and test actual behavior. MIT; see [LICENSE](LICENSE).
