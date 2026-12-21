#!/usr/bin/env python3
"""Check public package wiring and typed examples, not model quality or personal readiness."""

import argparse
from pathlib import Path

from validate_research import ROOT, load_json, local_file, nonempty, validate_index, validate_ledger


NEW_ROLES = {"researcher", "strategist", "augmenter", "architect"}
REQUIRED_ROLES = NEW_ROLES | {
    "prime", "scout", "synthesizer", "writer", "connector", "planner", "builder",
    "industry_analyst", "investment_analyst", "experimenter", "clerk", "judge",
    "emissary", "onboarder",
}
REQUIRED_FILES = (
    "README.md", "AGENTS.md", "ARCHITECTURE.md", "QUICKSTART.md",
    "CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md",
    "shared/learnings.md", "shared/context.md", "shared/dependency_map.md",
    "shared/workflows/research-to-build.yaml", "shared/research/README.md",
    "getting-started/project-3-research-build/README.md",
    "examples/research-to-build/request.md", "examples/research-to-build/plan.md",
    "examples/research-to-build/architecture-review.md",
    "examples/research-to-build/build-result.md",
    "meta/scripts/verify_setup.py", "meta/scripts/validate_research.py",
    "tests/test_public_package.py",
)


def check_value(value, schema, definitions, label="value", depth=0):
    """Validate the deliberately small JSON Schema subset used by this package."""
    if depth > 64 or not isinstance(schema, dict):
        raise ValueError("invalid or cyclic contract schema")
    supported = {
        "$ref", "title", "description", "type", "enum", "properties", "required",
        "additionalProperties", "minLength", "minItems", "items",
    }
    if set(schema) - supported:
        raise ValueError(f"unsupported contract keywords: {sorted(set(schema) - supported)}")
    if "$ref" in schema:
        ref = schema["$ref"]
        if not isinstance(ref, str) or not ref.startswith("#/$defs/") or ref[8:] not in definitions:
            raise ValueError(f"unresolved local contract reference: {ref}")
        return check_value(value, definitions[ref[8:]], definitions, label, depth + 1)
    errors = []
    types = {
        "object": lambda v: isinstance(v, dict),
        "array": lambda v: isinstance(v, list),
        "string": lambda v: isinstance(v, str),
        "boolean": lambda v: type(v) is bool,
    }
    kind = schema.get("type")
    if kind is not None:
        if kind not in types:
            raise ValueError(f"unsupported contract type: {kind}")
        if not types[kind](value):
            return [f"{label}: expected {kind}"]
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{label}: value is not in the allowed enum")
    if isinstance(value, str) and len(value.strip()) < schema.get("minLength", 0):
        errors.append(f"{label}: string is too short")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{label}: array is too short")
        if "items" in schema:
            for i, item in enumerate(value):
                errors.extend(check_value(item, schema["items"], definitions, f"{label}[{i}]", depth + 1))
    if isinstance(value, dict):
        properties = schema.get("properties", {})
        for field in schema.get("required", []):
            if field not in value:
                errors.append(f"{label}: missing {field}")
        if schema.get("additionalProperties") is False:
            for field in value.keys() - properties.keys():
                errors.append(f"{label}: unexpected {field}")
        for field in value.keys() & properties.keys():
            errors.extend(check_value(value[field], properties[field], definitions, f"{label}.{field}", depth + 1))
    return errors


def validate_package(root=ROOT):
    root = Path(root).resolve()
    errors = []
    for relative in REQUIRED_FILES:
        try:
            local_file(root, relative)
        except ValueError as exc:
            errors.append(f"{relative}: {exc}")
    try:
        manifest = load_json(local_file(root, "shared/capabilities.json"))
        if not isinstance(manifest, dict) or manifest.get("version") != 1:
            raise ValueError("manifest must be a version 1 object")
        local_file(root, manifest.get("operating_contract"))
        schema = load_json(local_file(root, manifest.get("schema")))
        if not isinstance(schema, dict) or not isinstance(schema.get("$defs"), dict):
            raise ValueError("schema requires a $defs object")
        definitions = schema["$defs"]
        agents = manifest.get("agents")
        if not isinstance(agents, list):
            raise ValueError("manifest agents must be an array")
        by_id = {}
        for agent in agents:
            if not isinstance(agent, dict) or not nonempty(agent.get("id")):
                errors.append("manifest contains an invalid role")
                continue
            aid = agent["id"]
            if aid in by_id:
                errors.append(f"duplicate role id: {aid}")
            by_id[aid] = agent
            if not nonempty(agent.get("purpose")):
                errors.append(f"{aid}: purpose is required")
            try:
                path = local_file(root, agent.get("prompt"))
                if path != (root / "agents" / aid / "prompt.md").resolve():
                    errors.append(f"{aid}: prompt path does not match role id")
                if "shared/operating_contract.md" not in path.read_text(encoding="utf-8-sig"):
                    errors.append(f"{aid}: prompt lacks operating contract pointer")
            except (OSError, UnicodeError, ValueError) as exc:
                errors.append(f"{aid}: {exc}")
            for field in ("input_contract", "output_contract"):
                name = agent.get(field)
                if not isinstance(name, str) or name not in definitions:
                    errors.append(f"{aid}: unresolved {field}")
        actual = {p.parent.name for p in (root / "agents").glob("*/prompt.md")}
        if set(by_id) != REQUIRED_ROLES or actual != REQUIRED_ROLES:
            errors.append("roster must cover exactly the 18 declared prompt-backed roles, including Onboarder")
        examples = manifest.get("examples")
        if not isinstance(examples, list):
            raise ValueError("manifest examples must be an array")
        covered = set()
        for i, example in enumerate(examples):
            if not isinstance(example, dict) or not isinstance(example.get("agent"), str):
                errors.append(f"examples[{i}]: agent is required")
                continue
            aid = example["agent"]
            if aid not in by_id:
                errors.append(f"examples[{i}]: unknown role {aid}")
                continue
            covered.add(aid)
            for direction in ("input", "output"):
                contract = by_id[aid].get(f"{direction}_contract")
                if contract in definitions:
                    errors.extend(check_value(example.get(direction), definitions[contract], definitions, f"{aid}.{direction}"))
        if not NEW_ROLES <= covered:
            errors.append("each new role needs a complete typed invocation example")
        errors.extend(validate_index(load_json(local_file(root, "shared/research/index.json")), root))
        ledger = load_json(local_file(root, "examples/research-to-build/research.json"))
        errors.extend(validate_ledger(ledger))
        if not isinstance(ledger, dict) or ledger.get("fixture") is not True:
            errors.append("worked research example must be explicitly synthetic")
        registry = load_json(local_file(root, "shared/registry.json"))
        config = load_json(local_file(root, "prime/config.json"))
        if not isinstance(registry, dict) or not isinstance(registry.get("items"), list):
            errors.append("registry must have an items array")
        if not isinstance(config, dict) or not isinstance(config.get("goals"), dict):
            errors.append("config must have a goals object")
    except (OSError, UnicodeError, ValueError, TypeError) as exc:
        errors.append(f"package: {exc}")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    errors = validate_package(args.root)
    for error in errors:
        print(f"FAIL: {error}")
    if not errors:
        print("PASS: public package wiring, 18 roles and typed examples.")
        print("Personal configuration, source truth, model behavior and usefulness are not assessed.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
