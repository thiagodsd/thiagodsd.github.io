# Figuras das seções "de uma variável a várias" e "teoria espectral" do post "informação e divergência"
# rodar de dentro de img/:
#   uv run -q --no-project --with numpy,scipy,matplotlib python -I ../assets/_plots/informacao-e-divergencia_multidimensional.py
# grava img/informacao-e-divergencia_{25,...,28,30}.svg e a 29 em dois arquivos, _29a.svg e _29b.svg; todo número do texto sai dos print
from pathlib import Path

import matplotlib
import numpy as np
from scipy.stats import chi2, norm

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Ellipse
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 16, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False, "axes.spines.right": False})
VERMELHO, CINZA, CLARO = "#c00", "0.45", "0.82"
rng = np.random.default_rng(0)


def elipse(ax, S, centro=(0, 0), r=1.0, **kw):
    """curva x^T S^{-1} x = r^2: semieixos r*sqrt(lambda_i) ao longo dos autovetores de S"""
    lam, Q = np.linalg.eigh(S)
    ang = np.degrees(np.arctan2(Q[1, 1], Q[0, 1]))
    ax.add_patch(Ellipse(centro, 2 * r * np.sqrt(lam[1]), 2 * r * np.sqrt(lam[0]), angle=ang, fill=False, **kw))


def eixos3d(ax):
    ax.xaxis.pane.fill = ax.yaxis.pane.fill = ax.zaxis.pane.fill = False
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.pane.set_edgecolor("0.85")
    ax.grid(False)


S2 = np.array([[1.0, 0.8], [0.8, 1.0]])

# ---------------------------------------------------------------- 25: a gaussiana de uma e de duas variáveis
print("== 25: gaussiana em 1D e em 2D")
print(f"P(|x - mu| <= sigma) em 1D = {norm.cdf(1) - norm.cdf(-1):.4f}")
lam2 = np.linalg.eigvalsh(S2)
print(f"Sigma 2x2 = {S2.tolist()}, autovalores {lam2.round(4)}, det = {np.linalg.det(S2):.2f}, pico da densidade = {1 / (2 * np.pi * np.sqrt(np.linalg.det(S2))):.4f}")
fig = plt.figure(figsize=(7, 9.5))
ax = fig.add_subplot(2, 1, 1)
x = np.linspace(-3.5, 3.5, 400)
ax.plot(x, norm.pdf(x), "k", lw=2)
ax.fill_between(x, norm.pdf(x), where=np.abs(x) <= 1, color=VERMELHO, alpha=0.75, lw=0)
ax.text(0, 0.12, "68.3%", ha="center", color="white", fontsize=14)
ax.set(xlabel="$x$", ylabel="densidade", title=r"uma variável: o intervalo $\mu \pm \sigma$")
ax = fig.add_subplot(2, 1, 2, projection="3d")
g = np.linspace(-3, 3, 80)
X, Y = np.meshgrid(g, g)
Si = np.linalg.inv(S2)
Z = np.exp(-0.5 * (Si[0, 0] * X**2 + 2 * Si[0, 1] * X * Y + Si[1, 1] * Y**2)) / (2 * np.pi * np.sqrt(np.linalg.det(S2)))
ax.plot_surface(X, Y, Z, cmap="Greys", alpha=0.85, linewidth=0, rstride=2, cstride=2, vmin=-0.05, vmax=Z.max())
ax.contour(X, Y, Z, levels=[np.exp(-2) * Z.max(), np.exp(-0.5) * Z.max()], zdir="z", offset=0, colors=[CINZA, VERMELHO], linewidths=2)
ax.set(xlabel="$x_1$", ylabel="$x_2$", zlabel="", zticks=[], title="duas variáveis: elipses de 1 e 2 desvios")
eixos3d(ax)
ax.view_init(elev=28, azim=-55)
fig.tight_layout()
fig.savefig("informacao-e-divergencia_25.svg")

# ---------------------------------------------------------------- 26: o elipsoide e a massa dentro dele
print("\n== 26: elipsoide de 1 desvio em 3D; massa dentro do elipsoide de k desvios")
S3 = np.array([[2.0, 0.8, 0.3], [0.8, 1.0, 0.2], [0.3, 0.2, 0.5]])
lam3, Q3 = np.linalg.eigh(S3)
print(f"Sigma 3x3 = {S3.tolist()}; autovalores {lam3.round(4)}; semieixos {np.sqrt(lam3).round(4)}; det = {np.linalg.det(S3):.4f}")
print(f"volume do elipsoide de 1 desvio = 4/3 pi sqrt(det) = {4 / 3 * np.pi * np.sqrt(np.linalg.det(S3)):.4f}")
for d_ in (1, 2, 3, 5, 10, 100):
    print(f"d = {d_:3d}: dentro de 1 desvio {chi2.cdf(1, d_):.4f}, 2 desvios {chi2.cdf(4, d_):.4f}, 3 desvios {chi2.cdf(9, d_):.4f}; raio típico sqrt(d) = {np.sqrt(d_):.2f}")
fig = plt.figure(figsize=(7, 10))
ax = fig.add_subplot(2, 1, 1, projection="3d")
u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 40), np.linspace(0, np.pi, 20))
esf = np.stack([np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)])
E = np.einsum("ij,jkl->ikl", Q3 @ np.diag(np.sqrt(lam3)), esf)
ax.plot_wireframe(*E, color=CINZA, lw=0.4, rstride=1, cstride=2)
for j in range(3):
    a = np.sqrt(lam3[j]) * Q3[:, j]
    ax.plot(*np.c_[-a, a], color=VERMELHO, lw=2.5)
lim = 1.6
ax.set(xlim=(-lim, lim), ylim=(-lim, lim), zlim=(-lim, lim), xlabel="$x_1$", ylabel="$x_2$", zlabel="$x_3$", title="elipsoide de 1 desvio em 3D")
ax.set_box_aspect((1, 1, 1))
eixos3d(ax)
ax = fig.add_subplot(2, 1, 2)
ds = np.arange(1, 31)
for k, c, ls in ((1, VERMELHO, "-"), (2, "k", "-"), (3, CINZA, "--")):
    ax.plot(ds, chi2.cdf(k**2, ds), color=c, ls=ls, lw=2, marker="o", ms=3, label=f"dentro de {k} desvio{'s' if k > 1 else ''}")
ax.set(xlabel="dimensão $d$", ylabel="massa de probabilidade", ylim=(0, 1.02))
ax.legend(fontsize=12, frameon=False)
fig.tight_layout()
fig.savefig("informacao-e-divergencia_26.svg")

# ---------------------------------------------------------------- 27: whitening
print("\n== 27: whitening com o fator de Cholesky")
L2 = np.linalg.cholesky(S2)
print(f"L = {L2.round(4).tolist()}; L L^T = {(L2 @ L2.T).round(4).tolist()}")
Xc = rng.multivariate_normal([0, 0], S2, 600)
W = np.linalg.solve(L2, Xc.T).T
print(f"covariância depois de L^-1: {np.cov(W.T).round(3).tolist()}")
pts = np.array([[1.0, 1.0], [1.0, -1.0], [-1.2, -0.6]])
mah = [np.sqrt(p @ np.linalg.solve(S2, p)) for p in pts]
wp = np.linalg.solve(L2, pts.T).T
for p, m, w in zip(pts, mah, wp):
    print(f"ponto {p}: euclidiana {np.linalg.norm(p):.3f}, Mahalanobis {m:.3f}; depois de L^-1 {w.round(3)}, euclidiana {np.linalg.norm(w):.3f}")
fig, axs = plt.subplots(1, 2, figsize=(7, 4))
for ax, dados, P_, tit, S_ in ((axs[0], Xc, pts, "antes", S2), (axs[1], W, wp, r"depois de $L^{-1}$", np.eye(2))):
    ax.plot(*dados.T, ".", color=CLARO, ms=3)
    elipse(ax, S_, (0, 0), 1, ec="k", lw=1.5)
    for (a, b), m in zip(P_, mah):
        ax.plot(a, b, "o", color=VERMELHO, ms=6)
        ax.annotate(f"{m:.2f}", (a, b), textcoords="offset points", xytext=(5, 4), fontsize=11, color=VERMELHO)
    ax.set(aspect="equal", xlim=(-3.3, 3.3), ylim=(-3.3, 3.3), title=tit, xticks=[-2, 0, 2], yticks=[-2, 0, 2])
fig.tight_layout()
fig.savefig("informacao-e-divergencia_27.svg")

# ---------------------------------------------------------------- 28: determinante como volume
print("\n== 28: o cubo unitário e A vezes o cubo")
A3 = np.linalg.cholesky(S3)
print(f"A = L (Cholesky da Sigma 3x3) = {A3.round(4).tolist()}; det A = {np.linalg.det(A3):.4f} = sqrt(det Sigma) = {np.sqrt(np.linalg.det(S3)):.4f}")
cubo = np.array([[i, j, k] for i in (0, 1) for j in (0, 1) for k in (0, 1)], float)
faces = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]
fig = plt.figure(figsize=(7, 6.5))
ax = fig.add_subplot(projection="3d")
for V_, cor, alfa in ((cubo, CLARO, 0.25), (cubo @ A3.T, VERMELHO, 0.35)):
    ax.add_collection3d(Poly3DCollection([V_[f] for f in faces], facecolor=cor, edgecolor="k", lw=0.8, alpha=alfa))
ax.set(xlim=(0, 1.5), ylim=(0, 1.5), zlim=(0, 1.5), xlabel="$x_1$", ylabel="$x_2$", zlabel="$x_3$",
       title=f"cubo (volume 1) e $A \\cdot$cubo (volume $\\det A = {np.linalg.det(A3):.2f}$)")
ax.set_box_aspect((1, 1, 1))
eixos3d(ax)
ax.view_init(elev=22, azim=-60)
fig.tight_layout()
fig.savefig("informacao-e-divergencia_28.svg")

# ---------------------------------------------------------------- 29: paraboloide e sela
print("\n== 29: z = x^T S x para S definida positiva e indefinida")
Sp = np.array([[2.0, 1.0], [1.0, 2.0]])
Sn = np.array([[1.0, 2.0], [2.0, 1.0]])
th = np.linspace(0, 2 * np.pi, 300)
for i, (S_, tit) in enumerate(((Sp, "definida positiva: paraboloide"), (Sn, "indefinida: sela"))):
    lam, Q = np.linalg.eigh(S_)
    print(f"{tit}: S = {S_.tolist()}, autovalores {lam.round(4)}, autovetores (colunas) {Q.round(4).tolist()}")
    fig = plt.figure(figsize=(7, 5.5))
    ax = fig.add_subplot(projection="3d")
    g = np.linspace(-1.6, 1.6, 50)
    X, Y = np.meshgrid(g, g)
    Z = S_[0, 0] * X**2 + 2 * S_[0, 1] * X * Y + S_[1, 1] * Y**2
    ax.plot_surface(X, Y, Z, color="0.75", alpha=0.55, linewidth=0.2, edgecolor="0.55", rstride=3, cstride=3)
    cx, cy = np.cos(th), np.sin(th)
    ax.plot(cx, cy, S_[0, 0] * cx**2 + 2 * S_[0, 1] * cx * cy + S_[1, 1] * cy**2, color=VERMELHO, lw=2.5)
    for j in range(2):
        for s in (1, -1):
            q = s * Q[:, j]
            ax.plot([q[0]], [q[1]], [lam[j]], "o", color="k", ms=6)
    ax.set(xlabel="$x_1$", ylabel="$x_2$", zlabel=r"$x^\top S x$", title=tit)
    eixos3d(ax)
    ax.view_init(elev=22, azim=-60 if i == 0 else -15)  # a sela de frente: sobe em (1, 1), desce em (1, -1)
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_29{'ab'[i]}.svg")

# ---------------------------------------------------------------- 30: S como soma de peças de posto 1
print("\n== 30: S = 3 q1 q1^T + 1 q2 q2^T")
lam, Q = np.linalg.eigh(Sp)
Q = Q[:, ::-1] * np.array([1, -1]); lam = lam[::-1]  # q1 = (1,1)/sqrt2 com lambda 3; q2 = (-1,1)/sqrt2 com lambda 1
Q[:, 0] *= np.sign(Q[0, 0])
P1, P2 = lam[0] * np.outer(Q[:, 0], Q[:, 0]), lam[1] * np.outer(Q[:, 1], Q[:, 1])
print(f"q1 = {Q[:, 0].round(4)}, q2 = {Q[:, 1].round(4)}; 3 q1 q1^T = {P1.round(4).tolist()}; 1 q2 q2^T = {P2.round(4).tolist()}; soma = {(P1 + P2).round(4).tolist()}")
v = np.array([1.0, 0.0])
print(f"v = (1, 0): 3 q1 q1^T v = {(P1 @ v).round(4)}, q2 q2^T v = {(P2 @ v).round(4)}, S v = {(Sp @ v).round(4)}")
fig, ax = plt.subplots(figsize=(7, 7))
c = np.c_[np.cos(th), np.sin(th)]
ax.plot(*c.T, color=CINZA, ls=":", lw=1.5)
ax.plot(*(c @ Sp.T).T, "k", lw=2)
for P_, lam_ in ((P1, 3), (P2, 1)):
    seg = c @ P_.T
    ax.plot(*seg.T, color=VERMELHO, lw=3, alpha=0.7)
for vec, cor, rot in ((P1 @ v, VERMELHO, r"$3\, u_1 u_1^\top v$"), (P2 @ v, VERMELHO, r"$u_2 u_2^\top v$"), (Sp @ v, "k", r"$S v$")):
    ax.annotate("", xy=vec, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=2, color=cor))
    ax.text(vec[0] + 0.05, vec[1] + 0.08, rot, color=cor, fontsize=14)
ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=1.5, color=CINZA))
ax.text(1.02, -0.2, "$v$", color=CINZA, fontsize=14)
ax.plot([P1 @ v @ [1, 0], (Sp @ v)[0]], [(P1 @ v)[1], (Sp @ v)[1]], color=CINZA, ls="--", lw=1)
ax.set(aspect="equal", xlim=(-3.2, 3.2), ylim=(-3.2, 3.2), xlabel="$x_1$", ylabel="$x_2$")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_30.svg")
