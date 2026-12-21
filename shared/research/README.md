# Reusable research

The starter [index](index.json) is empty. Add only research worth reusing,
within the user's accepted task and storage permission. No background scan,
personal portrait or automatic memory promotion is installed.

## Save and retrieve

1. Search index topics/tags before repeating substantial research.
2. Inspect the saved summary and source ledger; refresh only stale or missing
   facts that can change the decision. Keep original checked dates.
3. Save source records incrementally, as each source is inspected.
4. Save a readable summary with conclusion, contrary evidence, limits and
   open questions in the accepted project folder, then add one index entry.
5. Run the offline record checks. Passing checks prove structure and references,
   not source truth, comprehension, adoption or usefulness.

## Ledger shape

```json
{
  "version": 1,
  "topic": "Question being investigated",
  "fixture": false,
  "sources": [
    {
      "id": "S1",
      "url": "https://example.org/source",
      "source_type": "public",
      "key_details": "The inspected source's relevant details.",
      "quoted_evidence": "A short source-faithful excerpt.",
      "checked_on": "2026-12-18"
    }
  ],
  "claims": [
    {
      "id": "C1",
      "text": "The specific supported claim.",
      "source_ids": ["S1"],
      "certainty": "reported"
    }
  ]
}
```

This is a format illustration, not verified evidence about example.org.
Real records use `source_type: public` and HTTP(S) URLs.
Offline examples use `fixture: true`, `source_type: synthetic`,
`fixture://...` identifiers and `certainty: illustrative`.
Never mix synthetic evidence into a real ledger. Source access failures go in
the summary as unavailable; they cannot support a claim.
Allowed real claim labels: `observed`, `reported`, `inferred`.
An inference must explain its reasoning and limitations in the summary.

## Index entry

Each entry has `id`, `topic`, `summary_path`, `ledger_path`, `checked_on`,
and `tags` (a list of strings). Paths are repository-relative existing files;
absolute paths, symlink escapes and parent traversal are rejected.
An index can be empty, and a summary/ledger pair is indexed once.

```text
python meta/scripts/validate_research.py path/to/source-ledger.json
python meta/scripts/validate_research.py shared/research/index.json --index
```

These commands read files only. No fetching, account access or canonical-memory
write occurs. Use the complete offline example to learn the format.
