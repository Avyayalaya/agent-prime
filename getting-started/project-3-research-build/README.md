# Guided Project 3: research to a reviewed local build

**Learn the handoff from evidence to a working research-record checker.**
No identity setup, account, model provider or network access is needed to run
the checks. Python 3.10+ is required. Applying a role prompt additionally needs
your own reasoning harness.

## 1. Check the package

From the repository root:

```text
python meta/scripts/verify_setup.py --package-only
```

Expected: package PASS, exit 0. Default `verify_setup.py` also checks personal
configuration; an untouched starter correctly fails those separate checks.

## 2. Follow the complete case

The case is explicitly fictional and supplied offline. These are authored
handoff examples; no independent multi-agent run is claimed.

| Step | Read | Contribution |
|---|---|---|
| Request | [request.md](../../examples/research-to-build/request.md) | Decision, source limits and success conditions |
| Researcher | [research.json](../../examples/research-to-build/research.json) and the alternatives in the plan | Source-faithful evidence and reuse/adapt/build tradeoffs |
| Planner | [plan.md](../../examples/research-to-build/plan.md) | Four stages, handoff, tests, rollback and distribution boundary |
| Architect | [architecture-review.md](../../examples/research-to-build/architecture-review.md) | Six-lens recommendation; no build permission |
| Builder | [build-result.md](../../examples/research-to-build/build-result.md) | Actual included code and reproducible commands |

For the Researcher's typed invocation and response, inspect
[capabilities.json](../../shared/capabilities.json), `examples[0]`.
Other new roles each have typed input/output examples in the same manifest.

## 3. Run success and failure checks

```text
python meta/scripts/validate_research.py examples/research-to-build/research.json
python meta/scripts/validate_research.py shared/research/index.json --index
python -m unittest discover -s tests -p test_public_package.py -v
```

Expected: both validators exit 0; the test suite passes. Read
[build-result.md](../../examples/research-to-build/build-result.md) for a
manual unknown-source failure demonstration.
These checks do not fetch URLs or judge whether sources support a conclusion.

## 4. Apply the method to your own question

Explicitly ask your harness to read the shared contract and selected role:

```text
Read shared/operating_contract.md, shared/learnings.md and
agents/researcher/prompt.md. Compare approaches for [my question].
Use only [my permitted sources]. Check the research index first.
Prepare evidence and a recommendation; stop before building.
```

Verify the files were actually loaded. Give Planner the evidence and decision,
then request Architect review for structural changes. Approve an exact local
build scope separately. Save reusable research only in the accepted location;
see [research storage](../../shared/research/README.md).

## Quality Check

The entry point, full case, runnable code and expected outcomes are linked.
Fictional evidence, authored review, execution and human benefit are distinct.
The next step for a real project depends on the user's actual decision.
