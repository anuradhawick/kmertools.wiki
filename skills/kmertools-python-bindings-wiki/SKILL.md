---
name: kmertools-python-bindings-wiki
description: Maintain kmertools wiki Python binding docs and examples by syncing them to the current pykmertools API surface. Use when users ask to add, audit, or fix Python binding documentation and examples, and when ensuring Python pages do not describe CLI-only features.
---

# kmertools Python Bindings Wiki

## When to use

Use this skill when work involves:

- `kmertools.wiki/Python-bindings.md`
- `kmertools.wiki/Python-bindings-Reference.md`
- `kmertools.wiki/Python-bindings-Examples.md`
- `kmertools.wiki/examples/python/*`
- sidebar links for Python pages in `kmertools.wiki/_Sidebar.md`

## Source of truth

Treat these as authoritative for Python API behavior:

- `kmertools/conda/src/lib.rs` (module exports)
- `kmertools/pybindings/pykmertools.pyi` (Python-visible signatures)
- `kmertools/pybindings/src/*.rs` (runtime behavior and error semantics)

Do not infer Python API behavior from CLI docs.

## Workflow

1. Inventory Python API surface.
   - Read `conda/src/lib.rs` and list exported classes/modules.
   - Read `pykmertools.pyi` for constructors, methods, and return types.
   - Confirm edge cases in `pybindings/src/*.rs` (validation and errors).
2. Audit Python wiki pages.
   - Keep pages scoped to `pykmertools` usage.
   - Remove CLI command workflows from Python pages.
   - Keep installation notes limited to package installation (`pip`/`conda`) only.
3. Update examples.
   - Keep runnable scripts under `kmertools.wiki/examples/python`.
   - Prefer direct API usage (`import pykmertools as kt`) over CLI-generated artifacts.
   - If plotting is included, require explicit x/y axis labels (and colorbar label for heatmaps/density).
4. Verify docs and examples.
   - Compile examples: `python -m compileall kmertools.wiki/examples/python`
   - Run scripts referenced by Python bindings pages.
   - Ensure linked output images/files exist.
5. Validate Python-only scope.
   - Grep Python pages for CLI leakage using commands in `references/checks.md`.
   - Fix any CLI references found in Python pages.
6. Run a final coherence-review agent pass.
   - Spawn one reviewer agent after edits are complete.
   - Give only the relevant docs paths and ask for reader-facing findings:
     - contradictions between pages
     - inconsistent naming/signatures
     - broken or mismatched links
     - duplicated or confusing sections
   - Apply fixes from valid findings, then do one final quick read.
   - Use the prompt template in `references/coherence-review.md`.

## Edit rules

- Keep wording concise and practical.
- Prefer exact signatures and concrete types over prose-only descriptions.
- Keep examples minimal and reproducible from repository root.
- Update `_Sidebar.md` when adding/removing Python binding child pages.

## Completion checklist

- API docs match current exports in `conda/src/lib.rs` and `pybindings`.
- Python examples run successfully or failures are documented.
- Python pages contain no CLI workflows.
- Markdown links and image embeds resolve.
- Coherence-review agent pass completed and findings addressed.
