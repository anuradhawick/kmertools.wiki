# Checks

## API inventory reads

```bash
sed -n '1,260p' kmertools/conda/src/lib.rs
sed -n '1,320p' kmertools/pybindings/pykmertools.pyi
sed -n '1,320p' kmertools/pybindings/src/kmer.rs
sed -n '1,320p' kmertools/pybindings/src/min.rs
sed -n '1,360p' kmertools/pybindings/src/oligo.rs
sed -n '1,320p' kmertools/pybindings/src/cgr.rs
```

## Python docs pages

```bash
sed -n '1,260p' kmertools.wiki/Python-bindings.md
sed -n '1,360p' kmertools.wiki/Python-bindings-Reference.md
sed -n '1,420p' kmertools.wiki/Python-bindings-Examples.md
sed -n '1,200p' kmertools.wiki/_Sidebar.md
```

## CLI leakage detection in Python docs

```bash
rg -n "kmertools cov|kmertools comp|kmertools ctr|kmertools min|kmertools --help|coverage histogram|kmer_cov" \
  kmertools.wiki/Python-bindings.md \
  kmertools.wiki/Python-bindings-Reference.md \
  kmertools.wiki/Python-bindings-Examples.md
```

## Example verification

```bash
python -m compileall kmertools.wiki/examples/python
```

## Coherence review prep

```bash
sed -n '1,260p' kmertools.wiki/Python-bindings.md
sed -n '1,360p' kmertools.wiki/Python-bindings-Reference.md
sed -n '1,420p' kmertools.wiki/Python-bindings-Examples.md
```

Reviewer prompt template:

- `kmertools.wiki/skills/kmertools-python-bindings-wiki/references/coherence-review.md`
