#!/usr/bin/env python3
"""Five virtual experts tag one story: shared core + five disciplinary petals.

A true 5-set Venn has 31 regions and is unreadable, so this is a radial
"petal" layout: the tags all five experts agreed on sit in the centre, and
each expert's own slice carries what only that discipline asked for.

Landscape 16:9 at slide size. Writes experts_petals.png (+ .pdf).

Geometry note: everything is drawn in DATA coordinates on a single axes with
aspect="equal", so circles are circles and a radius means the same thing in
x and y. The canvas is 160 x 90 units (16:9).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Wedge

OUT = Path(__file__).resolve().parent

# --- chapbook palette, matching the Paris deck -------------------------------
PAPER = "#F3EDE1"
INK = "#2B251E"
MUTED = "#7A6E5D"
RULE = "#CFC3AE"
CORE_FILL = "#E8DCC4"
CORE_EDGE = "#B8863A"

SERIF = ["Iowan Old Style", "Palatino", "Georgia", "DejaVu Serif"]
SANS = ["Helvetica Neue", "Segoe UI", "Arial", "DejaVu Sans"]

# Icons are drawn as matplotlib marker glyphs, not emoji: the emoji font is
# not guaranteed on the rendering machine and silently drops to tofu.
EXPERTS = [
    dict(key="literary", name="Literary scholar", marker="s",
         colour="#8C5A3C",
         new=["attested transmission",
              "delayed fulfillment",
              "unwitting agent",
              "skeptical foil"]),
    dict(key="folklorist", name="Folklorist", marker="^",
         colour="#4E7A5B",
         new=["skeptic mocks prophecy",
              "inadvertent utterance",
              "unwitting thief returns object",
              "delayed fulfillment"]),
    dict(key="gender", name="Gender studies scholar", marker="D",
         colour="#7B5E8C",
         new=["absence of women",
              "masculine homosociality",
              "affinal transmission",
              "domestic threshold"]),
    dict(key="historian", name="Cultural historian", marker="o",
         colour="#B07A2E",
         new=["theft and restitution",
              "livestock and transport",
              "skepticism toward the holy man",
              "jewish-gentile everyday contact"]),
    dict(key="religion", name="Religious studies scholar", marker="*",
         colour="#3F6C8C",
         new=["efficacious speech",
              "providence",
              "skepticism and doubt",
              "faith and trust"]),
]

CORE_5 = ["story type:\nprognostication",
          "prognostication",
          "relations with non-Jews"]
PARTIAL = [("retrospective recognition", 4),
           ("miracle", 3),
           ("smoking", 3),
           ("conflict", 2)]

# canvas in data units
XMAX, YMAX = 160.0, 90.0
CX, CY = 56.0, 40.0        # wheel centre, left of the right-hand panel
R_CORE = 14.5


def draw(build):
    """build 1 = the wheel alone; build 2 = wheel + panel + finding."""
    fig = plt.figure(figsize=(16, 9), facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1], facecolor=PAPER)
    ax.set_xlim(0, XMAX)
    ax.set_ylim(0, YMAX)
    ax.set_aspect("equal")
    ax.axis("off")

    # ---- heading -------------------------------------------------------------
    ax.text(7, 83.0, "Five experts, one story", fontsize=33, color=INK,
            fontweight="semibold", va="center", family=SERIF)
    ax.text(7, 77.3, "The Besht’s stolen horse  ·  Shivhei-Habesht_0011",
            fontsize=15.5, color=MUTED, va="center", style="italic", family=SERIF)
    ax.plot([7, 153], [73.4, 73.4], color=RULE, lw=1.1)

    # ---- faint petal wedges, to read the wheel as five slices ----------------
    # one angle per expert, in EXPERTS order. The two with the longest tag
    # names (folklorist, gender) take the left side, where there is most room.
    angles = [152, 208, 262, 332, 28]
    #          literary folklorist gender historian religion
    for exp, deg in zip(EXPERTS, angles):
        ax.add_patch(Wedge((CX, CY), 25.5, deg - 34, deg + 34,
                           facecolor=exp["colour"], alpha=0.065,
                           edgecolor="none", zorder=1))

    # ---- the core ------------------------------------------------------------
    ax.add_patch(Circle((CX, CY), R_CORE, facecolor=CORE_FILL,
                        edgecolor=CORE_EDGE, lw=2.0, zorder=4))
    CORE_Y = [6.0, 0.0, -4.4]
    ax.text(CX, CY + 11.3, "ALL FIVE AGREE", fontsize=11.5, color=CORE_EDGE,
            ha="center", va="center", fontweight="bold", zorder=6, family=SANS)
    for i, t in enumerate(CORE_5):
        ax.text(CX, CY + CORE_Y[i], t, fontsize=12.6, linespacing=1.3, color=INK,
                ha="center", va="center", zorder=6, fontweight="semibold",
                family=SANS)
    ax.text(CX, CY - 10.0, "3 tags — all already in the scheme",
            fontsize=9.6, color=MUTED, ha="center", va="center", zorder=6,
            style="italic", family=SANS)

    # ---- the five petals -----------------------------------------------------
    R_ANCHOR = 28.5
    for exp, deg in zip(EXPERTS, angles):
        th = np.radians(deg)
        dx, dy = np.cos(th), np.sin(th)
        lx, ly = CX + R_ANCHOR * dx, CY + R_ANCHOR * dy

        # connector from core edge to the block
        ax.plot([CX + (R_CORE + 1.2) * dx, CX + (R_ANCHOR - 3.0) * dx],
                [CY + (R_CORE + 1.2) * dy, CY + (R_ANCHOR - 3.0) * dy],
                color=exp["colour"], lw=1.4, alpha=0.5, zorder=2)

        # A block low on the canvas cannot stack four lines without running
        # into the footer, so it goes into two columns instead.
        bottom = ly < CY - 18.0
        ha = "center" if bottom else ("left" if dx > 0 else "right")
        head_y = ly + 5.6 if not bottom else ly + 6.5

        # icon marker just outside the text, on the side the text runs from
        n_chars = len(exp["name"])
        if ha == "left":
            icon_x = lx - 2.6
            label = "    " + exp["name"]
        elif ha == "right":
            icon_x = lx + 2.6
            label = exp["name"] + "    "
        else:
            icon_x = lx - n_chars * 0.42 - 3.4
            label = exp["name"]
        ax.plot([icon_x], [head_y], marker=exp["marker"], markersize=9,
                color=exp["colour"], zorder=6, linestyle="none")
        ax.text(lx, head_y, label, fontsize=14.5, color=exp["colour"],
                ha=ha, va="center", fontweight="bold", family=SANS, zorder=6)

        span = 27.0
        rx = ([lx, lx + span] if ha == "left" else
              [lx - span, lx] if ha == "right" else
              [lx - span / 2, lx + span / 2])
        ax.plot(rx, [head_y - 2.9, head_y - 2.9], color=exp["colour"],
                lw=1.0, alpha=0.45, zorder=5)

        if bottom:
            # two columns of two, centred on the anchor
            for j, t in enumerate(exp["new"]):
                col, row = j % 2, j // 2
                ax.text(lx + (-1 if col == 0 else 1) * 2.0,
                        head_y - 6.8 - row * 4.5, t, fontsize=12.2, color=INK,
                        ha="right" if col == 0 else "left", va="center",
                        family=SANS, zorder=6, alpha=0.92)
        else:
            for j, t in enumerate(exp["new"]):
                ax.text(lx, head_y - 6.8 - j * 4.5, t, fontsize=12.2, color=INK,
                        ha=ha, va="center", family=SANS, zorder=6, alpha=0.92)

    # ---- BUILD 2 ONLY: right-hand panel + the finding ------------------------
    # Build 1 is the wheel alone, so the five petals land before the argument.
    if build >= 2:
        px = 116.0
        ax.add_patch(FancyBboxPatch((px - 3.0, 42.5), 40.0, 26.0,
                                    boxstyle="round,pad=1.4,rounding_size=1.4",
                                    facecolor="#FFFFFF", edgecolor=RULE, lw=1.2,
                                    zorder=3))
        ax.text(px, 65.0, "PARTLY SHARED", fontsize=11.5, color=MUTED,
                fontweight="bold", va="center", zorder=6, family=SANS)
        ax.text(px, 61.0, "existing tags some — not all — experts chose",
                fontsize=9.8, color=MUTED, va="center", style="italic",
                zorder=6, family=SANS)
        for i, (t, n) in enumerate(PARTIAL):
            yy = 56.0 - i * 4.3
            ax.text(px, yy, f"{n}/5", fontsize=12.0, color=CORE_EDGE,
                    va="center", fontweight="bold", zorder=6, family=SANS)
            ax.text(px + 7.2, yy, t, fontsize=12.2, color=INK, va="center",
                    zorder=6, family=SANS)

        ax.plot([px - 3.0, px + 37.0], [36.5, 36.5], color=RULE, lw=1.0)
        ax.text(px - 3.0, 29.0,
                "20 tags proposed.\nNo two experts\ninvented the same one.",
                fontsize=18, color=INK, va="center", fontweight="semibold",
                linespacing=1.45, family=SERIF, zorder=6)
        ax.text(px - 3.0, 16.5,
                "Each discipline needs vocabulary\n"
                "the scheme does not have — and\nneeds a different one.",
                fontsize=12.0, color=MUTED, va="center", linespacing=1.5,
                family=SANS, zorder=6)

    # ---- footer --------------------------------------------------------------
    ax.plot([7, 153], [5.2, 5.2], color=RULE, lw=0.8)
    ax.text(7, 2.6,
            "Claude Sonnet · five disciplinary prompts · one story · "
            "the same 142-tag scheme offered to each",
            fontsize=10.5, color=MUTED, style="italic", va="center", family=SANS)
    ax.text(153, 2.6, "exploratory · single story · one run · unvalidated",
            fontsize=10.5, color="#A2957F", ha="right", va="center", family=SANS)

    for ext in ("png", "pdf"):
        p = OUT / f"experts_petals_build{build}.{ext}"
        fig.savefig(p, dpi=200, facecolor=PAPER)
        print(f"wrote {p}")
    plt.close(fig)


def main():
    for b in (1, 2):
        draw(b)


if __name__ == "__main__":
    main()
