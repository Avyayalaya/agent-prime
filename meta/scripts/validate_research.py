#!/usr/bin/env python3
"""Offline research-record and index checks. No fact checking or network access."""

import argparse
from datetime import date
import json
from pathlib import Path, PureWindowsPath
from urllib.parse import urlsplit, urlunsplit


ROOT = Path(__file__).resolve().parents[2]


def load_json(path):
    with Path(path).open(encoding="utf-8-sig") as stream:
        return json.load(stream)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def check_date(value, label, today, errors):
    try:
        if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value:
            raise ValueError
        if date.fromisoformat(value) > today:
            errors.append(f"{label}: checked date is in the future")
    except (TypeError, ValueError):
        errors.append(f"{label}: expected an ISO YYYY-MM-DD date")


def local_file(root, value):
    """Resolve repository-relative files without allowing traversal or symlink escapes."""
    if not nonempty(value):
        raise ValueError("expected a nonempty repository-relative path")
    windows = PureWindowsPath(value)
    if windows.drive or windows.root or Path(value).is_absolute():
        raise ValueError("absolute paths are not allowed")
    parts = value.replace("\\", "/").split("/")
    if ".." in parts:
        raise ValueError("parent traversal is not allowed")
    root = Path(root).resolve()
    path = root.joinpath(*parts).resolve()
    if not path.is_relative_to(root):
        raise ValueError("path escapes the repository")
    if not path.is_file():
        raise ValueError("file does not exist")
    return path


def validate_ledger(data, today=None):
    today = today or date.today()
    errors = []
    if not isinstance(data, dict):
        return ["ledger: expected an object"]
    if type(data.get("version")) is not int or data["version"] != 1:
        errors.append("ledger: version must be 1")
    if not nonempty(data.get("topic")):
        errors.append("ledger: topic is required")
    fixture = data.get("fixture")
    if type(fixture) is not bool:
        errors.append("ledger: fixture must be a boolean")
    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append("ledger: at least one source is required")
        sources = []
    ids, urls = set(), set()
    for i, source in enumerate(sources):
        label = f"sources[{i}]"
        if not isinstance(source, dict):
            errors.append(f"{label}: expected an object")
            continue
        for field in ("id", "url", "key_details", "quoted_evidence"):
            if not nonempty(source.get(field)):
                errors.append(f"{label}: {field} is required")
        sid = source.get("id")
        if nonempty(sid):
            if sid in ids:
                errors.append(f"{label}: duplicate source id {sid}")
            ids.add(sid)
        url = source.get("url")
        if nonempty(url):
            try:
                parsed = urlsplit(url)
                expected = "synthetic" if fixture is True else "public"
                if source.get("source_type") != expected:
                    errors.append(f"{label}: source_type must be {expected}")
                allowed = ("fixture",) if fixture is True else ("http", "https")
                if parsed.scheme not in allowed or not parsed.netloc or any(c.isspace() for c in url):
                    errors.append(f"{label}: invalid URL for this ledger type")
                if parsed.username is not None or parsed.password is not None:
                    errors.append(f"{label}: credentials are not allowed in URLs")
                canonical = urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), parsed.path, parsed.query, ""))
                if canonical in urls:
                    errors.append(f"{label}: duplicate source URL")
                urls.add(canonical)
            except ValueError:
                errors.append(f"{label}: malformed URL")
        check_date(source.get("checked_on"), label, today, errors)
    claims = data.get("claims")
    if not isinstance(claims, list) or not claims:
        errors.append("ledger: at least one claim is required")
        claims = []
    claim_ids = set()
    for i, claim in enumerate(claims):
        label = f"claims[{i}]"
        if not isinstance(claim, dict):
            errors.append(f"{label}: expected an object")
            continue
        cid = claim.get("id")
        if not nonempty(cid) or not nonempty(claim.get("text")):
            errors.append(f"{label}: id and text are required")
        elif cid in claim_ids:
            errors.append(f"{label}: duplicate claim id {cid}")
        if nonempty(cid):
            claim_ids.add(cid)
        refs = claim.get("source_ids")
        if not isinstance(refs, list) or not refs:
            errors.append(f"{label}: nonempty source_ids are required")
        else:
            for ref in refs:
                if not nonempty(ref) or ref not in ids:
                    errors.append(f"{label}: unknown source reference {ref!r}")
        allowed = ("illustrative",) if fixture is True else ("observed", "reported", "inferred")
        if claim.get("certainty") not in allowed:
            errors.append(f"{label}: certainty must be one of {allowed}")
    return errors


def validate_index(data, root=ROOT, today=None):
    today = today or date.today()
    if not isinstance(data, dict):
        return ["index: expected an object"]
    errors = []
    if type(data.get("version")) is not int or data["version"] != 1:
        errors.append("index: version must be 1")
    entries = data.get("entries")
    if not isinstance(entries, list):
        return errors + ["index: entries must be an array"]
    ids, paths = set(), set()
    for i, entry in enumerate(entries):
        label = f"entries[{i}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: expected an object")
            continue
        for field in ("id", "topic"):
            if not nonempty(entry.get(field)):
                errors.append(f"{label}: {field} is required")
        eid = entry.get("id")
        if nonempty(eid):
            if eid in ids:
                errors.append(f"{label}: duplicate id {eid}")
            ids.add(eid)
        tags = entry.get("tags")
        if not isinstance(tags, list) or any(not nonempty(tag) for tag in tags):
            errors.append(f"{label}: tags must be an array of nonempty strings")
        check_date(entry.get("checked_on"), label, today, errors)
        for field in ("summary_path", "ledger_path"):
            try:
                path = local_file(root, entry.get(field))
                if path in paths:
                    errors.append(f"{label}: duplicate indexed path {field}")
                paths.add(path)
                if field == "ledger_path":
                    errors.extend(f"{label}: {error}" for error in validate_ledger(load_json(path), today))
            except (OSError, UnicodeError, ValueError) as exc:
                errors.append(f"{label}: {field}: {exc}")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--index", action="store_true", help="Validate a research index and its referenced files.")
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root for index references.")
    args = parser.parse_args(argv)
    try:
        data = load_json(args.path)
        errors = validate_index(data, args.root) if args.index else validate_ledger(data)
    except (OSError, UnicodeError, ValueError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(f"FAIL: {error}")
    if not errors:
        print("PASS: research record structure and local references; source truth is not checked.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
