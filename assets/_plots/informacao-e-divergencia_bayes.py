# Figura da fórmula de Bayes do post "informação e divergência": a posterior como fração de área
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib python -I ../assets/_plots/informacao-e-divergencia_bayes.py
# grava img/informacao-e-divergencia_31a.svg e _31b.svg (um painel cada); todo número do texto sai dos print
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 22, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True})
VERMELHO, CINZA = "#c00", "0.6"

# cada hipótese: (nome, prior = largura, likelihood = altura pintada, é a hipótese perguntada?)
PAINEIS = [
    ("saiu 6: qual dado?", [("honesto", 1 / 2, 1 / 6, False), ("viciado", 1 / 2, 1 / 2, True)]),
    ("teste positivo: doente?", [("doente", 0.01, 0.95, True), ("saudável", 0.99, 0.05, False)]),
]

for letra, (titulo, hipoteses) in zip("ab", PAINEIS):
    fig, ax = plt.subplots(figsize=(4.5, 5))
    x, evidence, posterior = 0.0, sum(w * h for _, w, h, _ in hipoteses), 0.0
    for nome, w, h, alvo in hipoteses:
        ax.add_patch(Rectangle((x, 0), w, 1, fill=False, edgecolor="k", linewidth=0.8))
        ax.add_patch(Rectangle((x, 0), w, h, color=VERMELHO if alvo else CINZA, linewidth=0))
        if w >= 0.1:
            ax.text(x + w / 2, -0.04, nome, ha="center", va="top")
        else:  # coluna estreita demais para rótulo embaixo: nome dentro da área branca, com seta
            ax.annotate(nome, xy=(x + w, 0.97), xytext=(x + 0.08, 0.93), va="top", arrowprops={"arrowstyle": "->", "lw": 0.8})
        if alvo:
            posterior = w * h / evidence
        x += w
    print(f"{titulo} evidence = {evidence:.4f}, posterior = {posterior:.4f}")
    ax.set_title(f"{titulo}\nposterior = {posterior:.2f}", fontsize=22)
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.15, 1.02)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_31{letra}.svg", bbox_inches="tight")

assert abs(0.5 * 0.5 / (0.5 / 6 + 0.25) - 0.75) < 1e-12
