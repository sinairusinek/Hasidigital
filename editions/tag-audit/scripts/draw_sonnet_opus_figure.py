#!/usr/bin/env python3
"""Sonnet-vs-Opus agreement figure for the general tag audit.

Three panels, all computed live from opus-refinement-full.tsv:
  A  the funnel: what Sonnet proposed -> what Opus confirmed
  B  confirmation rate by category, sorted (the real finding)
  C  confirmation rate by Sonnet's own stated confidence

Caveat deliberately printed on the figure: Opus is treated as the gold
standard here but was never human-validated (see methodology.md).

Writes editions/tag-audit/venns/4_sonnet_opus_agreement.png
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

REPO = Path(__file__).resolve().parents[3]
AUDIT = REPO / "editions" / "tag-audit"
OUT = AUDIT / "venns" / "4_sonnet_opus_agreement.png"

INK = "#2B251E"
MUTED = "#7A7067"
CONFIRM = "#4E7A5B"   # green: Opus confirmed
REJECT = "#C06A4E"    # terracotta: Opus rejected
GRID = "#DED6C8"
BG = "#FFFFFF"


def truthy(s):
    return s.strip().lower() in ("true", "yes", "1")


def load():
    rows = list(csv.DictReader(open(AUDIT / "opus-refinement-full.tsv"), delimiter="\t"))
    # drop the 3 rows Opus never scored, and a stray 'test' category
    return [r for r in rows if r["opus_applies"].strip() and r["category"] != "test"]


def rates(rows, key):
    d = defaultdict(lambda: [0, 0])
    for r in rows:
        d[r[key]][0] += truthy(r["opus_applies"])
        d[r[key]][1] += 1
    return {k: (ok, n) for k, (ok, n) in d.items()}


def main():
    rows = load()
    total = len(rows)
    confirmed = sum(truthy(r["opus_applies"]) for r in rows)
    rejected = total - confirmed

    fig = plt.figure(figsize=(15, 6.2), facecolor=BG)
    gs = fig.add_gridspec(1, 3, width_ratios=[0.95, 1.55, 0.80],
                          left=0.055, right=0.975, top=0.76, bottom=0.14, wspace=0.48)

    fig.text(0.055, 0.935, "Two models, one tag scheme: where Sonnet and Opus part ways",
             fontsize=17.5, color=INK, fontweight="semibold", ha="left")
    fig.text(0.055, 0.875,
             f"Opus re-judged all {total:,} tag assignments Sonnet proposed as True, "
             f"one (story, tag) pair at a time. It rejected {rejected/total:.0%} of them.",
             fontsize=11.5, color=MUTED, ha="left")

    # ---- Panel A: the funnel -------------------------------------------------
    ax = fig.add_subplot(gs[0, 0])
    ax.set_facecolor(BG)
    ax.bar([0], [total], width=0.52, color="#C9BFAE", edgecolor="none")
    ax.bar([1], [confirmed], width=0.52, color=CONFIRM, edgecolor="none")
    ax.bar([1], [rejected], width=0.52, bottom=confirmed, color=REJECT, edgecolor="none")

    ax.text(0, total + 34, f"{total:,}", ha="center", fontsize=13,
            color=INK, fontweight="semibold")
    ax.text(1, confirmed / 2, f"{confirmed}\nconfirmed", ha="center", va="center",
            fontsize=12, color="white", fontweight="semibold")
    ax.text(1, confirmed + rejected / 2, f"{rejected}\nrejected", ha="center", va="center",
            fontsize=12, color="white", fontweight="semibold")

    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Sonnet\nproposed", "Opus\nre-judged"], fontsize=11, color=INK)
    ax.set_ylim(0, total * 1.16)
    ax.set_yticks([])
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.set_title("A.  The refinement funnel", fontsize=12.5, color=INK,
                 loc="left", pad=12, fontweight="semibold")

    # ---- Panel B: by category ------------------------------------------------
    ax = fig.add_subplot(gs[0, 1])
    ax.set_facecolor(BG)
    by_cat = rates(rows, "category")
    order = sorted(by_cat.items(), key=lambda kv: kv[1][0] / kv[1][1])
    labels = [k.replace("-", "‑") for k, _ in order]
    pcts = [100 * ok / n for _, (ok, n) in order]
    ns = [n for _, (_, n) in order]
    ypos = range(len(order))

    ax.barh(list(ypos), pcts, height=0.62, color=CONFIRM, edgecolor="none")
    ax.barh(list(ypos), [100 - p for p in pcts], left=pcts, height=0.62,
            color=REJECT, alpha=0.30, edgecolor="none")

    # percentage labels sit just INSIDE the green bar, so they never collide
    # with the dashed overall line
    for y, (p, n) in enumerate(zip(pcts, ns)):
        ax.text(p - 1.8, y, f"{p:.0f}%", va="center", ha="right", fontsize=10.5,
                color="white", fontweight="semibold")
        ax.text(99, y, f"n={n}", va="center", ha="right", fontsize=9, color=MUTED)

    ax.axvline(100 * confirmed / total, color=INK, lw=1.1, ls=(0, (4, 3)), zorder=3)
    ax.text(100 * confirmed / total + 1.2, len(order) - 0.55,
            f"overall {100*confirmed/total:.0f}%", fontsize=9.5, color=INK,
            va="bottom", ha="left")

    ax.set_yticks(list(ypos))
    ax.set_yticklabels(labels, fontsize=10.5, color=INK)
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0", "25", "50", "75", "100%"], fontsize=9.5, color=MUTED)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.set_title("B.  Concrete categories hold up; interpretive ones do not",
                 fontsize=12.5, color=INK, loc="left", pad=12, fontweight="semibold")

    # ---- Panel C: by Sonnet's stated confidence ------------------------------
    ax = fig.add_subplot(gs[0, 2])
    ax.set_facecolor(BG)
    by_conf = rates(rows, "sonnet_confidence")
    seq = [c for c in ("high", "medium", "low") if c in by_conf]
    pcts = [100 * by_conf[c][0] / by_conf[c][1] for c in seq]
    ns = [by_conf[c][1] for c in seq]

    bars = ax.bar(range(len(seq)), pcts, width=0.56, color=CONFIRM, edgecolor="none")
    for i, (p, n) in enumerate(zip(pcts, ns)):
        thin = n < 10
        ax.text(i, p + 2.4, f"{p:.0f}%", ha="center", fontsize=12,
                color=MUTED if thin else INK,
                fontweight="normal" if thin else "semibold")
        ax.text(i, 3.5, f"n={n}", ha="center", fontsize=9,
                color=MUTED if thin else "white")
        if thin:
            # too few cases to read as a rate: draw it hollow
            bars[i].set_facecolor("none")
            bars[i].set_edgecolor(GRID)
            bars[i].set_linewidth(1.2)
            bars[i].set_hatch("///")
            ax.text(i, p + 9, "too few\nto read", ha="center", fontsize=8.5,
                    color=MUTED, style="italic", linespacing=1.3)

    ax.set_xticks(range(len(seq)))
    ax.set_xticklabels([c.capitalize() for c in seq], fontsize=11, color=INK)
    ax.set_ylim(0, 100)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_yticklabels(["0", "25", "50", "75", "100%"], fontsize=9.5, color=MUTED)
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.set_xlabel("Sonnet's own stated confidence", fontsize=10, color=MUTED, labelpad=7)
    ax.set_title("C.  Confidence carries signal", fontsize=12.5, color=INK,
                 loc="left", pad=12, fontweight="semibold")

    # ---- legend + caveat -----------------------------------------------------
    fig.legend(handles=[Patch(facecolor=CONFIRM, label="Opus confirmed the tag"),
                        Patch(facecolor=REJECT, label="Opus rejected the tag")],
               loc="lower left", bbox_to_anchor=(0.055, 0.012), ncol=2,
               frameon=False, fontsize=10.5)

    fig.text(0.975, 0.030,
             "Opus is the reference here but was never human-validated — "
             "“rejected” means the two models disagree, not that Sonnet was wrong.",
             fontsize=9, color=MUTED, ha="right", style="italic")
    fig.text(0.975, 0.004,
             "Source: editions/tag-audit/opus-refinement-full.tsv · "
             "9-edition corpus, 142 tags, run 2026-06-25/27",
             fontsize=8, color="#A79C8E", ha="right")

    OUT.parent.mkdir(exist_ok=True)
    fig.savefig(OUT, dpi=200, facecolor=BG)
    print(f"wrote {OUT}")
    print(f"  {total} rows, {confirmed} confirmed ({100*confirmed/total:.1f}%)")


if __name__ == "__main__":
    main()
