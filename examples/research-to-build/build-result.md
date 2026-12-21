# Research-record checker: runnable result

The code is bundled at `meta/scripts/validate_research.py`; its regression tests
are in `tests/test_public_package.py`. The preceding role outputs are a
fictional teaching case. They are separate from executing the included code.

Run from the repository root with Python 3.10+:

```text
python meta/scripts/validate_research.py examples/research-to-build/research.json
python meta/scripts/validate_research.py shared/research/index.json --index
python -m unittest discover -s tests -p test_public_package.py -v
```

The first two commands should print:

```text
PASS: research record structure and local references; source truth is not checked.
```

They should exit 0. Unit tests exercise malformed input, missing references,
duplicates, impossible/future dates, fixture separation, index paths and
broken package wiring. A failing check returns nonzero.

To try a visible error without changing the source fixture, use a temporary
copy outside your tracked work. Change C1's `source_ids` to `["S404"]` and run
the checker on that copy. Expected: an unknown-source failure and exit 1.
Remove that temporary copy afterward.

## Result boundaries

This checker reads JSON and local indexed files. It does not open source URLs,
evaluate support for a claim, call a model or write personal state.
The package validator also checks role wiring and the new typed examples.
Passing either checker cannot prove prompt loading, model behavior or usefulness.

The example's terminal state is a usable local checker. No further work,
promotion, scheduling or publication is implied.

## Quality Check

Commands, expected success and a meaningful failure case are supplied.
This document describes reproducible expectations rather than an invented
historical test run or real-team outcome.
