#!/usr/bin/env python3
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def parse_point_tokens(path: Path, expected_len: int) -> list[tuple[float, ...]]:
    tokens = path.read_text(encoding="utf-8").split()
    points: list[tuple[float, ...]] = []
    for token in tokens:
        values = tuple(float(v) for v in token.strip("()").split(","))
        if len(values) != expected_len:
            raise ValueError(f"Unexpected tuple length in {path}: {token}")
        points.append(values)
    return points


def plot_sequence_cgr(cgr_path: Path, output_path: Path) -> None:
    points = parse_point_tokens(cgr_path, expected_len=2)
    x = [p[0] for p in points]
    y = [p[1] for p in points]

    plt.figure(figsize=(8, 8))
    plt.scatter(x, y, s=3, alpha=0.35, color="#1f77b4")
    plt.title("CGR Scatter: NC_001802.1")
    plt.xlabel("X coordinate")
    plt.ylabel("Y coordinate")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def plot_kmer_cgr_heatmap(k4_path: Path, output_path: Path) -> None:
    points = parse_point_tokens(k4_path, expected_len=3)
    max_coord = int(max(max(p[0], p[1]) for p in points) + 0.5)
    heat = np.zeros((max_coord, max_coord), dtype=float)

    for x, y, alpha in points:
        xi = int(x - 0.5)
        yi = int(y - 0.5)
        heat[xi, yi] = alpha

    plt.figure(figsize=(8, 8))
    im = plt.imshow(heat.T, origin="lower", cmap="viridis", aspect="equal")
    plt.title("k=4 CGR Heatmap: NC_001802.1")
    plt.xlabel("X bin")
    plt.ylabel("Y bin")
    cbar = plt.colorbar(im)
    cbar.set_label("Normalised frequency")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    cgr_dir = base_dir / "data" / "cgr"

    cgr_path = cgr_dir / "NC_001802.1.cgr"
    k4_path = cgr_dir / "NC_001802.1.k4.cgr"

    scatter_out = base_dir / "cgr_scatter_from_file.png"
    heatmap_out = base_dir / "cgr_k4_heatmap_from_file.png"

    plot_sequence_cgr(cgr_path, scatter_out)
    plot_kmer_cgr_heatmap(k4_path, heatmap_out)

    print(f"Saved: {scatter_out}")
    print(f"Saved: {heatmap_out}")


if __name__ == "__main__":
    main()
