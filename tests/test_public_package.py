"""Focused tests for the public refresh's new record and package behavior."""

import copy
from datetime import date
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "meta" / "scripts"))

from validate_public_package import REQUIRED_FILES, check_value, validate_package
from validate_research import load_json, validate_index, validate_ledger


TODAY = date(2026, 12, 18)


class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.ledger = load_json(ROOT / "examples" / "research-to-build" / "research.json")

    def test_fixture_and_real_ledger(self):
        self.assertEqual(validate_ledger(self.ledger, TODAY), [])
        self.ledger["fixture"] = False
        for i, source in enumerate(self.ledger["sources"]):
            source.update(url=f"https://example.org/{i}", source_type="public")
        for claim in self.ledger["claims"]:
            claim["certainty"] = "reported"
        self.assertEqual(validate_ledger(self.ledger, TODAY), [])

    def test_rejects_bad_shapes_without_crashing(self):
        cases = [None, [], {}, {"version": True, "sources": [None], "claims": [None]}]
        for data in cases:
            with self.subTest(data=data):
                self.assertTrue(validate_ledger(data, TODAY))
        for field in ("sources", "claims"):
            for value in (None, {}, "invalid", []):
                data = copy.deepcopy(self.ledger)
                data[field] = value
                with self.subTest(field=field, value=value):
                    self.assertTrue(validate_ledger(data, TODAY))

    def test_missing_and_unknown_source_references(self):
        for refs in (None, [], ["S404"], [{}]):
            data = copy.deepcopy(self.ledger)
            data["claims"][0]["source_ids"] = refs
            with self.subTest(refs=refs):
                self.assertTrue(validate_ledger(data, TODAY))

    def test_duplicate_ids_urls_and_claims(self):
        for field in ("id", "url"):
            data = copy.deepcopy(self.ledger)
            data["sources"][1][field] = data["sources"][0][field]
            with self.subTest(field=field):
                self.assertTrue(validate_ledger(data, TODAY))
        self.ledger["claims"].append(copy.deepcopy(self.ledger["claims"][0]))
        self.assertTrue(validate_ledger(self.ledger, TODAY))

    def test_dates_and_empty_evidence(self):
        for value in ("2026-12-19", "2026-02-30", "20261218", None, [], "yesterday"):
            data = copy.deepcopy(self.ledger)
            data["sources"][0]["checked_on"] = value
            with self.subTest(date=value):
                self.assertTrue(validate_ledger(data, TODAY))
        self.ledger["sources"][0]["quoted_evidence"] = " "
        self.assertTrue(validate_ledger(self.ledger, TODAY))

    def test_fixture_mixing_and_unsafe_urls(self):
        for patch in (
            {"url": "https://example.org", "source_type": "public"},
            {"url": "fixture://user:password@requirements/a"},
            {"url": "fixture://[broken"},
            {"url": "fixture://requirements/white space"},
        ):
            data = copy.deepcopy(self.ledger)
            data["sources"][0].update(patch)
            with self.subTest(patch=patch):
                self.assertTrue(validate_ledger(data, TODAY))
        self.ledger["fixture"] = False
        self.assertTrue(validate_ledger(self.ledger, TODAY))

    def test_index_resolution_and_reference_errors(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "summary.md").write_text("Illustrative summary", encoding="utf-8")
            (root / "ledger.json").write_text(json.dumps(self.ledger), encoding="utf-8")
            entry = {
                "id": "R1", "topic": "Fixture", "summary_path": "summary.md",
                "ledger_path": "ledger.json", "checked_on": "2026-12-18", "tags": ["test"],
            }
            index = {"version": 1, "entries": [entry]}
            self.assertEqual(validate_index(index, root, TODAY), [])
            for path in ("../summary.md", "..\\summary.md", "C:\\outside.md", "/outside.md", "missing.md"):
                data = copy.deepcopy(index)
                data["entries"][0]["summary_path"] = path
                with self.subTest(path=path):
                    self.assertTrue(validate_index(data, root, TODAY))
            index["entries"].append(copy.deepcopy(entry))
            self.assertTrue(validate_index(index, root, TODAY))
            index["entries"] = [dict(entry, ledger_path="summary.md")]
            self.assertTrue(validate_index(index, root, TODAY))

    def test_cli_malformed_and_missing_files_are_readable_failures(self):
        script = ROOT / "meta" / "scripts" / "validate_research.py"
        with tempfile.TemporaryDirectory() as folder:
            malformed = Path(folder) / "malformed.json"
            malformed.write_text("{", encoding="utf-8")
            for path in (malformed, Path(folder) / "missing.json"):
                result = subprocess.run([sys.executable, "-B", str(script), str(path)], capture_output=True, text=True)
                self.assertEqual(result.returncode, 1)
                self.assertIn("FAIL:", result.stdout)
                self.assertNotIn("Traceback", result.stderr)


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        files = set(REQUIRED_FILES) | {
            "shared/operating_contract.md", "shared/capabilities.json",
            "shared/schemas/capability_contract_v1.json", "shared/research/index.json",
            "examples/research-to-build/research.json", "shared/registry.json", "prime/config.json",
        }
        files.update(path.relative_to(ROOT).as_posix() for path in (ROOT / "agents").glob("*/prompt.md"))
        for relative in files:
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / relative, target)

    def change_manifest(self, change):
        path = self.root / "shared" / "capabilities.json"
        manifest = load_json(path)
        change(manifest)
        path.write_text(json.dumps(manifest), encoding="utf-8")

    def test_clean_template_package_passes_without_mutation(self):
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(validate_package(self.root), [])
        after = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(before, after)

    def test_missing_role_and_broken_contract_fail(self):
        (self.root / "agents" / "researcher" / "prompt.md").unlink()
        self.assertTrue(validate_package(self.root))
        self.change_manifest(lambda m: m["agents"][-1].update(input_contract="missing_contract"))
        self.assertTrue(validate_package(self.root))

    def test_duplicate_role_and_escaping_prompt_fail(self):
        self.change_manifest(lambda m: m["agents"].append(copy.deepcopy(m["agents"][0])))
        self.assertTrue(validate_package(self.root))
        self.change_manifest(lambda m: m["agents"][0].update(prompt="../outside.md"))
        self.assertTrue(validate_package(self.root))

    def test_incomplete_typed_example_fails(self):
        self.change_manifest(lambda m: m["examples"][0]["output"].pop("uncertainties"))
        self.assertTrue(validate_package(self.root))

    def test_architect_needs_all_six_typed_lenses(self):
        self.change_manifest(lambda m: m["examples"][-1]["output"]["lenses"].pop("prior_art"))
        self.assertTrue(validate_package(self.root))

    def test_schema_subset_fails_closed(self):
        with self.assertRaises(ValueError):
            check_value("anything", {"pattern": "^a"}, {})
        with self.assertRaises(ValueError):
            check_value({}, {"$ref": "#/$defs/missing"}, {})

    def test_bad_json_and_invalid_template_shapes_fail(self):
        path = self.root / "shared" / "registry.json"
        for value in ("{", "null", '{"items":{}}'):
            path.write_text(value, encoding="utf-8")
            with self.subTest(value=value):
                self.assertTrue(validate_package(self.root))

    def test_setup_separates_package_from_personal_configuration(self):
        script = ROOT / "meta" / "scripts" / "verify_setup.py"
        package = subprocess.run(
            [sys.executable, "-B", str(script), "--root", str(self.root), "--package-only"],
            capture_output=True, text=True,
        )
        self.assertEqual(package.returncode, 0, package.stdout + package.stderr)
        self.assertIn("Personal configuration", package.stdout)
        personal = subprocess.run(
            [sys.executable, "-B", str(script), "--root", str(self.root)],
            capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(personal.returncode, 1)
        self.assertIn("neutral template", personal.stdout)
        self.assertNotIn("Traceback", personal.stderr)


if __name__ == "__main__":
    unittest.main()
