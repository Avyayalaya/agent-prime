# Agent Prime quickstart

**Try a complete offline workflow first; configure personal context when
you want to use the methods for your own work.**

## 1. Clone and check the package

```text
git clone https://github.com/avyayalaya/agent-prime.git
cd agent-prime
python meta/scripts/verify_setup.py --package-only
```

Requires Python 3.10+. Expected: exit 0 and a package PASS.
No dependency install, model account, credentials or background job is needed.
This confirms wiring and example structure, not model behavior.

## 2. Run the research-to-build example

```text
python meta/scripts/validate_research.py examples/research-to-build/research.json
python meta/scripts/validate_research.py shared/research/index.json --index
python -m unittest discover -s tests -p test_public_package.py -v
```

Follow [Guided Project 3](getting-started/project-3-research-build/README.md)
for the request, supplied evidence, alternatives, four-stage plan,
six-lens review and working checker. All case evidence is fictional.
The code tests are real; passing them does not fact-check research.

Earlier guides remain available:
[Research & Publish](getting-started/project-1-research-publish/) and
[Plan & Build](getting-started/project-2-plan-build/).

## 3. Load the method in your harness

Conventional entrypoints:

| Host | Entrypoint |
|---|---|
| GitHub Copilot | `.github/copilot-instructions.md` |
| Claude Code | `CLAUDE.md` |
| Gemini | `GEMINI.md` |
| Another reasoning harness | Explicitly supply the operating contract and selected role |

Discovery depends on your host's settings/version/policy. Verify the shared
contract, selected prompt and required evidence were actually read.
`@researcher` is a conversational role shorthand, not a bundled CLI command.
An explicit invocation works without assuming automatic role discovery:

```text
Read shared/operating_contract.md, shared/learnings.md and
agents/researcher/prompt.md. Investigate [question] using only
[permitted sources]. Compare approaches and state uncertainty.
Prepare the recommendation; stop before building or publishing.
```

See [AGENTS.md](AGENTS.md) for all 18 prompt-backed roles including Onboarder.
Typed new-role input/output examples are in
[shared/capabilities.json](shared/capabilities.json).

## 4. Configure your own context when ready

Ask your harness to read the Onboarder prompt and preview which files setup
would change before you approve writing personal information.
Choose a private location for personal state.
The blank templates are intentionally neutral.

If configuring manually:
- Fill relevant identity, goals, voice and constraints in `shared/context.md`.
- Add only accepted work to `shared/registry.json` under `items`.
- Map your own goals in `prime/config.json` under `goals`.
- Add actual authorized handoffs to `prime/dispatch.md`; a closed state is valid.

Then run:

```text
python meta/scripts/verify_setup.py
```

Default mode separately checks personal configuration. On an untouched clone,
the neutral context, empty registry and unset goals correctly fail these
personal checks even though `--package-only` passes.
Configuration checks are heuristics, not proof that the personal model is right.

Existing first-run options are available with:

```text
python meta/scripts/first_run.py
```

Preview is a static product-shell demonstration. Quick trial copies a
fictional startup-founder configuration; it is not your personal context.
Use a disposable/private copy for trials and inspect changes before keeping
or publishing them. Onboard mode guides setup through your own AI harness.

## 5. Work within the accepted scope

Use the current request, relevant confirmed guidance and required evidence.
Record real work state and regenerate views only when appropriate:

```text
python meta/scripts/generate_dashboard.py
python meta/scripts/integrity_check.py
```

These are explicit local operations, not a required ritual for every question.
Researcher checks saved research before repeating it and records inspected
sources incrementally. Strategist can preserve intentional quiet; Augmenter
proposes repairs to demonstrated gaps; Architect reviews structural choices.
No role must be invoked solely to keep it busy.

No external executor, account integration or recurrence is installed.
Publication and other external writes require their own exact approval and
available integration, or a manual handoff to the user.

## Quality Check

First-use checks need no personal setup. Commands, expected states, loading
requirements and failure boundaries are explicit. The offline example,
personal configuration and actual-use benefit are distinct.
