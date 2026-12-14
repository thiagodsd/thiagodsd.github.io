# Figura da divergência KL do post "informação e divergência": a KL como área, nas duas direções, com os dois dados
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib python -I ../assets/_plots/informacao-e-divergencia_kl.py
# grava img/informacao-e-divergencia_32a.svg e _32b.svg (um painel cada, mesmo eixo y); todo número do texto sai dos print
from math import log2
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 22, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False,
                     "axes.spines.right": False, "hatch.color": "0.45"})
VERMELHO, CINZA = "#c00", "0.8"

HONESTO = [1 / 6] * 6
VICIADO = [1 / 10] * 5 + [1 / 2]
PAINEIS = [(r"$D_{KL}(\mathrm{viciado} \,\Vert\, \mathrm{honesto})$", VICIADO, HONESTO),
           (r"$D_{KL}(\mathrm{honesto} \,\Vert\, \mathrm{viciado})$", HONESTO, VICIADO)]

for letra, (titulo, P, Q) in zip("ab", PAINEIS):
    fig, ax = plt.subplots(figsize=(6, 5.5))
    x, excesso, ganho = 0.0, 0.0, 0.0
    for face, (p, q) in enumerate(zip(P, Q), start=1):
        hp, hq = log2(1 / p), log2(1 / q)  # surpresa com a distribuição certa e com o modelo
        ax.add_patch(Rectangle((x, 0), p, min(hp, hq), facecolor=CINZA, edgecolor="k", linewidth=0.6))
        if hq > hp:  # o modelo se surpreende mais: área paga a mais
            ax.add_patch(Rectangle((x, hp), p, hq - hp, facecolor=VERMELHO, edgecolor="k", linewidth=0.6))
            excesso += p * (hq - hp)
        else:  # o modelo se surpreende menos: área ganha, que desconta
            ax.add_patch(Rectangle((x, hq), p, hp - hq, facecolor="white", hatch="///", edgecolor="k", linewidth=0.6))
            ganho += p * (hp - hq)
        ax.text(x + p / 2, -0.12, str(face), ha="center", va="top")
        x += p
    kl = excesso - ganho
    print(f"{titulo}: vermelho = {excesso:.3f}, hachurado = {ganho:.3f}, KL = {kl:.3f} bit")
    ax.set_title(f"{titulo} = {kl:.2f} bit", fontsize=22, pad=14)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 3.5)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_ylabel("surpresa (bits)")
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_32{letra}.svg", bbox_inches="tight")

# a área (vermelho menos hachurado) é a KL, isto é, a entropia cruzada menos a entropia
for P, Q in ((VICIADO, HONESTO), (HONESTO, VICIADO)):
    kl = sum(p * log2(p / q) for p, q in zip(P, Q))
    assert abs(kl - (sum(p * log2(1 / q) for p, q in zip(P, Q)) - sum(p * log2(1 / p) for p in P))) < 1e-12
