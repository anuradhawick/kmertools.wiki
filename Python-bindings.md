# Kmertools Python Bindings

## Overview

When you install `kmertools` from BioConda or PyPI now python bindings are available in the installed python environment. The package name inside python is `pykmertools` and you can use it as follows.

```python
>>> import pykmertools as kt
>>> print(kt.__doc__)
Pykmertools: kmertools python wrapper
Modules:
    OligoComputer      - computing oligonucleotide frequency vectors
                         from DNA sequences
    CgrComputer        - computing chaos game representations
                          for DNA sequences
    KmerGenerator      - an iterator object to generate k-mers
                         as (forward, reverse) numeric kmer tuples
    MinimiserGenerator - an iterator object to iterate minimisers
                         as (kmer, start, end) numeric minimiser tuples
    utils              - utility functions
```

## Notes

You can use utility functions as follows.

```python
from pykmertools import utils as ktutils


def test_to_acgt():
    kmer_1 = ktutils.to_acgt(111, 5)
    kmer_2 = ktutils.to_acgt(27, 5)

    assert kmer_1 == "ACGTT"
    assert kmer_2 == "AACGT"


def test_to_numeric():
    kmer_1, kmer_2 = ktutils.to_numeric("ACGTT")

    assert kmer_1 == 111
    assert kmer_2 == 27
```

## Example application

### TBD


```python
# TODO
```

Load from python as follows ([script](./examples/cgr/cgr.1.py)).

```python
# TODO
```

The scatter plot would be as follows.

<!-- <p align="center">
  <img src="./examples/cgr/NC_001802.1.cgr.png" width="600"/>
</p> -->

