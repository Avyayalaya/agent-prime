# Change Propagation Registry

> Maps which files depend on which. After modifying ANY source file, check this map and update all dependent files.

<!-- 
Format: Source → Dependent files
When you modify a Source file, update every Dependent listed.
Add new dependencies as the system grows.
-->

## Dependencies

| Source | Dependents | Notes |
|--------|-----------|-------|
| `shared/registry.json` | `prime/dashboard.md`, `projects/README.md` | Run `python meta/scripts/generate_dashboard.py` after changes |
| `shared/context.md` | All agent prompts | Voice, identity, goals flow into every agent |
| `shared/learnings.md` | All agent prompts | Hard constraints — agents read at session start |
| `shared/operating_contract.md` | All role prompts, harness entrypoints, `AGENTS.md`, `ARCHITECTURE.md` | Shared task applicability and authority; loading must be verified |
| `shared/capabilities.json` | `AGENTS.md`, `README.md`, setup/package checks, root site roster | Keep prompt paths, role count and examples aligned |
| `shared/schemas/capability_contract_v1.json` | Capability examples, package validator, tests | Typed new-role contracts; validator supports the used subset |
| `meta/scripts/validate_research.py` | Research docs, package/setup validation, tests, worked example | Read-only structural checks; no source verification |
| `shared/research/index.json` | Researcher, Scout | Empty initially; retain real source dates and storage boundaries |
| `shared/workflows/research-to-build.yaml` | Guided Project 3, worked example, workflow index | Documentation only; build and publication gates stay separate |
| `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md` | Applicable harness sessions | Each points to the same contract; verify actual loading |
| `prime/config.json` | `prime/dashboard.md` | Cadences, cycle state |
| `shared/registry.json` | Writer, Synthesizer outputs | Thesis work metadata is canonical here; source artifacts hold the argument |
