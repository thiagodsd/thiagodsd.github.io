# Figuras da seção "teoria espectral" do post "informação e divergência", com a amostra de 6 pontos de "de uma variável a várias"
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib python -I ../assets/_plots/informacao-e-divergencia_espectral.py
# grava img/informacao-e-divergencia_38a.svg, _38b.svg, _39a.svg e _39b.svg, um painel por arquivo; todo número do texto sai dos print
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 22, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False,
                     "axes.spines.right": False})
VERMELHO, CINZA = "#c00", "0.55"

X = np.array([[2, 1], [-2, -1], [1, 2], [-1, -2], [1, -1], [-1, 1]], dtype=float)
S = X.T @ X / len(X)
N = np.array([[1.0, 2.0], [2.0, 1.0]])  # o não exemplo de "de uma variável a várias"
lam, U = np.linalg.eigh(S)
lam, U = lam[::-1], U[:, ::-1] * np.array([1, -1])  # maior primeiro; u1 = (1, 1)/sqrt2, u2 = (-1, 1)/sqrt2
print("autovalores", lam, "autovetores (colunas)", np.round(U, 4).tolist())
assert np.allclose(U @ np.diag(lam) @ U.T, S)

# girar os eixos: coordenadas dos 6 pontos na base dos autovetores
Y = X @ U
print("coordenadas giradas", np.round(Y, 3).tolist())
print("covariância girada", np.round(Y.T @ Y / len(Y), 6).tolist())
for v in ([1, 0], [2, 1], [1, 1], [1, -1]):
    v = np.array(v, float)
    print(f"S {v} = {S @ v}; Rayleigh = {v @ S @ v / (v @ v):.2f}; pesos {np.round((U.T @ v) ** 2 / (v @ v), 2)}")
for nome, M in (("S", S), ("N", N)):
    print(nome, "autovalores", np.linalg.eigvalsh(M))
R90 = np.array([[0, -1], [1, 0]])
print("rotação de 90 graus: autovalores", np.linalg.eigvals(R90))

# traço, determinante e funções de matriz
print(f"traço {np.trace(S)} = {lam.sum()}, det {np.linalg.det(S):.3f} = {lam.prod():.3f}")
f = lambda g: U @ np.diag(g(lam)) @ U.T
raiz, inv, log = f(np.sqrt), f(lambda l: 1 / l), f(np.log)
print("S^1/2", np.round(raiz, 3).tolist(), " S^-1", np.round(inv, 3).tolist(), " ln S", np.round(log, 3).tolist(), "traço", round(np.trace(log), 3))
assert np.allclose(raiz @ raiz, S) and np.allclose(inv, np.linalg.inv(S))
L = np.linalg.cholesky(S)
print(f"2 sum ln L_ii = {2 * np.log(np.diag(L)).sum():.4f}, ln 3 = {np.log(3):.4f}")
print("raiz entrada a entrada ao quadrado", np.round(np.sqrt(S) @ np.sqrt(S), 2).tolist())

# lei de inércia
C = np.array([[1.0, 1.0], [0.0, 2.0]])
for nome, M in (("S", S), ("N", N)):
    T = C.T @ M @ C
    print(f"C'{nome}C = {T.tolist()}, autovalores {np.round(np.linalg.eigvalsh(T), 2)}")

# autovalores generalizados: Sigma_P = S, Sigma_Q = 2 I (a gaussiana sem correlação de "de uma variável a várias")
Q = 2 * np.eye(2)
Lq = np.linalg.cholesky(Q)
W = np.linalg.inv(Lq) @ S @ np.linalg.inv(Lq).T
print("Q^-1/2 S Q^-1/2 =", W.tolist(), "autovalores", np.linalg.eigvalsh(W))

# componentes principais e Pitágoras
proj = Y[:, 0]
resid = Y[:, 1]
print(f"projeções em u1 {np.round(proj, 2).tolist()}; soma dos quadrados: total {np.sum(X**2):.0f}, "
      f"na reta {np.sum(proj**2):.0f}, distâncias {np.sum(resid**2):.0f}; fração {lam[0] / lam.sum():.2f}")
X10 = X * np.array([10, 1])  # x1 medido em outra unidade (x 10)
S10 = X10.T @ X10 / len(X10)
l10, U10 = np.linalg.eigh(S10)
u10 = U10[:, -1] * np.sign(U10[0, -1])
print(f"x1 x 10: Sigma {S10.tolist()}, PC1 {np.round(u10, 3)}, ângulo {np.degrees(np.arctan2(u10[1], u10[0])):.1f} graus, "
      f"fração {l10[-1] / l10.sum():.3f}")
D = np.diag(1 / np.sqrt(np.diag(S10)))
print("correlação de x1 x 10 e x2:", np.round(D @ S10 @ D, 3).tolist())

ang = np.linspace(0, 2 * np.pi, 400)
circ = np.array([np.cos(ang), np.sin(ang)])

# figura 8: girar os eixos
fig, ax = plt.subplots(figsize=(6.5, 6.6))
ax.plot(*(U @ np.diag(np.sqrt(lam)) @ circ), color="k", lw=1.2)
ax.scatter(*X.T, s=90, color="k", zorder=3)
for j, rot in ((0, r"$\sqrt{3}\,u_1$"), (1, r"$u_2$")):
    a = np.sqrt(lam[j]) * U[:, j]
    ax.annotate("", xy=a, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=VERMELHO, lw=2.5, mutation_scale=22))
    ax.text(*(a * 1.15 + np.array([0.1, 0.05 if j == 0 else 0.25])), rot, color=VERMELHO)
ax.set(xlim=(-3, 3), ylim=(-3, 3), aspect="equal", xlabel="$x_1$", ylabel="$x_2$", title="var 2 e 2, cov 1")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_38a.svg", bbox_inches="tight")
plt.close(fig)
fig, ax = plt.subplots(figsize=(6.5, 6.6))
ax.plot(np.sqrt(lam[0]) * circ[0], np.sqrt(lam[1]) * circ[1], color="k", lw=1.2)
ax.scatter(*Y.T, s=90, color="k", zorder=3)
for j in (0, 1):
    a = np.sqrt(lam[j]) * np.eye(2)[j]
    ax.annotate("", xy=a, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=VERMELHO, lw=2.5, mutation_scale=22))
ax.set(xlim=(-3, 3), ylim=(-3, 3), aspect="equal", xlabel="$y_1$", ylabel="$y_2$", title="var 3 e 1, cov 0")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_38b.svg", bbox_inches="tight")
plt.close(fig)

# figura 9: componentes principais, e o não exemplo da unidade
fig, ax = plt.subplots(figsize=(9, 6.9))
t = np.linspace(-3, 3, 2)
ax.plot(t * U[0, 0], t * U[1, 0], color=VERMELHO, lw=2)
for p, y1 in zip(X, proj):
    pe = y1 * U[:, 0]
    ax.plot([p[0], pe[0]], [p[1], pe[1]], color=CINZA, lw=1.2, ls="--")
    ax.scatter(*pe, s=40, color=VERMELHO, zorder=4)
ax.scatter(*X.T, s=90, color="k", zorder=3)
ax.set(xlim=(-2.6, 2.6), ylim=(-2.6, 2.6), aspect="equal", xlabel="$x_1$", ylabel="$x_2$")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_39a.svg", bbox_inches="tight")
plt.close(fig)
fig, ax = plt.subplots(figsize=(9, 3.1))
ax.scatter(*X10.T, s=70, color="k", zorder=3)
t = np.linspace(-22, 22, 2)
ax.plot(t * u10[0], t * u10[1], color=VERMELHO, lw=2)
ax.set(xlim=(-22, 22), ylim=(-3, 3), aspect="equal", xlabel=r"$10\,x_1$", ylabel="$x_2$", yticks=[-2, 0, 2])
fig.tight_layout()
fig.savefig("informacao-e-divergencia_39b.svg", bbox_inches="tight")
plt.close(fig)
