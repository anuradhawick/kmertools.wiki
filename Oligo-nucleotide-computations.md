# Oligo nucleotide computations

## Overview

To get started run the command `kmertools comp oligo --help` and you will see the following help output.

```
Generate oligonucleotide frequency vectors

Usage: kmertools comp oligo [OPTIONS] --input <INPUT> --output <OUTPUT>

Options:
  -i, --input <INPUT>
          Input file path

  -o, --output <OUTPUT>
          Output vectors path

  -c, --counts
          Disable normalisation and output raw counts

  -k, --k-size <K_SIZE>
          Set k-mer size
          
          [default: 3]

  -p, --preset <PRESET>
          Output type to write
          
          [default: spc]

          Possible values:
          - csv: Comma separated format
          - tsv: Tab separated format
          - spc: Space separated format

  -H, --header
          Include header (with k-mer in ACGT format)

  -t, --threads <THREADS>
          Thread count for computations 0=auto
          
          [default: 0]

  -h, --help
          Print help (see a summary with '-h')
```

## Notes

* K-mers are computed by retaining the lexicographically minumum k-mer and its reverse compliment.
* Counts are normalised by the total number of valid k-mers of the sequence
* Invalid k-mers are non ACGT letters k-mers (ACCN, AWCT, etc). Such windows are ignored automatically.

## Options

### Presets

This specifies the format of the output. For loading into panas consider using `csv`.

```python
import pandas as pd

df = pd.read_csv('output.kmers', index=None, header=None)
```

### Header

This option inserts a header with ASCII coded k-mers. The resulting output would be as follows.

```
AAAA AAAC AAAG AAAT AACA AACC AACG AACT AAGA AAGC AAGG AAGT AATA AATC AATG AATT ACAA ACAC ACAG ACAT ACCA ACCC ACCG ACCT ACGA ACGC ACGG ACGT ACTA ACTC ACTG AGAA AGAC AGAG AGAT AGCA AGCC AGCG AGCT AGGA AGGC AGGG AGTA AGTC AGTG ATAA ATAC ATAG ATAT ATCA ATCC ATCG ATGA ATGC ATGG ATTA ATTC ATTG CAAA CAAC CAAG CACA CACC CACG CAGA CAGC CAGG CATA CATC CATG CCAA CCAC CCAG CCCA CCCC CCCG CCGA CCGC CCGG CCTA CCTC CGAA CGAC CGAG CGCA CGCC CGCG CGGA CGGC CGTA CGTC CTAA CTAC CTAG CTCA CTCC CTGA CTGC CTTA CTTC GAAA GAAC GACA GACC GAGA GAGC GATA GATC GCAA GCAC GCCA GCCC GCGA GCGC GCTA GGAA GGAC GGCA GGCC GGGA GGTA GTAA GTAC GTCA GTGA GTTA TAAA TACA TAGA TATA TCAA TCCA TCGA TGAA TGCA TTAA
0.014493 0.014493 0.000000 0.028986 0.014493 0.014493 0.000000 0.028986 0.000000 0.000000 0.028986 0.028986 0.014493 0.014493 0.000000 0.000000 0.014493 0.000000 0.000000 0.000000 0.014493 0.043478 0.000000 0.000000 0.000000 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.014493 0.000000 0.000000 0.000000 0.028986 0.000000 0.000000 0.000000 0.000000 0.000000 0.014493 0.000000 0.014493 0.014493 0.014493 0.000000 0.000000 0.028986 0.000000 0.000000 0.000000 0.028986 0.014493 0.014493 0.000000 0.028986 0.000000 0.000000 0.014493 0.000000 0.000000 0.028986 0.000000 0.014493 0.014493 0.000000 0.014493 0.000000 0.000000 0.014493 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.014493 0.000000 0.000000 0.028986 0.000000 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.014493 0.043478 0.000000 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.028986 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.014493 0.014493 0.014493 0.014493 0.014493 0.000000 0.014493 0.014493 0.028986 0.000000 0.000000 0.014493 0.000000 0.028986 0.000000 0.000000 0.014493 0.000000 0.028986
0.028986 0.028986 0.000000 0.014493 0.000000 0.000000 0.028986 0.000000 0.014493 0.014493 0.000000 0.014493 0.028986 0.014493 0.000000 0.000000 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.028986 0.028986 0.000000 0.014493 0.000000 0.000000 0.000000 0.028986 0.000000 0.000000 0.014493 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.014493 0.000000 0.014493 0.000000 0.028986 0.043478 0.000000 0.000000 0.028986 0.014493 0.014493 0.028986 0.000000 0.000000 0.014493 0.014493 0.000000 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.028986 0.000000 0.014493 0.000000 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.043478 0.000000 0.000000 0.000000 0.014493 0.000000 0.000000 0.028986 0.028986 0.000000 0.000000 0.000000 0.000000 0.000000 0.028986 0.014493 0.014493 0.028986 0.000000 0.014493 0.000000 0.000000 0.000000 0.000000 0.043478 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.014493 0.000000 0.000000 0.000000 0.000000 0.000000 0.000000 0.028986 0.014493 0.000000 0.000000 0.000000 0.000000 0.014493 0.028986 0.000000 0.014493
```

You can use the following python code to load this output. Note that `header=None` is no longer needed.

```python
import pandas as pd

df = pd.read_csv('output.kmers', index=None)
```

### K-size

K-mer sizes between 3 and 7 are allowed. Note that larger k-mers results in very large outputs. The shape of the resulting vector will be;

* For even k sizes

$$|N| = \frac{4^k + 4^{\frac{k}{2}}}{2}$$

* For odd k sizes

$$|N| = \frac{4^k}{2}$$

### Counts

This option disables normalisation and returns the array of k-mer counts. This is useful if you do not wish to normalise data but wants to do some other analysis.

## Example application

TDB