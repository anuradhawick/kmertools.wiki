#!/usr/bin/env python3
from pykmertools import utils as ktutils


def main() -> None:
    kmer = "ACGTT"
    fmer, rmer = ktutils.to_numeric(kmer)

    print(f"input k-mer      : {kmer}")
    print(f"forward numeric  : {fmer}")
    print(f"reverse numeric  : {rmer}")
    print(f"forward -> ACGT  : {ktutils.to_acgt(fmer, len(kmer))}")
    print(f"reverse -> ACGT  : {ktutils.to_acgt(rmer, len(kmer))}")


if __name__ == "__main__":
    main()
