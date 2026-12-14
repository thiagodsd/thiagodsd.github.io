# Figuras e números da seção "divergências entre gaussianas" do post "informação e divergência", com a amostra de 6 pontos
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib --with scipy python -I ../assets/_plots/informacao-e-divergencia_divergencias-entre-gaussianas.py
# grava img/informacao-e-divergencia_45a.svg, _45b.svg, _46.svg, _47a.svg e _47b.svg (um painel por imagem); todo número do texto sai dos print
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from scipy.stats import multivariate_normal as mvn

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 22, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False,
                     "axes.spines.right": False})
VERMELHO, CINZA = "#c00", "0.55"

X = np.array([[2, 1], [-2, -1], [1, 2], [-1, -2], [1, -1], [-1, 1]], dtype=float)
S = X.T @ X / len(X)
assert np.allclose(S, [[2, 1], [1, 2]])
Si = np.linalg.inv(S)


def kl(mp, Sp, mq, Sq):
    """D_KL(P || Q) entre gaussianas, pela forma fechada: média, traço, log-det, -d."""
    A, d = np.linalg.inv(Sq), mp - mq
    return 0.5 * (d @ A @ d + np.trace(A @ Sp) + np.log(np.linalg.det(Sq) / np.linalg.det(Sp)) - len(mp))


# P: a gaussiana dos 6 pontos; Q: média no ponto (1, -1) da amostra, variâncias 2 e 2 sem correlação
mP, SP = np.zeros(2), S
mQ, SQ = np.array([1.0, -1.0]), 2 * np.eye(2)
delta = mP - mQ
print("delta =", delta.tolist())

# 1. a identidade do traço com z = (2, 1) e B = S^-1
z = X[0]
print(f"z'S^-1 z = {z @ Si @ z:.3f};  S^-1 z z' = {np.round(Si @ np.outer(z, z), 3).tolist()}, traço {np.trace(Si @ np.outer(z, z)):.3f}")
m2 = np.array([x @ Si @ x for x in X])
print("Mahalanobis^2 dos 6 pontos:", np.round(m2, 3).tolist(), " média", m2.mean(), " = Tr(S^-1 S) =", np.trace(Si @ S))
assert np.allclose(m2, 2)

# 2. as duas direções da KL, termo a termo
AQ = np.linalg.inv(SQ)
med_f, tr_f, ld_f = delta @ AQ @ delta, np.trace(AQ @ SP), np.log(np.linalg.det(SQ) / np.linalg.det(SP))
klf = kl(mP, SP, mQ, SQ)
print(f"KL(P||Q): média {med_f:.4f}, traço {tr_f:.4f}, ln det {ld_f:.4f}, d 2 -> "
      f"metade da média {med_f / 2:.4f}, covariância {(tr_f + ld_f - 2) / 2:.4f}, total {klf:.4f}")
med_r, tr_r, ld_r = delta @ Si @ delta, np.trace(Si @ SQ), np.log(np.linalg.det(SP) / np.linalg.det(SQ))
klr = kl(mQ, SQ, mP, SP)
print(f"KL(Q||P): média {med_r:.4f}, traço {tr_r:.4f}, ln det {ld_r:.4f} -> "
      f"metade da média {med_r / 2:.4f}, covariância {(tr_r + ld_r - 2) / 2:.4f}, total {klr:.4f}")
g = lambda l: l - np.log(l) - 1
lf = np.sort(np.linalg.eigvals(AQ @ SP).real)
lr = np.sort(np.linalg.eigvals(Si @ SQ).real)
print("autovalores de SQ^-1 SP:", np.round(lf, 4).tolist(), " parcelas", np.round(g(lf), 4).tolist())
print("autovalores de SP^-1 SQ:", np.round(lr, 4).tolist(), " parcelas", np.round(g(lr), 4).tolist())
for l in (4, 0.25):
    print(f"parcela em lambda = {l}: {g(l):.4f}, metade {g(l) / 2:.4f}")
assert np.isclose((tr_f + ld_f - 2) / 2, 0.5 * g(lf).sum()) and np.isclose((tr_r + ld_r - 2) / 2, 0.5 * g(lr).sum())
x = mvn(mP, SP).rvs(400000, random_state=0)
r = mvn(mP, SP).logpdf(x) - mvn(mQ, SQ).logpdf(x)
print(f"Monte Carlo KL(P||Q) = {r.mean():.4f} +- {r.std() / np.sqrt(len(r)):.4f}")
assert abs(r.mean() - klf) < 4 * r.std() / np.sqrt(len(r))
print(f"distância euclidiana entre os centros: {np.linalg.norm(delta):.3f}")

# 3. repartir por variável no caso dos 6 pontos
media = 0.5 * delta * (AQ @ delta)
traco = 0.5 * np.diag(AQ @ SP)
ld = 0.5 * ld_f / 2 * np.ones(2)
c = media + traco + ld - 0.5
print("por variável: média", np.round(media, 4).tolist(), "traço", np.round(traco, 4).tolist(),
      "log-det repartido", np.round(ld, 4).tolist(), "c_i", np.round(c, 4).tolist(), "soma", round(c.sum(), 4))
assert np.isclose(c.sum(), klf)

# 4. Jeffreys: a soma das duas direções e a forma sem log-determinante
J = klf + klr
Jm = 0.5 * delta @ (Si + AQ) @ delta
Jt = 0.5 * np.trace(AQ @ SP + Si @ SQ - 2 * np.eye(2))
print(f"Jeffreys: {klf:.4f} + {klr:.4f} = {J:.4f}; parte da média {Jm:.4f} + parte do traço {Jt:.4f} = {Jm + Jt:.4f}")
assert np.isclose(J, Jm + Jt)
Jigual = kl(mP, S, mQ, S) + kl(mQ, S, mP, S)
print(f"mesma covariância S: J = {Jigual:.4f}, Mahalanobis^2 do ponto (1, -1) = {mQ @ Si @ mQ:.4f}")
assert np.isclose(Jigual, mQ @ Si @ mQ)

# 5. referência singular: correlação 1, com piso eps no autovalor zero
S1 = np.array([[2.0, 2.0], [2.0, 2.0]])
w, V = np.linalg.eigh(S1)
print("autovalores da referência singular:", np.round(w, 4).tolist(), " variância dos 6 pontos ao longo de u2:",
      round(float(V[:, 0] @ S @ V[:, 0]), 4))
piso = lambda eps: V @ np.diag(np.maximum(w, eps)) @ V.T
for eps in (0.02, 0.002):
    print(f"eps = {eps}: KL = {kl(mP, S, mP, piso(eps)):.2f}, parcela de u2 = 1/(2 eps) = {1 / (2 * eps):.2f}")
epss = np.logspace(-4, np.log10(0.3), 60)
kls = np.array([kl(mP, S, mP, piso(e)) for e in epss])

ang = np.linspace(0, 2 * np.pi, 400)
circ = np.array([np.cos(ang), np.sin(ang)])
LP = np.linalg.cholesky(SP)
LQ = np.linalg.cholesky(SQ)

# figura 45: as duas réguas
figs, axes = zip(*(plt.subplots(figsize=(7, 6.5)) for _ in range(2)))  # metade do antigo 7 x 13; limites já iguais
for ax, regua, centro, Lr, alvo, nome, valor, ks in (
        (axes[0], "Q", mQ, LQ, mP, r"$D_{KL}(P \Vert Q)$", klf, (1, 2)),
        (axes[1], "P", mP, LP, mQ, r"$D_{KL}(Q \Vert P)$", klr, (1, np.sqrt(2)))):
    outra_L, outro_c = (LP, mP) if regua == "Q" else (LQ, mQ)
    ax.plot(*(outro_c[:, None] + outra_L @ circ), color=CINZA, lw=1.2, ls="--")
    for k in ks:
        ax.plot(*(centro[:, None] + k * Lr @ circ), color=VERMELHO, lw=2 if k == ks[0] else 1.2)
    ax.scatter(*X.T, s=70, color="k", zorder=3)
    ax.annotate("", xy=mP, xytext=mQ, arrowprops=dict(arrowstyle="-|>", color="k", lw=1.8, mutation_scale=22))
    ax.scatter(*centro, s=60, marker="+", color=VERMELHO, zorder=4, linewidths=2)
    ax.text(*(mQ + [0.15, -0.45]), r"$\mu_Q$", fontsize=20)
    ax.text(-0.75, 0.15, r"$\mu_P$", fontsize=20)
    ax.set(xlim=(-3.6, 4.2), ylim=(-4.4, 3.4), aspect="equal", xlabel="$x_1$", ylabel="$x_2$",
           title=f"{nome} = {valor:.3f}\nrégua de ${regua}$")
for fig, letra in zip(figs, "ab"):
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_45{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# figura 46: a parcela lambda - ln lambda - 1
fig, ax = plt.subplots(figsize=(7, 5.6))
ls = np.logspace(np.log10(0.2), np.log10(5), 300)
ax.plot(ls, g(ls), color="k", lw=1.8)
ax.scatter([0.25, 4], g(np.array([0.25, 4])), s=70, color=CINZA, zorder=3)
for l in (0.25, 4):
    ax.annotate(f"{g(l):.2f}", (l, g(l)), textcoords="offset points", xytext=(12 if l < 1 else -12, 0), fontsize=17,
                color=CINZA, ha="left" if l < 1 else "right", va="center")
ax.scatter(lf, g(lf), s=90, color="k", zorder=3)
ax.scatter(lr, g(lr), s=90, color=VERMELHO, zorder=3)
for l in (*lf, *lr):
    ax.annotate(f"{g(l):.3f}", (l, g(l)), textcoords="offset points", xytext=(-12, 0) if l < 1 else (12, -4), fontsize=17,
                color="k" if l in lf else VERMELHO, ha="right" if l < 1 else "left", va="center")
ax.set_xscale("log")
ax.set_xticks([0.25, 0.5, 1, 2, 4], ["1/4", "1/2", "1", "2", "4"])
ax.set_xticks([], minor=True)
ax.set(xlabel=r"$\lambda$", ylabel=r"$\lambda - \ln \lambda - 1$", ylim=(-0.05, 1.75))
fig.tight_layout()
fig.savefig("informacao-e-divergencia_46.svg", bbox_inches="tight")
plt.close(fig)

# figura 47: referência singular com piso
fig1, ax1 = plt.subplots(figsize=(7, 6.4))  # as alturas 1.15 : 1 do antigo painel duplo de 7 x 12
fig2, ax2 = plt.subplots(figsize=(7, 5.6))
ax1.plot(*(LP @ circ), color="k", lw=1.5)
ax1.scatter(*X.T, s=70, color="k", zorder=3)
for eps, lw in ((0.02, 2), (0.002, 1.2)):
    e = V @ np.diag(np.sqrt(np.maximum(w, eps))) @ V.T @ circ
    ax1.plot(*e, color=VERMELHO, lw=lw)
t = np.linspace(-3.2, 3.2, 2)
ax1.plot(t, t, color=VERMELHO, lw=0.8, ls=":")
ax1.set(xlim=(-3.2, 3.2), ylim=(-3.2, 3.2), aspect="equal", xlabel="$x_1$", ylabel="$x_2$")
ax2.loglog(epss, kls, color=VERMELHO, lw=2)
ax2.loglog(epss, 1 / (2 * epss), color=CINZA, lw=1.2, ls="--")
ax2.text(3e-3, 6e2, r"$1/(2\varepsilon)$", color=CINZA, fontsize=20)
ax2.set(xlabel=r"piso $\varepsilon$", ylabel=r"$D_{KL}(P \Vert Q_\varepsilon)$")
for fig, letra in ((fig1, "a"), (fig2, "b")):
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_47{letra}.svg", bbox_inches="tight")
    plt.close(fig)
