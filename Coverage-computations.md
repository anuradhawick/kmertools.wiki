# Coverage computations

## Overview

To get started run the command `kmertools cov --help` and you will see the following help output.

```
Generates coverage histogram based on the reads

Usage: kmertools cov [OPTIONS] --input <INPUT> --output <OUTPUT>

Options:
  -i, --input <INPUT>
          Input file path

  -a, --alt-input <ALT_INPUT>
          Input file path, for k-mer counting

  -o, --output <OUTPUT>
          Output directory path

  -k, --k-size <K_SIZE>
          K size for the coverage histogram
          
          [default: 15]

  -p, --preset <PRESET>
          Output type to write
          
          [default: spc]

          Possible values:
          - csv: Comma separated format
          - tsv: Tab separated format
          - spc: Space separated format

  -s, --bin-size <BIN_SIZE>
          Bin size for the coverage histogram
          
          [default: 16]

  -c, --bin-count <BIN_COUNT>
          Number of bins for the coverage histogram
          
          [default: 16]

  -m, --memory <MEMORY>
          Max memory in GB
          
          [default: 6]

      --counts
          Disable normalisation and output raw counts

  -t, --threads <THREADS>
          Thread count for computations 0=auto
          
          [default: 0]

  -h, --help
          Print help (see a summary with '-h')
```

## Notes

The algorithm has the following steps. Each formed vector can be thought of as a histogram (k-mer coverage histogram).

* For a given k-mer size and a sequence file, build a counts table
* Iterate the target sequences
  * For each k-mer in the sequence
    * Get count from table
    * Decide the bin (count/bin-size)
    * Increment the bin value by 1
  * Normalise the counts vector by total sum of all entries

Note that bin-count variable clip the vector size and all high abundance k-mers are grouped in the last index.

## Options

### Input and alt input

You can specify input for which the k-mers are counted for and vectors are generated. However, if you wanted to perform a multi-sample analysis by computing coverage of a read from one sample against another you can use alt-input. In this scenario, k-mers are counted from `alt-input` path and sequences are generated for `input` path sequences.

### Bin size and count

This decides the size of the vector. Bin size is the width of a histogram index. For example, `--bin-size 10` creates a histogram of each index holding 10 counts, first being from `0-9`, second `10-19`, and so on. Here, `--bin-count 15` would limit the captured count to 15 bins. Maximum coverage meaningfully captured will be $15\times10=150$. Higher coverage k-mers will be counted into the last bin.

### Max memory

This is the maximum memory used for k-mer counting. This value is in GB and it it used to decide on the number of chunks for k-mer counting. The algorithm is similar to that of DSK, but not exactly. But this gets the required input for coverage histogram creation in one-shot and in correct formatting.

### Counts

This disables normalisations and return vectors of counts.

## Example application

TDB

