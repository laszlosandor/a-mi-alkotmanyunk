#!/usr/bin/env python3
"""Export the Hungarian editorial graphic from the reviewed public country figures.

Run with matplotlib installed, or:
  uv run --with matplotlib scripts/plot-peer-alignment.py --output private/qubit-egyezes
"""
import argparse
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "site/public/data/alignment.json"
PAPER = "#faf9f5"
INK = "#1d2419"
MUTED = "#565e52"
GREEN = "#426a50"


def export(source, output):
    release = json.loads(source.read_text())
    peers = [p for p in release["countries"] if p["rank"] is not None]
    rates = [100 * p["matches"] / p["observed"] for p in peers]
    weight = sum(p["weight"] for p in peers)
    mean = sum(p["weight"] * r for p, r in zip(peers, rates)) / weight
    if len({p["code"] for p in peers}) != 50 or len(peers) != 50:
        raise ValueError("The Qubit figure requires one observation per ranked peer.")
    if not math.isclose(mean / 100, release["summary"]["agreement"], abs_tol=1e-6):
        raise ValueError("The plotted country rates do not reproduce the released average.")
    step = 5
    left = step * math.floor(min(rates) / step)
    right = step * (1 + math.floor(max(rates) / step))
    edges = range(left, right + 1, step)
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK,
                         "svg.fonttype": "path", "pdf.fonttype": 42})
    fig = plt.figure(figsize=(10.5, 6.7), facecolor=PAPER)
    fig.text(.085, .895, "Mennyire egyezik a magyar tervezet\naz ötven ország alkotmányával?",
             fontsize=25, fontfamily="DejaVu Serif", linespacing=1.2, va="center")
    middle = sum(60 <= rate < 80 for rate in rates)
    fig.text(.087, .752, f"Az ötvenből {middle} országgal a válaszok 60–80 százaléka egyezik.",
             fontsize=11, color=MUTED)
    ax = fig.add_axes([.09, .238, .845, .415], facecolor=PAPER)
    counts, _, _ = ax.hist(rates, bins=list(edges), color=GREEN, edgecolor=PAPER, linewidth=1.4)
    if int(sum(counts)) != len(peers):
        raise ValueError("The histogram lost an observation.")
    top = max(counts)
    ax.set(xlim=(left, right), ylim=(0, top * 1.26), xticks=list(edges))
    ax.yaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#d8dbd1", linewidth=.7)
    for side in ("top", "left", "right"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(MUTED)
    ax.tick_params(axis="both", length=0, pad=7, labelcolor=MUTED, labelsize=10)
    ax.set_xlabel("Az egyező válaszok aránya (%)", fontsize=11, color=INK, labelpad=11)
    ax.text(0, 1.09, "Országok száma", transform=ax.transAxes, fontsize=10, color=MUTED)
    for lower, count in zip(edges, counts):
        if count:
            ax.text(lower + step / 2, count + .2, str(int(count)),
                    va="bottom", ha="center", fontsize=11, color=INK,
                    bbox={"facecolor": PAPER, "edgecolor": "none", "pad": .6})
    # Put the summary above the plot so it never obscures a bin count.
    mean_hu = f"{mean:.1f}".replace(".", ",")
    ax.axvline(mean, color=INK, linewidth=1.2, linestyle=(0, (3, 3)))
    ax.text(mean, top * 1.33, f"Súlyozott átlag  {mean_hu}%", ha="center",
            fontsize=11, fontweight="bold")
    fig.text(.087, .096, "Minden ország egyszer szerepel. Csak az összevethető tételek számítanak. Az átlag az országsúlyokat követi.",
             fontsize=9, color=MUTED)
    fig.text(.087, .055, f"Adatok: Comparative Constitutions Project v5, {release['ccpYear']}. Számítás: A mi alkotmányunk, {release['releaseDate']}.",
             fontsize=8.8, color=MUTED)
    for ext in ("svg", "png"):
        fig.savefig(output.with_suffix("." + ext), dpi=220, facecolor=PAPER)
    plt.close(fig)
    print(f"{len(peers)} ranked countries, counts {list(map(int, counts))}, weighted mean {mean:.4f}%")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, required=True, help="output path without a file extension")
    args = parser.parse_args()
    export(args.source, args.output)
