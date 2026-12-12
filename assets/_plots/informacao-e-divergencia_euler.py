# Curvas de Euler de duas matrizes de correlação (8 variáveis) e a área entre elas.
from itertools import combinations
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
n_obs, p = 300, 8
# P: dois blocos de 4 variáveis movidos por dois fatores latentes (r esperado = 1/(1+0.25) = 0.8 dentro do bloco)
f = rng.normal(size=(n_obs, 2))
XP = np.repeat(f, 4, axis=1) + 0.5 * rng.normal(size=(n_obs, p))
XQ = rng.normal(size=(n_obs, p))  # Q: variáveis independentes, sem estrutura
RP, RQ = np.abs(np.corrcoef(XP.T)), np.abs(np.corrcoef(XQ.T))

def contribuicoes(R):
    # cada clique S com |S| >= 2 existe enquanto t <= min |r_ij| em S; contribui (-1)^(|S|-1)
    return [(min(R[i, j] for i, j in combinations(S, 2)), (-1) ** (k - 1))
            for k in range(2, p + 1) for S in combinations(range(p), k)]

def chi(contrib, t):
    return p + sum(s for v, s in contrib if v >= t)  # p vértices sempre presentes

cP, cQ = contribuicoes(RP), contribuicoes(RQ)
# chi é constante em cada intervalo (b_i, b_{i+1}] entre valores de corte consecutivos
b = np.unique(np.clip([0.0, 1.0] + [v for v, _ in cP + cQ], 0, 1))
area = sum((b1 - b0) * abs(chi(cP, b1) - chi(cQ, b1)) for b0, b1 in zip(b[:-1], b[1:]))
t = np.linspace(0, 1, 2001)
yP = np.array([chi(cP, x) for x in t]); yQ = np.array([chi(cQ, x) for x in t])
riemann = np.mean(np.abs(yP - yQ))  # conferência numérica da integral em [0, 1]

print(f"|r| intra-bloco em P: min {min(RP[i, j] for i, j in combinations(range(4), 2)):.3f}, "
      f"max entre blocos {RP[:4, 4:].max():.3f}; max |r| em Q: {RQ[np.triu_indices(p, 1)].max():.3f}")
print(f"chi_P(0) = {chi(cP, 0.0)}, chi_Q(0) = {chi(cQ, 0.0)}, chi_P(1) = {chi(cP, 1.0)}, chi_Q(1) = {chi(cQ, 1.0)}")
print(f"chi_P(0.5) = {chi(cP, 0.5)}, chi_Q(0.5) = {chi(cQ, 0.5)}")
print(f"area exata = {area:.4f}; Riemann (2001 pontos) = {riemann:.4f}")

from pathlib import Path
from matplotlib import font_manager
for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 16, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True})
fig, ax = plt.subplots(figsize=(7, 5))
ax.step(t, yP, where="post", color="k", label="P: dois blocos")
ax.step(t, yQ, where="post", color="0.55", label="Q: sem estrutura")
ax.fill_between(t, yP, yQ, step="post", alpha=0.2, color="#c00", label=f"área = {area:.2f}")
ax.set_xlabel("limiar $t$ (aresta se $|r_{ij}| \\geq t$)")
ax.set_ylabel(r"$\chi(t)$")
ax.legend(loc="lower right")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_8.svg")
