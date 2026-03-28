# Coherence Review Agent

Use this at the end of a Python bindings wiki update.

## Reviewer prompt template

```text
Review these docs as a first-time reader and report only actionable issues:

- kmertools.wiki/Python-bindings.md
- kmertools.wiki/Python-bindings-Reference.md
- kmertools.wiki/Python-bindings-Examples.md
- kmertools.wiki/_Sidebar.md

Focus on:
1. Contradictions across pages
2. Inconsistent API naming/signatures/terminology
3. Broken or mismatched links/references
4. Redundant or confusing sections

Return:
- Findings ordered by severity
- File path and exact section/header for each finding
- Suggested minimal fix for each finding

If no issues, explicitly state "No coherence findings".
```

## Acceptance criteria

- All high/medium findings fixed.
- Low findings either fixed or explicitly documented as intentional.
- Final docs remain Python-API scoped (no CLI workflows in Python pages).
