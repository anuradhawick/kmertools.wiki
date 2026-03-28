#!/usr/bin/env python3
import pykmertools as kt
from pykmertools import utils as ktutils


def main() -> None:
    seq = "ACGTNACGTCC"
    ksize = 3

    print(f"sequence = {seq}")
    print(f"ksize    = {ksize}")
    print()
    print("Iterated k-mers (forward, reverse):")

    kg = kt.KmerGenerator(seq, ksize)
    for idx, (fmer, rmer) in enumerate(kg, start=1):
        print(
            f"{idx:2d}. "
            f"f={fmer:>4d} ({ktutils.to_acgt(fmer, ksize)})  "
            f"r={rmer:>4d} ({ktutils.to_acgt(rmer, ksize)})"
        )

    print()
    pos_map, pos_to_min_kmer, min_count = kt.KmerGenerator(seq, ksize).kmer_pos_maps()
    print(f"min-complement k-mer count: {min_count}")
    print(f"full map length (4^k)     : {len(pos_map)}")
    print("First 5 compact index entries:")

    for pos in range(min(5, min_count)):
        kmer_num = pos_to_min_kmer[pos]
        print(f"  index {pos:2d} -> {kmer_num:>4d} ({ktutils.to_acgt(kmer_num, ksize)})")


if __name__ == "__main__":
    main()
