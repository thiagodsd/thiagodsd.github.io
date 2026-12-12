from math import comb, log2

import matplotlib.pyplot as plt

seis = {"honesto": 1 / 6, "viciado": 1 / 2}  # chance de sair 6 em cada dado


def entropia(ps):
    return sum(p * log2(1 / p) for p in ps if p > 0)


def informacao(N):
    """H(X | Y) e I(X; Y), com X = qual dado e Y = número de 6 em N jogadas"""
    P = {(x, n): comb(N, n) * p ** n * (1 - p) ** (N - n) / 2
         for x, p in seis.items() for n in range(N + 1)}
    P_n = [P["honesto", n] + P["viciado", n] for n in range(N + 1)]
    H_X_dado_Y = entropia(P.values()) - entropia(P_n)  # regra da cadeia
    return H_X_dado_Y, 1 - H_X_dado_Y  # H(X) = 1 bit


Ns = [1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 70, 100]
H, I = zip(*[informacao(N) for N in Ns])
for N, h, i in zip(Ns, H, I):
    print(f"N = {N:3d}: H(X|Y) = {h:.3f}, I(X;Y) = {i:.3f}")

from pathlib import Path
from matplotlib import font_manager
for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 16, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True})
fig, ax = plt.subplots(figsize=(7, 5))
ax.axhline(1, color="gray", ls=":", label="$H(X)$")
ax.plot(Ns, I, "o-", color="#c00", label="$I(X; Y)$")
ax.plot(Ns, H, "s--", color="k", label=r"$H(X \mid Y)$")
ax.set(xscale="log", xlabel="$N$ (jogadas)", ylabel="bits")
ax.set_xticks([1, 10, 100], ["1", "10", "100"])
ax.legend()
fig.tight_layout()
fig.savefig("informacao-e-divergencia_4.svg")
