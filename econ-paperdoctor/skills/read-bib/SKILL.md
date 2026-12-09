---
name: read-bib
description: Verify each reference of an economics paper exists and is cited correctly (authors, year, title, venue), accounting for working-paper vs published versions.
allowed-tools: Read, WebSearch
---

Read `{paper_dir}/metadata/paper/references.json`. For each entry, search its `raw_text` (IDEAS/RePEc, NBER, SSRN, Google Scholar, DOI/Crossref, journal site) and record `pass`, `warning` or `error`. Copy each entry's `id`, `year`, `raw_text` unchanged.

Economics-specific things to catch:
- **Year mismatch between working paper and publication** (cited as 2015 WP, published 2018): `warning`, suggest citing the published version.
- Wrong journal, volume or page; wrong first-author spelling; "et al." replacing the title.
- Several versions (NBER WP, CEPR DP, SSRN) cited as if different papers.
- Stale "mimeo", "forthcoming" or "mimeo, 2019" entries that now have a DOI.
- Retracted or withdrawn papers.
- Citations in the text with no list entry, and list entries never cited (check against `full.md`).

When `warning`/`error`, set `quote` to the URL(s) found, a blank line, then the original `raw_text`, and add a one-sentence `suggest`.

Output `{paper_dir}/reports/check_bib.json`:

```json
{
  "summary": {"total": 60, "pass": 54, "warning": 4, "error": 2},
  "results": [
    {"id": "ref-001", "year": "2014", "raw_text": "[1] ...", "status": "pass"},
    {"id": "ref-005", "year": "2015", "raw_text": "[5] ...", "status": "warning", "reason": "Published in 2018 (AER 108(3))", "quote": "https://doi.org/...\n\n[5] ...", "suggest": "Cite the 2018 AER version."}
  ]
}
```

Do not invent URLs; only use what the search returned.
