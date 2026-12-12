# Exemplo 3 do post "informação e divergência": P(u | n_B, N) para as 11 urnas
# rodar de dentro de img/:
#   uv run -q --no-project --with numpy,matplotlib python -I ../assets/_plots/informacao-e-divergencia_urnas.py
# grava img/informacao-e-divergencia_2.svg e _3.svg; todo número do texto sai dos print
from math import comb
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 16, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False, "axes.spines.right": False})
VERMELHO, CLARO = "#c00", "0.75"


def posterior(nb, N):
    """P(u | n_B, N) para u = 0..10, com prior uniforme 1/11"""
    v = np.array([comb(N, nb) * (u / 10) ** nb * (1 - u / 10) ** (N - nb) for u in range(11)])
    return v / v.sum()


p = posterior(6, 10)
assert abs(p.sum() - 1) < 1e-12
print("N = 10, n_B = 6:", " ".join(f"u={u}: {x:.4f}" for u, x in enumerate(p)))
print(f"P(u = 6) = {p[6]:.4f}; P(u entre 5 e 7) = {p[5:8].sum():.4f}")

fig, ax = plt.subplots(figsize=(7, 5))
ax.bar(range(11), p, color=[VERMELHO if u == p.argmax() else CLARO for u in range(11)], edgecolor="k", lw=0.6)
ax.set(xticks=range(11), xlabel="urna $u$", ylabel=r"$P(u \mid n_B = 6, N = 10)$")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_2.svg")

M = np.array([posterior(nb, 10) for nb in range(11)])  # linha n_B, coluna u
print("u mais provável para cada n_B:", M.argmax(1).tolist())
fig, ax = plt.subplots(figsize=(7, 6))
im = ax.imshow(M.T, origin="lower", cmap="Greys", vmin=0, vmax=M.max())
ax.plot(range(11), M.argmax(1), "o", color=VERMELHO, ms=6)
ax.set(xticks=range(11), yticks=range(11), xlabel="bolas pretas $n_B$ em $N = 10$", ylabel="urna $u$")
fig.colorbar(im, ax=ax, label=r"$P(u \mid n_B, N)$", shrink=0.85)
fig.tight_layout()
fig.savefig("informacao-e-divergencia_3.svg")
