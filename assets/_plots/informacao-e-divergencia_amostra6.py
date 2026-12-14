# Figuras da seção "de uma variável a várias" do post "informação e divergência", todas com a mesma amostra de 6 pontos
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib --with scipy python -I ../assets/_plots/informacao-e-divergencia_amostra6.py
# grava img/informacao-e-divergencia_33a.svg e _33b.svg a _37a.svg e _37b.svg, um painel por arquivo; todo número do texto sai dos print
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import Polygon
from scipy import stats

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 22, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False,
                     "axes.spines.right": False})
VERMELHO, CINZA = "#c00", "0.55"

# a amostra: 6 desvios em torno da média zero, escolhidos para a covariância sair inteira
X = np.array([[2, 1], [-2, -1], [1, 2], [-1, -2], [1, -1], [-1, 1]], dtype=float)
S = X.T @ X / len(X)  # covariância (divide por n: a amostra é a população inteira)
assert np.allclose(S, [[2, 1], [1, 2]])
print("Sigma =", S.tolist(), " det =", np.linalg.det(S))
for d in X[[0, 4]]:
    print("produto externo de", d, "=", np.outer(d, d).tolist())

# 1. combinações lineares: a soma e a diferença
for nome, a in (("x1 + x2", np.array([1, 1])), ("x1 - x2", np.array([1, -1]))):
    v = X @ a
    print(f"{nome}: valores {v.tolist()}, variância {np.mean(v**2):.0f} = a'Sa = {a @ S @ a:.0f}")
    assert np.isclose(np.mean(v**2), a @ S @ a)
N = np.array([[1, 2], [2, 1]])  # não exemplo: simétrica, diagonal positiva, mas não é covariância
print("não exemplo: a'Na com a = (1, -1):", np.array([1, -1]) @ N @ np.array([1, -1]))

fig1, ax1 = plt.subplots(figsize=(7, 6.8))
fig2, ax2 = plt.subplots(figsize=(7, 2.5))
t = np.linspace(-3.4, 3.4, 2)
ax1.plot(t, t, color=VERMELHO, lw=2)
ax1.plot(t, -t, color="k", lw=1.2, ls="--")
ax1.scatter(*X.T, s=110, color="k", zorder=3)
for x, y in X:
    ax1.annotate(f"$({x:.0f}, {y:.0f})$", (x, y), textcoords="offset points", xytext=(8, 6), fontsize=17)
ax1.text(2.6, 3.2, "$x_1 + x_2$", color=VERMELHO)
ax1.text(1.5, -2.9, "$x_1 - x_2$")
ax1.set(xlim=(-3.4, 3.4), ylim=(-3.4, 3.4), xlabel="$x_1$", ylabel="$x_2$", aspect="equal")
for linha, (a, cor, rot) in enumerate(((np.array([1, 1]), VERMELHO, "$x_1 + x_2$"), (np.array([1, -1]), "k", "$x_1 - x_2$"))):
    v = X @ a
    y0 = 1 - linha
    ax2.axhline(y0, color="0.85", lw=1, zorder=0)
    for val in np.unique(v):
        k = int(np.sum(v == val))
        ax2.scatter([val] * k, y0 + 0.18 * np.arange(k), s=90, color=cor, zorder=3)
    ax2.text(-4.4, y0, rot, color=cor, va="center", ha="right")
    ax2.text(4.4, y0, f"var {np.mean(v**2):.0f}", color=cor, va="center")
ax2.set(xlim=(-4, 4), ylim=(-0.5, 1.8), yticks=[])
ax2.spines["left"].set_visible(False)
for fig, letra in ((fig1, "a"), (fig2, "b")):
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_33{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# 2. whitening e Mahalanobis
L = np.linalg.cholesky(S)
Li = np.linalg.inv(L)
Si = np.linalg.inv(S)
print("L =", np.round(L, 3).tolist(), " Sigma^-1 =", np.round(Si * 3, 3).tolist(), "/ 3")
maha = lambda x: float(np.sqrt(x @ Si @ x))
padr = lambda x: float(np.linalg.norm(x / np.sqrt(np.diag(S))))  # cada variável dividida pelo seu desvio
for x in X[[0, 2, 4]]:
    print(f"ponto {x}: euclidiana {np.linalg.norm(x):.3f}, padronizada {padr(x):.3f}, Mahalanobis {maha(x):.3f}")
TESTE = np.array([[2, 2], [2, -2]], dtype=float)
for x in TESTE:
    print(f"teste {x}: euclidiana {np.linalg.norm(x):.3f}, padronizada {padr(x):.3f}, Mahalanobis {maha(x):.3f}, z = {np.round(Li @ x, 3)}")
Z = X @ Li.T
assert np.allclose(Z.T @ Z / len(Z), np.eye(2))  # depois do whitening, covariância identidade

ang = np.linspace(0, 2 * np.pi, 400)
circ = np.array([np.cos(ang), np.sin(ang)])
for letra, pts, tst, titulo, M, rx, ry in (("a", X, TESTE, "$x$", L, "$x_1$", "$x_2$"),
                                            ("b", Z, TESTE @ Li.T, "$z = L^{-1} x$", np.eye(2), "$z_1$", "$z_2$")):
    fig, ax = plt.subplots(figsize=(6.5, 6.6))
    ell = M @ circ * np.sqrt(2)
    ax.plot(*ell, color="k", lw=1.2)
    r = np.linalg.norm(tst[0])
    ax.plot(r * circ[0], r * circ[1], color=CINZA, lw=1, ls=":")
    ax.scatter(*pts.T, s=90, color="k", zorder=3)
    for p, m in zip(tst, TESTE):
        ax.scatter(*p, s=140, color=VERMELHO, zorder=4)
        ax.annotate(f"{maha(m):.2f}", p, textcoords="offset points", xytext=(10, -4), color=VERMELHO, fontsize=20)
    ax.set(xlim=(-3.4, 3.4), ylim=(-3.4, 3.4), aspect="equal", title=titulo, xlabel=rx, ylabel=ry)
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_34{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# 3. a gaussiana: uma variável em cima, a dos 6 pontos embaixo
pico = 1 / (2 * np.pi * np.sqrt(np.linalg.det(S)))
dens = lambda x: pico * np.exp(-0.5 * maha(x) ** 2)
print(f"pico {pico:.4f}; densidade em (2, 2) {dens(TESTE[0]):.4f}, em (2, -2) {dens(TESTE[1]):.4f}, razão {dens(TESTE[0]) / dens(TESTE[1]):.1f}")
print(f"massa de mu +- sigma em 1D: {stats.norm.cdf(1) - stats.norm.cdf(-1):.3f}")
fig, ax = plt.subplots(figsize=(8, 6))
u = np.linspace(-3.5, 3.5, 400)
ax.plot(u, stats.norm.pdf(u), color="k", lw=1.5)
m = np.abs(u) <= 1
ax.fill_between(u[m], stats.norm.pdf(u[m]), color=VERMELHO, alpha=0.8, lw=0)
ax.text(0, 0.12, "68.3%", ha="center", color="white")
ax.set(xlabel="$x$", ylabel="densidade", yticks=[0, 0.2, 0.4])
fig.savefig("informacao-e-divergencia_35a.svg", bbox_inches="tight")
plt.close(fig)
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(projection="3d")
g = np.linspace(-4, 4, 45)
G1, G2 = np.meshgrid(g, g)
P = pico * np.exp(-0.5 * np.einsum("...i,ij,...j->...", np.dstack([G1, G2]), Si, np.dstack([G1, G2])))
ax.plot_surface(G1, G2, P, cmap="Greys", alpha=0.85, linewidth=0, vmin=-0.02, vmax=pico, zorder=2)
ax.computed_zorder = False
for k, cor in ((2, "0.3"), (1, VERMELHO)):  # elipse de k desvios: no chão e na altura em que corta o sino
    e = L @ circ * k
    ax.plot(e[0], e[1], 0 * e[0], color=cor, lw=2, zorder=1)
    ax.plot(e[0], e[1], np.full_like(e[0], pico * np.exp(-k**2 / 2)), color=cor, lw=3, zorder=5)
ax.set(xlabel="$x_1$", ylabel="$x_2$", xticks=[-3, 0, 3], yticks=[-3, 0, 3], zticks=[], zlim=(0, pico))
ax.xaxis.pane.fill = ax.yaxis.pane.fill = ax.zaxis.pane.fill = False
ax.grid(False)
ax.view_init(elev=28, azim=-55)
fig.savefig("informacao-e-divergencia_35b.svg", bbox_inches="tight")
plt.close(fig)

# 4. o determinante é um volume: mesmas variâncias, correlação 0.5 contra 0.95
for letra, rho in (("a", 0.5), ("b", 0.95)):
    fig, ax = plt.subplots(figsize=(6.5, 6.6))
    Sr = np.array([[2, 2 * rho], [2 * rho, 2]])
    Lr = np.linalg.cholesky(Sr)
    quad = np.array([[0, 0], [1, 0], [1, 1], [0, 1]]).T
    ax.add_patch(Polygon(quad.T, closed=True, facecolor="0.85", edgecolor="k", lw=1))
    ax.add_patch(Polygon((Lr @ quad).T, closed=True, facecolor=VERMELHO, alpha=0.55, edgecolor=VERMELHO, lw=1.5))
    ax.plot(*circ, color=CINZA, lw=1, ls=":")
    ax.plot(*(Lr @ circ), color=VERMELHO, lw=1.5)
    print(f"rho = {rho}: det Sigma = {np.linalg.det(Sr):.3f}, área do paralelogramo = det L = {np.linalg.det(Lr):.3f}, "
          f"área da elipse = {np.pi * np.linalg.det(Lr):.2f}, h = {0.5 * np.log((2 * np.pi * np.e) ** 2 * np.linalg.det(Sr)):.3f} nats")
    ax.set(xlim=(-2.2, 2.6), ylim=(-2.2, 2.6), aspect="equal", xlabel="$x_1$", ylabel="$x_2$",
           title=rf"$\rho = {rho}$, $\det L = {np.linalg.det(Lr):.2f}$")
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_36{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# 5. muitas dimensões: massa dentro de k desvios e a casca
for d in (1, 2, 3, 5, 10, 100):
    print(f"d = {d}: " + ", ".join(f"{stats.chi2.cdf(k**2, d):.4f}" for k in (1, 2, 3)))
lo, hi = stats.chi.ppf([0.025, 0.975], 100)
print(f"d = 100: |z| médio {stats.chi.mean(100):.3f}, desvio {stats.chi.std(100):.3f}, 95% entre {lo:.2f} e {hi:.2f}; "
      f"P(|z| <= 3) = {stats.chi.cdf(3, 100):.1e}")
fig1, ax1 = plt.subplots(figsize=(8, 5))
fig2, ax2 = plt.subplots(figsize=(8, 5))
ds = np.arange(1, 31)
for k, cor, ls in ((1, VERMELHO, "-"), (2, "k", "-"), (3, CINZA, "--")):
    ax1.plot(ds, stats.chi2.cdf(k**2, ds), color=cor, ls=ls, lw=2, label=f"{k} desvio" + ("s" if k > 1 else ""))
ax1.set(xlabel="dimensão $d$", ylabel="massa dentro", ylim=(0, 1.02))
ax1.legend(frameon=False, fontsize=18)
r = np.linspace(0, 13, 500)
ax2.plot(r, stats.chi.pdf(r, 2), color="k", lw=2)
ax2.plot(r, stats.chi.pdf(r, 100), color=VERMELHO, lw=2)
ax2.text(1.9, 0.6, "$d = 2$")
ax2.text(10.9, 0.5, "$d = 100$", color=VERMELHO)
ax2.set(xlabel=r"distância ao centro $\Vert z \Vert$", ylabel="densidade")
for fig, letra in ((fig1, "a"), (fig2, "b")):
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_37{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# 6. entropia e KL: a amostra contra as mesmas variâncias sem correlação
Q = np.diag(np.diag(S))
h = lambda C: 0.5 * np.log((2 * np.pi * np.e) ** len(C) * np.linalg.det(C))
kl = 0.5 * (np.trace(np.linalg.inv(Q) @ S) - 2 + np.log(np.linalg.det(Q) / np.linalg.det(S)))
lam = np.linalg.eigvals(np.linalg.inv(Q) @ S)
print(f"h(amostra) = {h(S):.3f}, h(sem correlação) = {h(Q):.3f}, diferença {h(Q) - h(S):.4f}")
print(f"KL(amostra || sem correlação) = {kl:.4f}; autovalores {np.sort(lam)}; parcelas {np.round(0.5 * (np.sort(lam) - np.log(np.sort(lam)) - 1), 4)}")
print(f"-1/2 ln(1 - rho^2) com rho = 0.5: {-0.5 * np.log(0.75):.4f}")
assert np.isclose(kl, -0.5 * np.log(0.75)) and np.isclose(kl, 0.5 * np.sum(lam - np.log(lam) - 1))

# 7. correlação é cosseno
c1, c2 = X[:, 0], X[:, 1]
cos = c1 @ c2 / (np.linalg.norm(c1) * np.linalg.norm(c2))
print(f"vetores {c1.tolist()} e {c2.tolist()}: produto {c1 @ c2:.0f}, normas^2 {c1 @ c1:.0f} e {c2 @ c2:.0f}, "
      f"cosseno {cos:.2f}, ângulo {np.degrees(np.arccos(cos)):.0f} graus")
u, v = np.array([-1.0, 0, 1]), np.array([1.0, 0, 1])
v -= v.mean()
print(f"não exemplo y = x^2: x {u.tolist()}, y centrado {np.round(v, 3).tolist()}, produto {u @ v:.3f}")
R = np.array([[1, 0.9, 0.9], [0.9, 1, -0.9], [0.9, -0.9, 1]])
print(f"tabela impossível: autovalores {np.round(np.linalg.eigvalsh(R), 3)}, ângulo de 0.9 = {np.degrees(np.arccos(0.9)):.1f}, "
      f"de -0.9 = {np.degrees(np.arccos(-0.9)):.1f}")
