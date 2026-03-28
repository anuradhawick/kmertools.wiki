#!/usr/bin/env python3
import pykmertools as kt


def main() -> None:
    cc = kt.CgrComputer(1)

    seq = "ATGCGATATCGTAGC"
    points = cc.vectorise_one(seq)
    batch = cc.vectorise_batch([seq, "ATGCATGC"])

    print(f"sequence length        : {len(seq)}")
    print(f"points generated       : {len(points)}")
    print(f"first 5 points         : {points[:5]}")
    print(f"batch sequence count   : {len(batch)}")
    print(f"batch[0] points        : {len(batch[0])}")
    print(f"batch[1] points        : {len(batch[1])}")

    print()
    print("Invalid-base handling:")
    try:
        cc.vectorise_one("ATGCN")
    except ValueError as exc:
        print(f"  caught ValueError: {exc}")


if __name__ == "__main__":
    main()
