# Figure for Week 9 notes (C&B Section 4.1, joint pdfs).
# joint_regions.png: left, Example 4.1.11: contours of f(x, y) = 6 x y^2 on the unit square,
#                    with the region {x + y >= 1} shaded (probability 9/10);
#                    right, Example 4.1.12: support {0 < x < y} of f(x, y) = e^{-y}, with
#                    A = {x + y >= 1} (light) and B = {x + y < 1} (dark) intersected with the support.
# No random numbers are used.
# Run: python week9_joint.py  ->  writes joint_regions.png next to this script.
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

BLUE, ORANGE = "#2a78d6", "#eb6834"
BLUE_LIGHT, ORANGE_LIGHT = "#cfe0f6", "#f9d3c4"
INK, INK2 = "#222222", "#555555"
HERE = os.path.dirname(os.path.abspath(__file__))


def tidy(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_aspect("equal")


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6))

# --- Example 4.1.11 ---
g = np.linspace(0, 1, 300)
X, Y = np.meshgrid(g, g)
Z = 6 * X * Y ** 2
ax1.add_patch(Polygon([(1, 0), (1, 1), (0, 1)], closed=True, color=BLUE_LIGHT, lw=0))
cs = ax1.contour(X, Y, Z, levels=[0.5, 1, 2, 3, 4, 5], colors=INK2, linewidths=0.9)
ax1.clabel(cs, fmt="%g", fontsize=8)
ax1.plot([0, 1], [1, 0], color=BLUE, lw=2)
ax1.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=INK, lw=1)
ax1.text(0.62, 0.80, r"$x + y \geq 1$" "\n" r"$P = 9/10$", fontsize=11, color=INK, ha="center")
ax1.text(0.05, 0.08, r"$x + y < 1$", fontsize=10, color=INK)
ax1.set_title(r"Example 4.1.11: contours of $f(x, y) = 6xy^2$", fontsize=11.5)
ax1.set_xlabel("$x$"); ax1.set_ylabel("$y$")
ax1.set_xlim(-0.02, 1.05); ax1.set_ylim(-0.02, 1.05)

# --- Example 4.1.12 ---
L = 2.2
ax2.add_patch(Polygon([(0, 1), (0, L), (L, L), (0.5, 0.5)], closed=True, color=ORANGE_LIGHT, lw=0))
ax2.add_patch(Polygon([(0, 0), (0.5, 0.5), (0, 1)], closed=True, color=ORANGE, alpha=0.85, lw=0))
ax2.plot([0, L], [0, L], color=INK, lw=1.2)
ax2.plot([0, 1.25], [1, -0.25], color=BLUE, lw=2)
ax2.text(1.45, 1.62, "$y = x$", fontsize=10, color=INK, rotation=45, ha="center", va="center")
ax2.text(0.82, 0.24, "$x + y = 1$", fontsize=10, color=INK, rotation=-45, ha="center", va="bottom")
ax2.text(0.55, 1.55, "$A$: $x + y \\geq 1$\n(unbounded)", fontsize=10, color=INK, ha="center")
ax2.text(0.14, 0.5, "$B$", fontsize=12, color="white", ha="center", va="center", fontweight="bold")
ax2.set_title(r"Example 4.1.12: $f(x, y) = e^{-y}$, $0 < x < y$", fontsize=11.5)
ax2.set_xlabel("$x$"); ax2.set_ylabel("$y$")
ax2.set_xlim(-0.05, L); ax2.set_ylim(-0.3, L)

for ax in (ax1, ax2):
    tidy(ax)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "joint_regions.png"), dpi=200)
print("wrote joint_regions.png")
