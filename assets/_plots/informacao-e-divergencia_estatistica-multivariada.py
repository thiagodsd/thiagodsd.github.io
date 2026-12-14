# Figuras e números da seção "estatística multivariada" do post "informação e divergência", com a amostra de 6 pontos
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib --with scipy python -I ../assets/_plots/informacao-e-divergencia_estatistica-multivariada.py
# grava img/informacao-e-divergencia_40a.svg, _40b.svg, _41.svg, _42a.svg e _42b.svg (um painel por imagem); todo número do texto sai dos print
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from scipy import stats

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 22, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False,
                     "axes.spines.right": False})
VERMELHO, CINZA = "#c00", "0.55"
rng = np.random.default_rng(0)

X = np.array([[2, 1], [-2, -1], [1, 2], [-1, -2], [1, -1], [-1, 1]], dtype=float)
S = np.cov(X.T, ddof=0)
assert np.allclose(S, [[2, 1], [1, 2]])
U1, U2 = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)

# 1. ddof: n ou n - 1
print("desvios de x1:", X[:, 0].tolist(), " soma", X[:, 0].sum(), " produto com (1,...,1):", X[:, 0] @ np.ones(6))
print("S com ddof 0:", S.tolist(), " com ddof 1:", np.cov(X.T, ddof=1).tolist())
R = np.corrcoef(X.T)
D = np.diag(np.sqrt(np.diag(S)))
assert np.allclose(D @ R @ D, S) and np.isclose(R[0, 1], 0.5) and np.isclose(np.corrcoef(X.T * 1.2)[0, 1], 0.5)
NSIM = 200_000
for n in (6,):
    amostras = rng.multivariate_normal([0, 0], S, size=(NSIM, n))
    dev = amostras - amostras.mean(axis=1, keepdims=True)
    ss = (dev[:, :, 0] ** 2).sum(axis=1)
    print(f"n = {n}, {NSIM} amostras da gaussiana com a S dos 6 pontos: média de S11 com ddof 0 = {ss.mean() / n:.3f}"
          f" (esperado {(n - 1) / n * 2:.3f}), com ddof 1 = {ss.mean() / (n - 1):.3f}")
    assert abs(ss.mean() / (n - 1) - 2) < 0.02
# n = 2: um ponto (xa, xb) do plano, a média é a projeção na diagonal, o desvio fica na reta perpendicular
x2 = np.array([3.0, 1.0])
media = x2.mean()
desvio = x2 - media
print(f"n = 2, amostra {x2.tolist()}: média {media}, desvio {desvio.tolist()}, |desvio|^2 = {desvio @ desvio:.0f},"
      f" estimativa ddof 0 = {desvio @ desvio / 2:.0f}, ddof 1 = {desvio @ desvio / 1:.0f}")
ns = np.arange(2, 21)
m0, m1 = [], []
for n in ns:
    a = rng.normal(0, np.sqrt(2), size=(50_000, n))
    q = ((a - a.mean(axis=1, keepdims=True)) ** 2).sum(axis=1)
    m0.append(q.mean() / n)
    m1.append(q.mean() / (n - 1))

fig1, ax1 = plt.subplots(figsize=(7, 6.4))  # as alturas 1.15 : 1 do antigo painel duplo de 7 x 12
fig2, ax2 = plt.subplots(figsize=(7, 5.6))
sorteio = rng.normal(0, 1, size=(400, 2))
ax1.scatter(*sorteio.T, s=8, color="0.75", zorder=1)
t = np.linspace(-4, 4, 2)
ax1.plot(t, t, color="k", lw=1.2)
ax1.plot(t, -t + 2 * media, color=CINZA, lw=1, ls="--")
ax1.annotate("", xy=(media, media), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="k", lw=2))
ax1.annotate("", xy=x2, xytext=(media, media), arrowprops=dict(arrowstyle="-|>", color=VERMELHO, lw=2.5))
ax1.scatter(*x2, s=110, color="k", zorder=4)
ax1.text(x2[0] + 0.15, x2[1] - 0.45, "$(3, 1)$")
ax1.text(1.0, 2.6, r"$(\bar{x}, \bar{x})$")
ax1.text(2.75, 1.75, "desvio", color=VERMELHO, fontsize=19)
ax1.text(-3.8, -3.3, r"$x_a = x_b$", fontsize=19)
ax1.set(xlim=(-4, 4), ylim=(-4, 4), aspect="equal", xlabel="$x_a$", ylabel="$x_b$", xticks=[-3, 0, 3], yticks=[-3, 0, 3])
ax2.plot(ns, (ns - 1) / ns * 2, color=VERMELHO, lw=1.5)
ax2.scatter(ns, m0, s=40, color=VERMELHO, zorder=3)
ax2.axhline(2, color="k", lw=1.5)
ax2.scatter(ns, m1, s=40, color="k", zorder=3)
ax2.text(20, 2.07, "divide por $n - 1$", ha="right", fontsize=19)
ax2.text(20, 1.6, "divide por $n$", ha="right", color=VERMELHO, fontsize=19)
ax2.set(xlabel="$n$", ylabel=r"média da estimativa", ylim=(0.9, 2.3), xticks=[2, 6, 10, 15, 20])
for fig, letra in ((fig1, "a"), (fig2, "b")):
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_40{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# 2. Spearman: Pearson nos postos
rs = stats.spearmanr(X[:, 0], X[:, 1]).statistic
cubo = X[:, 1] ** 3
print(f"Pearson {R[0, 1]:.3f}, Spearman {rs:.3f}; com x2 ao cubo {cubo.tolist()}: Pearson "
      f"{stats.pearsonr(X[:, 0], cubo).statistic:.3f}, Spearman {stats.spearmanr(X[:, 0], cubo).statistic:.3f}")
assert np.isclose(stats.spearmanr(X[:, 0], cubo).statistic, rs)
rho = np.linspace(0, 1, 100_001)
gap = rho - 6 / np.pi * np.arcsin(rho / 2)
print(f"normal bivariada com rho 0.5: Spearman = {6 / np.pi * np.arcsin(0.25):.3f}; maior diferença {gap.max():.4f} em rho = {rho[gap.argmax()]:.3f}")

# 3. Mahalanobis com o segundo autovalor encolhendo
TESTE = np.array([[2, 2], [2, -2]], dtype=float)
ang = np.linspace(0, 2 * np.pi, 400)
circ = np.array([np.cos(ang), np.sin(ang)])
fig, ax = plt.subplots(figsize=(7.5, 7.5))
LAMS = (1, 0.25, 0.04)
for lam2, estilo in zip(LAMS, ("-", "--", ":")):
    Sl = 3 * np.outer(U1, U1) + lam2 * np.outer(U2, U2)
    d = [float(np.sqrt(x @ np.linalg.solve(Sl, x))) for x in TESTE]
    y2 = TESTE[1] @ U2
    assert np.isclose(d[1] ** 2, y2**2 / lam2) and np.isclose(d[0] ** 2, 8 / 3)
    Lc = np.linalg.cholesky(Sl)
    z = np.linalg.solve(Lc, TESTE[1])  # Cholesky: resolve L z = x, sem inverter a matriz
    assert np.isclose(z @ z, d[1] ** 2)
    print(f"lambda2 = {lam2}: Mahalanobis de (2, 2) = {d[0]:.2f}, de (2, -2) = {d[1]:.2f} (y2 = {y2:.2f})")
    e = np.sqrt(3) * np.outer(U1, circ[0]) + np.sqrt(lam2) * np.outer(U2, circ[1])
    ax.plot(*e, color="k", lw=1.5, ls=estilo, label=fr"$\lambda_2 = {lam2}$")
ax.scatter(*X.T, s=70, color=CINZA, zorder=3)
for x, lbl in zip(TESTE, ("1.63", "2.83, 5.66, 14.1")):
    ax.scatter(*x, s=140, color=VERMELHO, zorder=4)
    ax.annotate(lbl, x, textcoords="offset points", xytext=(-30, 14) if x[1] > 0 else (-150, -34), color=VERMELHO, fontsize=19)
ax.legend(loc="upper left", fontsize=18, frameon=False)
ax.set(xlim=(-3.2, 3.2), ylim=(-3.2, 3.2), aspect="equal", xlabel="$x_1$", ylabel="$x_2$")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_41.svg", bbox_inches="tight")
plt.close(fig)
c = 0.25
print(f"ridge c = {c} com lambda2 = 0.04: Mahalanobis de (2, -2) = {np.sqrt(8 / (0.04 + c)):.2f}; teto de 1/lambda: {1 / c:.0f}")

# 4. dados faltantes: x1 some em +-(2, 1), x2 some em +-(1, -1)
obs1 = np.array([False, False, True, True, True, True])  # x1 observado
obs2 = np.array([True, True, True, True, False, False])  # x2 observado
ambos = obs1 & obs2
for m in (obs1, obs2, ambos):
    assert np.allclose(X[m].mean(axis=0), 0)  # cada subconjunto tem média zero: a conta fica só nos produtos
M = np.array([[np.mean(X[obs1, 0] ** 2), np.mean(X[ambos, 0] * X[ambos, 1])],
              [np.mean(X[ambos, 0] * X[ambos, 1]), np.mean(X[obs2, 1] ** 2)]])
assert np.allclose(M, [[1, 2], [2, 2.5]])
lam, V = np.linalg.eigh(M)
print(f"por pares: M = {M.tolist()}, correlação {M[0, 1] / np.sqrt(M[0, 0] * M[1, 1]):.3f}, det {np.linalg.det(M):.2f},"
      f" autovalores {np.round(lam, 3).tolist()}, autovetor do negativo {np.round(V[:, 0], 3).tolist()}")
try:
    np.linalg.cholesky(M)
    raise AssertionError("Cholesky não devia funcionar")
except np.linalg.LinAlgError:
    print("Cholesky de M: falha")
Cc = X[ambos].T @ X[ambos] / ambos.sum()
print(f"só linhas completas {X[ambos].tolist()}: {Cc.tolist()}, det {np.linalg.det(Cc):.0f}")
EPS = 0.1
cr = EPS - lam[0]
Mr = M + cr * np.eye(2)
mtr = np.trace(M) / 2
alfa = (EPS - lam[0]) / (mtr - lam[0])
Mlw = alfa * mtr * np.eye(2) + (1 - alfa) * M
Mp = V @ np.diag(np.maximum(lam, EPS)) @ V.T
for nome, A in (("ridge", Mr), ("Ledoit-Wolf", Mlw), ("piso", Mp)):
    la = np.linalg.eigvalsh(A)
    assert np.isclose(la[0], EPS)
    np.linalg.cholesky(A)
    print(f"{nome}: autovalores {np.round(la, 3).tolist()}, diagonal {np.round(np.diag(A), 3).tolist()},"
          f" fora da diagonal {A[0, 1]:.3f}, traço {np.trace(A):.3f}")
print(f"ridge soma c = {cr:.3f}; Ledoit-Wolf: m = {mtr}, alfa = {alfa:.3f}; piso eps = {EPS}")
v = V[:, 0]
print(f"variância que M dá à combinação {np.round(v, 3).tolist()}: {v @ M @ v:.3f}")

th = np.linspace(0, np.pi, 721)
dirs = np.array([np.cos(th), np.sin(th)])
fig1, ax1 = plt.subplots(figsize=(7, 6.4))
fig2, ax2 = plt.subplots(figsize=(7, 5.6))
for A, cor, estilo, rot in ((M, VERMELHO, "-", "por pares"), (Mr, "k", "-", "ridge"),
                            (Mlw, "0.35", "--", "Ledoit-Wolf"), (Mp, CINZA, ":", "piso")):
    q = np.einsum("ij,ik,kj->j", dirs, A, dirs)
    ax2.plot(np.degrees(th), q, color=cor, ls=estilo, lw=2, label=rot)
    phi = np.linspace(0, 2 * np.pi, 4001)
    dd = np.array([np.cos(phi), np.sin(phi)])
    qq = np.einsum("ij,ik,kj->j", dd, A, dd)
    r = np.where(qq > 0, 1 / np.sqrt(np.where(qq > 0, qq, 1)), np.nan)  # x'Ax = 1 só onde a forma é positiva
    r[r > 6] = np.nan
    ax1.plot(r * dd[0], r * dd[1], color=cor, ls=estilo, lw=2, label=rot)
ax1.legend(fontsize=17, frameon=False, loc="upper right")  # a imagem sozinha precisa dizer qual curva é qual
ax1.set(xlim=(-3.5, 3.5), ylim=(-3.5, 3.5), aspect="equal", xlabel="$x_1$", ylabel="$x_2$", xticks=[-3, 0, 3], yticks=[-3, 0, 3])
ax2.axhline(0, color="0.8", lw=1, zorder=0)
ax2.legend(fontsize=17, frameon=False, loc="upper left", ncol=2)
ax2.set(xlabel=r"direção $\theta$ (graus)", ylabel=r"$v^\top A v$", xticks=[0, 45, 90, 135, 180], ylim=(-1, 6.5))
for fig, letra in ((fig1, "a"), (fig2, "b")):
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_42{letra}.svg", bbox_inches="tight")
    plt.close(fig)
