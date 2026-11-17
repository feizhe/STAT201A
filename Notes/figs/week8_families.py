# Figures for Week 8 notes (C&B Section 3.3, gamma, beta and Cauchy families).
# gamma_shapes.png: left, gamma(alpha, 1) densities for several shapes alpha;
#                   right, gamma(3, beta) densities for several scales beta (compare C&B Figure 3.3.1).
# beta_shapes.png: left, beta densities of different shapes (compare C&B Figure 3.3.3);
#                  right, symmetric beta(a, a) densities concentrating as a grows (C&B Figure 3.3.4).
# cauchy.png:      left, n(0, 1) vs Cauchy(0) densities (C&B Figure 3.3.5);
#                  middle, tail probabilities P(|X| > t) on a log scale;
#                  right, running sample means of simulated n(0, 1) and Cauchy(0) draws.
# Simulation settings (right panel of cauchy.png): SEED = 201, N_DRAWS = 10000, numpy default_rng.
# Run: python week8_families.py  ->  writes the three pngs next to this script.
import os
from math import gamma, erfc, sqrt, atan, pi
import numpy as np
import matplotlib.pyplot as plt

BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
BLUE_RAMP = ["#b7d3f6", "#7fb0ec", "#2a78d6", "#123f7a"]  # light -> dark, one hue
INK, INK2 = "#222222", "#555555"
HERE = os.path.dirname(os.path.abspath(__file__))
SEED, N_DRAWS = 201, 10000


def tidy(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e5e5e5", lw=0.6)
    ax.set_axisbelow(True)


def beta_pdf(u, a, b):
    return u ** (a - 1) * (1 - u) ** (b - 1) * gamma(a + b) / (gamma(a) * gamma(b))


def gamma_pdf(x, a, b):
    return x ** (a - 1) * np.exp(-x / b) / (gamma(a) * b ** a)


# --- Figure 0: gamma shapes and scales ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
x = np.linspace(0.002, 12, 1500)
gshapes = [(0.5, AQUA, r"$\alpha < 1$: infinite at 0"),
           (1, YELLOW, r"$\alpha = 1$: exponential(1)"),
           (2, BLUE, r"$\alpha = 2$: mode $= 1$"),
           (5, ORANGE, r"$\alpha = 5$: mode $= 4$")]
for a, col, word in gshapes:
    ax1.plot(x, gamma_pdf(x, a, 1), color=col, lw=2, label=rf"$({a:g}, 1)$, {word}")
ax1.set_title(r"gamma$(\alpha, 1)$: the shape $\alpha$ changes the form", fontsize=12)
ax1.set_xlabel("$x$"); ax1.set_xlim(0, 12); ax1.set_ylim(0, 1.05)
ax1.legend(frameon=False, fontsize=9, loc="upper right")

for b, col in zip([0.5, 1, 2, 4], BLUE_RAMP):
    ax2.plot(x * 2, gamma_pdf(x * 2, 3, b), color=col, lw=2,
             label=rf"$\beta = {b:g}$:  mean $\alpha\beta = {3 * b:g}$, Var $\alpha\beta^2 = {3 * b * b:g}$")
ax2.set_title(r"gamma$(3, \beta)$: the scale $\beta$ stretches the $x$-axis", fontsize=12)
ax2.set_xlabel("$x$"); ax2.set_xlim(0, 24); ax2.set_ylim(0, 0.6)
ax2.legend(frameon=False, fontsize=9, loc="upper right")

for ax in (ax1, ax2):
    tidy(ax)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "gamma_shapes.png"), dpi=200)

# --- Figure 1: beta shapes ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
u = np.linspace(0.002, 0.998, 1000)

shapes = [((2, 5), BLUE, r"unimodal, $\alpha, \beta > 1$"),
          ((5, 1), ORANGE, r"increasing, $\alpha > 1 = \beta$"),
          ((0.5, 0.5), AQUA, r"U-shaped, $\alpha, \beta < 1$"),
          ((1, 1), YELLOW, r"uniform(0, 1), $\alpha = \beta = 1$")]
for (a, b), col, word in shapes:
    ax1.plot(u, beta_pdf(u, a, b), color=col, lw=2, label=rf"$({a:g}, {b:g})$: {word}")
ax1.text(0.22, 2.62, "(2, 5)", fontsize=10, color=INK)
ax1.text(0.70, 3.25, "(5, 1)", fontsize=10, color=INK)
ax1.text(0.03, 2.95, "(0.5, 0.5)", fontsize=10, color=INK)
ax1.text(0.40, 1.35, "(1, 1)", fontsize=10, color=INK)
ax1.set_title(r"beta$(\alpha, \beta)$ densities: four shapes", fontsize=12)
ax1.set_xlabel("$x$"); ax1.set_xlim(0, 1); ax1.set_ylim(0, 5.2)
ax1.legend(frameon=False, fontsize=9, loc="upper left")

for a, col in zip([1.5, 3, 8, 25], BLUE_RAMP):
    var = 1 / (4 * (2 * a + 1))
    ax2.plot(u, beta_pdf(u, a, a), color=col, lw=2,
             label=rf"$\alpha = \beta = {a:g}$,  Var $= {var:.4f}$")
ax2.axvline(0.5, color=INK2, lw=1, ls=":")
ax2.text(0.515, 6.3, r"mean $= \frac{1}{2}$", fontsize=10, color=INK)
ax2.set_title(r"Symmetric beta$(\alpha, \alpha)$: concentrates as $\alpha$ grows", fontsize=12)
ax2.set_xlabel("$x$"); ax2.set_xlim(0, 1); ax2.set_ylim(0, 6.8)
ax2.legend(frameon=False, fontsize=9, loc="upper left")

for ax in (ax1, ax2):
    tidy(ax)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "beta_shapes.png"), dpi=200)

# --- Figure 2: Cauchy vs normal ---
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13.5, 4))

z = np.linspace(-6, 6, 1200)
ax1.plot(z, np.exp(-z ** 2 / 2) / np.sqrt(2 * np.pi), color=BLUE, lw=2, label="n(0, 1)")
ax1.plot(z, 1 / (np.pi * (1 + z ** 2)), color=ORANGE, lw=2, label="Cauchy(0)")
ax1.text(2.0, 0.13, "Cauchy: thicker tails", fontsize=10, color=INK)
ax1.set_title("Densities", fontsize=12)
ax1.set_xlabel("$x$"); ax1.set_xlim(-6, 6); ax1.set_ylim(0, 0.45)
ax1.legend(frameon=False, fontsize=10, loc="upper left")

t = np.linspace(0, 10, 400)
tail_norm = np.array([erfc(s / sqrt(2)) for s in t])          # P(|Z| > t)
tail_cauchy = np.array([1 - 2 * atan(s) / pi for s in t])     # P(|X| > t)
ax2.semilogy(t, tail_norm, color=BLUE, lw=2, label="n(0, 1)")
ax2.semilogy(t, tail_cauchy, color=ORANGE, lw=2, label="Cauchy(0)")
for s in (3, 10):
    pc = 1 - 2 * atan(s) / pi
    ax2.plot([s], [pc], "o", color=ORANGE, ms=6, mec="white", mew=1.5)
    ax2.text(s - 0.15, pc * 1.9, f"{pc:.3f}", fontsize=9, color=INK, ha="right" if s == 10 else "left")
pn3 = erfc(3 / sqrt(2))
ax2.plot([3], [pn3], "o", color=BLUE, ms=6, mec="white", mew=1.5)
ax2.text(3.3, pn3 * 2.2, f"{pn3:.4f}", fontsize=9, color=INK, va="center")
ax2.set_title(r"Tail probability $P(|X| > t)$, log scale", fontsize=12)
ax2.set_xlabel("$t$"); ax2.set_xlim(0, 10.3); ax2.set_ylim(1e-8, 2)
ax2.legend(frameon=False, fontsize=10, loc="lower left")

rng = np.random.default_rng(SEED)
n = np.arange(1, N_DRAWS + 1)
mean_norm = np.cumsum(rng.standard_normal(N_DRAWS)) / n
mean_cauchy = np.cumsum(rng.standard_cauchy(N_DRAWS)) / n
ax3.plot(n, mean_cauchy, color=ORANGE, lw=1.4, label="Cauchy(0) draws")
ax3.plot(n, mean_norm, color=BLUE, lw=1.8, label="n(0, 1) draws")
ax3.axhline(0, color=INK2, lw=1, ls=":")
ax3.set_xscale("log")
ax3.set_title(r"Running mean $\bar{x}_n$ of $n$ simulated draws", fontsize=12)
ax3.set_xlabel("$n$ (log scale)")
ax3.legend(frameon=False, fontsize=10, loc="upper right")

for ax in (ax1, ax2, ax3):
    tidy(ax)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "cauchy.png"), dpi=200)

print(f"seed={SEED}, n={N_DRAWS}: final running means normal={mean_norm[-1]:.4f}, "
      f"cauchy={mean_cauchy[-1]:.4f}; cauchy running-mean range=[{mean_cauchy.min():.2f}, {mean_cauchy.max():.2f}]")
print(f"P(|Z|>3)={pn3:.5f}, P(|C|>3)={1 - 2 * atan(3) / pi:.4f}, P(|C|>10)={1 - 2 * atan(10) / pi:.4f}")
