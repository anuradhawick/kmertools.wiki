#!/usr/bin/env python3
import pykmertools as kt


def top_features(header: list[str], vector: list[float], topn: int = 10) -> list[tuple[str, float]]:
    ranked = sorted(zip(header, vector), key=lambda x: x[1], reverse=True)
    return ranked[:topn]


def main() -> None:
    seq1 = "ATGCGATATCGTAGGCGTCGATGGAGAGCTAGATCGATCGATCTAAATCCCGATCGATTCCGAGC"
    seq2 = "ATGCGATATCGNTAGGCGTCGATGGAGAGCTAGATCGATCGATCTAAATCCCGATCGATTCCGAGC"

    oc = kt.OligoComputer(3)

    vec1 = oc.vectorise_one(seq1, norm=True, mins=True)
    vecs = oc.vectorise_batch([seq1, seq2], norm=True, mins=True)
    header = oc.get_header(mins=True)

    print(f"mins header length      : {len(header)}")
    print(f"vector length (seq1)    : {len(vec1)}")
    print(f"batch size              : {len(vecs)}")
    print(f"batch vector length     : {len(vecs[0])}")
    print()
    print("Top 10 normalised min-complement 3-mers for seq1:")

    for kmer, value in top_features(header, vec1, topn=10):
        print(f"  {kmer}: {value:.6f}")

    raw_vec = oc.vectorise_one(seq1, norm=False, mins=False)
    raw_header = oc.get_header(mins=False)
    print()
    print("Raw forward-space vector summary (mins=False, norm=False):")
    print(f"  header length: {len(raw_header)}")
    print(f"  vector length: {len(raw_vec)}")
    print(f"  total count  : {sum(raw_vec):.0f}")


if __name__ == "__main__":
    main()
