# Ilustrações do post "informação e divergência" feitas só com toys (sem dado externo).
# rodar de dentro de img/:
#   uv run -q --no-project --with numpy,scipy,matplotlib python -I ../assets/_plots/informacao-e-divergencia_ilustracoes.py
# grava img/informacao-e-divergencia_{11,14,15,16a-d,18,19,20,21,22a-b,23,24a-c}.svg (a 16, a 22 e a 24 com um arquivo por painel); todo número do texto sai dos print
from itertools import combinations

import matplotlib
import numpy as np
from scipy.integrate import quad
from scipy.linalg import logm
from scipy.optimize import minimize
from scipy.special import digamma
from scipy.stats import ks_2samp, norm

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Rectangle

from pathlib import Path
from matplotlib import font_manager
for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 16, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False, "axes.spines.right": False})
VERMELHO, CINZA, CLARO = "#c00", "0.45", "0.82"
rng = np.random.default_rng(0)


def elipse(ax, S, centro=(0, 0), r=1.0, **kw):
    """curva x^T S^{-1} x = r^2: semi-eixos r*sqrt(lambda_i) ao longo dos autovetores de S"""
    lam, Q = np.linalg.eigh(S)
    ang = np.degrees(np.arctan2(Q[1, 1], Q[0, 1]))
    ax.add_patch(Ellipse(centro, 2 * r * np.sqrt(lam[1]), 2 * r * np.sqrt(lam[0]), angle=ang, fill=False, **kw))


# ---------------------------------------------------------------- 11: as duas direções da KL
print("== 11: KL direta contra reversa, gaussiana ajustada a duas corcovas")
p = lambda x: 0.5 * norm.pdf(x, -2, 0.6) + 0.5 * norm.pdf(x, 2, 0.6)
LIM = (-9, 9)


def kl(f, g):
    return quad(lambda x: f(x) * (np.log(f(x) + 1e-300) - np.log(g(x) + 1e-300)), *LIM, limit=400, points=[-2, 0, 2])[0]


m_dir, s_dir = 0.0, np.sqrt(0.6**2 + 2**2)  # min KL(P||Q) = casar média e variância de P
q_dir = lambda x: norm.pdf(x, m_dir, s_dir)
res = minimize(lambda v: kl(lambda x: norm.pdf(x, v[0], np.exp(v[1])), p), [1.0, np.log(1.0)], method="Nelder-Mead")
m_rev, s_rev = res.x[0], np.exp(res.x[1])
q_rev = lambda x: norm.pdf(x, m_rev, s_rev)
print(f"direta:  Q = N({m_dir:.2f}, {s_dir:.3f}^2); KL(P||Q) = {kl(p, q_dir):.4f}, KL(Q||P) = {kl(q_dir, p):.4f} nats")
print(f"reversa: Q = N({m_rev:.3f}, {s_rev:.3f}^2); KL(P||Q) = {kl(p, q_rev):.4f}, KL(Q||P) = {kl(q_rev, p):.4f} nats")
print(f"ln 2 = {np.log(2):.4f}; p(0) = {p(0):.5f}, q_dir(0) = {q_dir(0):.4f}")
assert abs(abs(m_rev) - 2) < 0.05 and kl(q_rev, p) < kl(q_dir, p)

x = np.linspace(-6, 6, 600)
fig, ax = plt.subplots(figsize=(7, 5))
ax.fill_between(x, p(x), color=CLARO, label="$P$: duas corcovas")
ax.plot(x, q_dir(x), "k--", lw=2, label=r"min $D_{KL}(P \Vert Q)$")
ax.plot(x, q_rev(x), color=VERMELHO, lw=2, label=r"min $D_{KL}(Q \Vert P)$")
ax.set(xlabel="$x$", ylabel="densidade", ylim=(0, 0.75))
ax.legend(fontsize=13, frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_11.svg")

# ---------------------------------------------------------------- 14: matriz que não é covariância
print("\n== 14: [[1, 1.2], [1.2, 1]] e três regularizações")
S = np.array([[1.0, 1.2], [1.2, 1.0]])
lam, Q = np.linalg.eigh(S)
print(f"autovalores {lam}, autovetores (colunas)\n{Q}")
print(f"variância de x1 - x2: v=(1,-1)/sqrt2, v^T S v = {np.array([1, -1]) @ S @ np.array([1, -1]) / 2:.2f}")
alvo = 0.1
reg = {
    "ridge": S + (alvo - lam[0]) * np.eye(2),
    "Ledoit-Wolf": None,
    "piso": Q @ np.diag(np.maximum(lam, alvo)) @ Q.T,
}
m = np.trace(S) / 2
alfa = (alvo - lam[0]) / (m - lam[0])  # alfa*m + (1-alfa)*lambda_min = alvo
reg["Ledoit-Wolf"] = alfa * m * np.eye(2) + (1 - alfa) * S
for nome, R in reg.items():
    print(f"{nome:12s} autovalores {np.linalg.eigvalsh(R).round(4)}, diagonal {np.diag(R).round(4)}, traço {np.trace(R):.2f}"
          + (f", alfa = {alfa:.4f}" if nome == "Ledoit-Wolf" else ""))
    assert abs(np.linalg.eigvalsh(R)[0] - alvo) < 1e-12

fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 9), gridspec_kw={"height_ratios": [1.2, 1]})
g = np.linspace(-3, 3, 401)
X, Y = np.meshgrid(g, g)
forma = lambda A: A[0, 0] * X**2 + 2 * A[0, 1] * X * Y + A[1, 1] * Y**2
a1.contour(X, Y, forma(S), levels=[1], colors=VERMELHO, linewidths=2.5)
estilos = {"ridge": ("k", "-"), "Ledoit-Wolf": (CINZA, "--"), "piso": ("k", ":")}
for nome, (c, ls) in estilos.items():
    a1.contour(X, Y, forma(reg[nome]), levels=[1], colors=c, linestyles=ls, linewidths=1.8)
a1.plot([], [], color=VERMELHO, lw=2.5, label="$S$: hipérbole")
for nome, (c, ls) in estilos.items():
    a1.plot([], [], color=c, ls=ls, lw=1.8, label=nome)
a1.set(aspect="equal", xlabel="$x_1$", ylabel="$x_2$", title=r"$x^\top A x = 1$")
fig.legend(*a1.get_legend_handles_labels(), loc="lower center", ncol=4, fontsize=12, frameon=False, handlelength=1.5)
th = np.linspace(0, np.pi, 361)
V = np.c_[np.cos(th), np.sin(th)]
a2.axhline(0, color="k", lw=0.8)
a2.plot(np.degrees(th), np.einsum("ij,jk,ik->i", V, S, V), color=VERMELHO, lw=2.5, label="$S$")
for nome, (c, ls) in estilos.items():
    a2.plot(np.degrees(th), np.einsum("ij,jk,ik->i", V, reg[nome], V), color=c, ls=ls, lw=1.8, label=nome)
a2.set(xlabel=r"direção $v$ (graus)", ylabel=r"$v^\top A v$", xticks=[0, 45, 90, 135, 180])
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig("informacao-e-divergencia_14.svg")

# ---------------------------------------------------------------- 15: a régua da KL entre gaussianas
print("\n== 15: KL entre gaussianas, régua de Q")
SP, SQ = np.eye(2), np.diag([1.0, 0.25])
d = np.array([0.0, 1.0])


def kl_gauss(m0, S0, m1, S1):
    A = np.linalg.inv(S1)
    dd = m1 - m0
    return 0.5 * (dd @ A @ dd + np.trace(A @ S0) + np.log(np.linalg.det(S1) / np.linalg.det(S0)) - len(m0))


print(f"Mahalanobis^2 de delta na régua de Q: {d @ np.linalg.inv(SQ) @ d:.2f}; na de P: {d @ np.linalg.inv(SP) @ d:.2f}")
print(f"KL(P||Q) = {kl_gauss(np.zeros(2), SP, d, SQ):.4f}, KL(Q||P) = {kl_gauss(d, SQ, np.zeros(2), SP):.4f} nats")
f = lambda l: l - np.log(l) - 1
print(f"lambda - ln lambda - 1: lambda=4 -> {f(4):.4f}, lambda=1/4 -> {f(0.25):.4f}; lambda=10 -> {f(10):.4f}, 1/10 -> {f(0.1):.4f}")

fig, (a1, a2) = plt.subplots(2, 1, figsize=(7, 10), gridspec_kw={"height_ratios": [1.25, 1]})
for r in (1, 2):
    elipse(a1, SP, (0, 0), r, ec=CINZA, lw=1.5, ls="-" if r == 1 else "--")
    elipse(a1, SQ, d, r, ec=VERMELHO, lw=2, ls="-" if r == 1 else "--")
a1.annotate("", xy=d, xytext=(0, 0), arrowprops=dict(arrowstyle="->", lw=2, color="k"))
a1.text(0.12, 0.45, r"$\delta$", fontsize=18)
a1.text(-2.3, -2.4, "$P$ (1 e 2 desvios)", color=CINZA, fontsize=13)
a1.text(1.75, 1.55, "$Q$", color=VERMELHO, fontsize=15)
a1.set(aspect="equal", xlim=(-2.6, 2.6), ylim=(-2.6, 2.6), xlabel="$x_1$", ylabel="$x_2$")
l = np.logspace(-2, 1.3, 400)
a2.plot(l, f(l), "k", lw=2)
for v in (0.25, 4):
    a2.plot(v, f(v), "o", color=VERMELHO, ms=9)
    a2.annotate(f"{f(v):.2f}", (v, f(v)), textcoords="offset points", xytext=(-48 if v > 1 else 6, 4), color=VERMELHO)
a2.set(xscale="log", xlabel=r"$\lambda$ = variância de $P$ / variância de $Q$", ylabel=r"$\lambda - \ln \lambda - 1$", ylim=(0, 4))
fig.tight_layout()
fig.savefig("informacao-e-divergencia_15.svg")

# ---------------------------------------------------------------- 16: PSI, KL, JSD e KS no mesmo drift
print("\n== 16: score de crédito, desenvolvimento contra produção")


def metricas(dev, prod, bordas):
    p = np.histogram(dev, bordas)[0] / len(dev)
    q = np.histogram(prod, bordas)[0] / len(prod)
    with np.errstate(divide="ignore", invalid="ignore"):
        termo = lambda a, b: np.where(a > 0, a * np.log(a / b), 0.0)
        kl_pq, kl_qp = termo(p, q).sum(), termo(q, p).sum()
        m = (p + q) / 2
        js = 0.5 * termo(p, m).sum() + 0.5 * termo(q, m).sum()
    ks = ks_2samp(dev, prod)
    return dict(PSI=kl_pq + kl_qp, KL_dp=kl_pq, KL_pd=kl_qp, JSD=js, KS=ks.statistic, p=ks.pvalue)


dev = rng.normal(600, 50, 20_000)
decis = np.r_[-np.inf, np.quantile(dev, np.linspace(0.1, 0.9, 9)), np.inf]
fixos = np.arange(300, 901, 20.0)  # bins de largura fixa, 20 pontos
cenarios = {
    "média +15 pontos": (rng.normal(615, 50, 20_000), decis),
    "sem drift, n = 200": (rng.normal(600, 50, 200), decis),
    "média +2, n = 1 milhão": (rng.normal(602, 50, 1_000_000), decis),
    "3% num bin vazio": (np.r_[rng.normal(600, 50, 19_400), rng.uniform(320, 340, 600)], fixos),
}
print(f"{'cenário':24s} {'PSI':>8s} {'KL(d||p)':>9s} {'KL(p||d)':>9s} {'JSD':>8s} {'KS':>7s} {'p-valor':>9s}")
res16 = {}
for nome, (prod, b) in cenarios.items():
    r = res16[nome] = metricas(dev, prod, b)
    print(f"{nome:24s} {r['PSI']:8.4f} {r['KL_dp']:9.4f} {r['KL_pd']:9.4f} {r['JSD']:8.4f} {r['KS']:7.4f} {r['p']:9.2e}")
print(f"dev min {dev.min():.1f}; pontos do dev entre 320 e 340: {np.histogram(dev, [320, 340])[0][0]}")
assert np.isinf(res16["3% num bin vazio"]["PSI"]) and res16["3% num bin vazio"]["JSD"] < np.log(2)

for letra, (nome, (prod, b)) in zip("abcd", cenarios.items()):
    fig, ax = plt.subplots(figsize=(3.5, 3.5))
    bins = np.arange(300, 901, 10.0)
    ax.hist(dev, bins, density=True, color=CLARO)
    ax.hist(prod, bins, density=True, histtype="step", color=VERMELHO, lw=1.5)
    r = res16[nome]
    psi = r"$\infty$" if np.isinf(r["PSI"]) else f"{r['PSI']:.3f}"
    ax.set_title(nome, fontsize=12)
    ax.text(0.03, 0.95, f"PSI {psi}\nKS {r['KS']:.3f}\nJSD {r['JSD']:.4f}", transform=ax.transAxes, va="top", fontsize=10)
    ax.set_yticks([]); ax.set_xlim(300, 850)
    ax.set_xlabel("score")
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_16{letra}.svg")

# ---------------------------------------------------------------- 17: KSG à mão
print("\n== 18: KSG com 6 pontos, k = 1, norma do máximo")
P6 = np.array([[0.0, 0.3], [0.9, 1.1], [1.7, 1.5], [2.2, 3.0], [3.1, 2.6], [4.0, 3.9]])
N, k = len(P6), 1
linhas = []
for i, (xi, yi) in enumerate(P6):
    dist = np.max(np.abs(P6 - P6[i]), axis=1)
    dist[i] = np.inf
    eps = np.sort(dist)[k - 1]
    nx = int(np.sum(np.abs(P6[:, 0] - xi) < eps)) - 1
    ny = int(np.sum(np.abs(P6[:, 1] - yi) < eps)) - 1
    linhas.append((i + 1, eps, nx, ny, digamma(nx + 1), digamma(ny + 1)))
print(" i   eps   n_x n_y  psi(n_x+1) psi(n_y+1)")
for i, eps, nx, ny, a, b in linhas:
    print(f"{i:2d} {eps:5.2f} {nx:4d} {ny:3d} {a:10.4f} {b:10.4f}")
media = np.mean([a + b for *_, a, b in linhas])
I_hat = digamma(k) + digamma(N) - media
print(f"psi(1) = {digamma(1):.4f}, psi(6) = {digamma(6):.4f}, média de psi(n_x+1)+psi(n_y+1) = {media:.4f}, I = {I_hat:.4f} nats")
print(f"correlação de Pearson dos 6 pontos: {np.corrcoef(P6.T)[0, 1]:.4f}; I gaussiana com esse rho: {-0.5 * np.log(1 - np.corrcoef(P6.T)[0, 1] ** 2):.4f}")

i0 = 2  # o ponto 3 é o desenhado
eps0, nx0, ny0 = linhas[i0][1], linhas[i0][2], linhas[i0][3]
fig, ax = plt.subplots(figsize=(7, 6.5))
xi, yi = P6[i0]
ax.axvspan(xi - eps0, xi + eps0, color=CLARO, alpha=0.6, lw=0)
ax.axhspan(yi - eps0, yi + eps0, color=CLARO, alpha=0.6, lw=0)
ax.add_patch(Rectangle((xi - eps0, yi - eps0), 2 * eps0, 2 * eps0, fill=False, ec=VERMELHO, lw=2))
ax.plot(*P6.T, "ko", ms=9)
ax.plot(xi, yi, "o", color=VERMELHO, ms=11)
contados = [j for j in range(N) if j != i0 and (abs(P6[j, 0] - xi) < eps0 or abs(P6[j, 1] - yi) < eps0)]
ax.plot(*P6[contados].T, "o", mfc="none", mec=VERMELHO, ms=18, mew=2)
for j, (a, b) in enumerate(P6):
    ax.annotate(str(j + 1), (a, b), textcoords="offset points", xytext=(8, -16), fontsize=14)
ax.text(xi + eps0 + 0.05, -0.2, f"faixa em $x$: $n_x = {nx0}$", fontsize=13)
ax.text(-0.35, yi + eps0 + 0.08, f"faixa em $y$: $n_y = {ny0}$", fontsize=13)
ax.set(aspect="equal", xlim=(-0.5, 4.6), ylim=(-0.4, 4.5), xlabel="$x$", ylabel="$y$")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_18.svg")

# ---------------------------------------------------------------- 18: correlação como cosseno, e o |.| de Linfoot
print("\n== 19: quatro variáveis a 0, 45, 90 e 135 graus")
th = np.radians([0, 45, 90, 135])
R = np.cos(th[:, None] - th[None, :])
L = np.abs(R)
v = np.array([1, -1, 1, -1]) / 2
print(f"autovalores de R: {np.linalg.eigvalsh(R).round(4)}; de |R|: {np.linalg.eigvalsh(L).round(4)}")
print(f"v = (1,-1,1,-1)/2: v^T R v = {v @ R @ v:.4f}, v^T |R| v = {v @ L @ v:.4f} (1 - sqrt2 = {1 - np.sqrt(2):.4f})")
assert abs(v @ L @ v - (1 - np.sqrt(2))) < 1e-12

fig, ax = plt.subplots(figsize=(7, 5))
for j, t in enumerate(th):
    ax.annotate("", xy=(np.cos(t), np.sin(t)), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=2, color="k"))
    ax.text(1.12 * np.cos(t) - 0.04, 1.12 * np.sin(t) - 0.04, f"$x_{j + 1}$", fontsize=17)
a = np.linspace(0, np.radians(135), 100)
ax.plot(0.35 * np.cos(a), 0.35 * np.sin(a), color=CINZA, lw=1.5)
ax.text(-1.08, -0.22, r"$135°$: $r = -0.71$", color=CINZA, fontsize=13)
b = np.linspace(0, np.radians(-45), 50)
ax.plot(0.55 * np.cos(b), 0.55 * np.sin(b), color=VERMELHO, lw=2, ls="--")
ax.annotate("", xy=(np.cos(-np.pi / 4), np.sin(-np.pi / 4)), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", lw=2, color=VERMELHO, ls="--"))
ax.text(0.62, -0.62, r"onde $|r| = 0.71$ põe $x_4$", color=VERMELHO, fontsize=13)
ax.set(aspect="equal", xlim=(-1.1, 1.9), ylim=(-0.95, 1.25))
ax.axis("off")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_19.svg")

# ---------------------------------------------------------------- 19: entropia relativa quântica só vê a forma
print("\n== 20: rho = diag(0.75, 0.25) e sigma girada de theta")
rho = np.diag([0.75, 0.25])
rot = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
S_q = lambda a, b: np.trace(a @ (logm(a) - logm(b))).real
ths = np.linspace(0, np.pi / 2, 91)
Sth = np.array([S_q(rho, rot(t) @ rho @ rot(t).T) for t in ths])
for g_ in (0, 30, 45, 60, 90):
    t = np.radians(g_)
    c2, s2 = np.cos(t) ** 2, np.sin(t) ** 2
    W = np.array([[c2, s2], [s2, c2]])
    p_, q_ = np.array([0.75, 0.25]), np.array([0.75, 0.25])
    pela_W = np.sum(W * (p_[:, None] * np.log(p_[:, None]) - p_[:, None] * np.log(q_[None, :])))
    print(f"theta = {g_:2d}: S = {S_q(rho, rot(t) @ rho @ rot(t).T):.4f}, pela W = {pela_W:.4f}, W = {W.round(4).tolist()}")
print(f"0.5 ln 3 = {0.5 * np.log(3):.4f}; escala x2: S = {S_q(rho, (2 * rho) / np.trace(2 * rho)):.4f}")

fig = plt.figure(figsize=(7, 6.5))
casos = [("referência", np.eye(2), (0, 0), 1), ("deslocada", np.eye(2), (0.6, 0.4), 1),
         (r"escala $\times 2$", np.eye(2), (0, 0), 2), ("girada 60°", rot(np.radians(60)), (0, 0), 1)]
for j, (nome, Rm, c, esc) in enumerate(casos):
    ax = fig.add_subplot(2, 4, j + 1)
    elipse(ax, Rm @ rho @ Rm.T * esc**2, c, 1, ec=VERMELHO if j == 3 else "k", lw=2)
    ax.plot(*c, "k+", ms=8)
    ax.set(aspect="equal", xlim=(-1.9, 1.9), ylim=(-1.9, 1.9))
    ax.axis("off")
    ax.set_title(f"{nome}\n$S = {0 if j < 3 else S_q(rho, rot(np.radians(60)) @ rho @ rot(np.radians(60)).T):.2f}$", fontsize=11)
ax = fig.add_subplot(5, 1, (3, 5))
ax.plot(np.degrees(ths), Sth, color=VERMELHO, lw=2.5)
ax.axhline(0.5 * np.log(3), color=CINZA, ls=":", lw=1.5)
ax.text(2, 0.5 * np.log(3) + 0.02, r"$\frac{1}{2}\ln 3$: KL entre $(0.75, 0.25)$ e $(0.25, 0.75)$", fontsize=11, color=CINZA)
ax.set(xlabel=r"giro $\theta$ (graus)", ylabel=r"$S(\rho \Vert \sigma_\theta)$ (nats)", xticks=[0, 30, 60, 90], ylim=(0, 0.65))
fig.tight_layout()
fig.savefig("informacao-e-divergencia_20.svg")

# ---------------------------------------------------------------- 20: anel, e a filtração
print("\n== 21: anéis e filtração")


def complexo(Rabs, t):
    p_ = len(Rabs)
    simp = {k: [S_ for S_ in combinations(range(p_), k)
                if all(Rabs[i, j] >= t for i, j in combinations(S_, 2))] for k in range(1, p_ + 1)}
    return simp, sum((-1) ** (k - 1) * len(v_) for k, v_ in simp.items())


anel8 = np.eye(8); anel4x2 = np.eye(8)
for i in range(8):
    anel8[i, (i + 1) % 8] = anel8[(i + 1) % 8, i] = 0.4
for b0 in (0, 4):
    for i in range(4):
        a_, b_ = b0 + i, b0 + (i + 1) % 4
        anel4x2[a_, b_] = anel4x2[b_, a_] = 0.4
for nome, M in (("anel de 8", anel8), ("dois anéis de 4", anel4x2)):
    s_, chi_ = complexo(M, 0.3)
    print(f"{nome}: V = {len(s_[1])}, A = {len(s_[2])}, triângulos = {len(s_[3])}, chi(0.3) = {chi_}, autovalor mínimo {np.linalg.eigvalsh(M).min():.4f}")

R5 = np.full((5, 5), 0.1)
np.fill_diagonal(R5, 1)
for (i, j), val in {(0, 1): 0.6, (1, 2): 0.55, (2, 3): 0.5, (3, 4): 0.45, (4, 0): 0.4, (0, 2): 0.3, (1, 3): 0.25}.items():
    R5[i, j] = R5[j, i] = val
print(f"matriz 5x5: autovalor mínimo {np.linalg.eigvalsh(R5).min():.4f}")
assert np.linalg.eigvalsh(R5).min() > 0
limiares = [0.7, 0.55, 0.4, 0.05]
for t in limiares:
    s_, chi_ = complexo(R5, t)
    print(f"t = {t}: V = {len(s_[1])}, A = {len(s_[2])}, triângulos = {len(s_[3])}, tetraedros = {len(s_[4])}, 4-simplexos = {len(s_[5])}, chi = {chi_}")

fig = plt.figure(figsize=(7, 7.5))


def desenha(ax, M, t, pos, titulo):
    s_, chi_ = complexo(M, t)
    for tri in s_[3]:
        ax.add_patch(plt.Polygon(pos[list(tri)], color=CLARO, lw=0))
    for i, j in s_[2]:
        ax.plot(*pos[[i, j]].T, color="k", lw=1.6)
    ax.plot(*pos.T, "o", color=VERMELHO, ms=8, zorder=3)
    ax.set_title(titulo, fontsize=11)
    ax.text(0.5, -0.08, rf"$\chi = {chi_}$", transform=ax.transAxes, ha="center", va="top", fontsize=13)
    ax.set(aspect="equal", xlim=(-1.3, 1.3), ylim=(-1.3, 1.3))
    ax.axis("off")


circ = lambda n, c=(0, 0), r=1.0: np.array([[c[0] + r * np.sin(2 * np.pi * i / n), c[1] + r * np.cos(2 * np.pi * i / n)] for i in range(n)])
gs = fig.add_gridspec(3, 4)
desenha(fig.add_subplot(gs[0:2, 0:2]), anel8, 0.3, circ(8), "anel de 8\n$V - A = 8 - 8$")
desenha(fig.add_subplot(gs[0:2, 2:4]), anel4x2, 0.3, np.r_[circ(4, (-0.62, 0), 0.5), circ(4, (0.62, 0), 0.5)], "dois anéis de 4\n$V - A = 8 - 8$")
for j, t in enumerate(limiares):
    desenha(fig.add_subplot(gs[2, j]), R5, t, circ(5), f"$t = {t}$")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_21.svg")

# ---------------------------------------------------------------- 22: KL como inclinação da evidência acumulada
print("\n== 22: dado honesto contra viciado, evidência acumulada")
hon = np.full(6, 1 / 6)
vic = np.array([0.1] * 5 + [0.5])
llr = np.log2(hon / vic)  # bits a favor do honesto em cada face
D_hv, D_vh = (hon * llr).sum(), (vic * -llr).sum()
print(f"log2(P_hon/P_vic) por face: faces 1-5 {llr[0]:+.3f}, face 6 {llr[5]:+.3f} bits")
print(f"D(honesto||viciado) = {D_hv:.4f} bit; D(viciado||honesto) = {D_vh:.4f} bit")
print(f"jogadas para 10 bits (1024:1), em média: {10 / D_hv:.1f} com o honesto, {10 / D_vh:.1f} com o viciado")
r22 = np.random.default_rng(22)
n_rol = np.arange(101)
for letra, fonte, sinal, D, tit in (("a", hon, 1, D_hv, "dados do honesto"), ("b", vic, -1, D_vh, "dados do viciado")):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    inclin = []
    for _ in range(20):
        faces = r22.choice(6, 100, p=fonte)
        cam = np.r_[0, np.cumsum(sinal * llr[faces])]
        ax.plot(n_rol, cam, color=CLARO, lw=1)
        inclin.append(cam[-1] / 100)
    ax.plot(n_rol, D * n_rol, color=VERMELHO, lw=2.5, label=f"inclinação $D_{{KL}} = {D:.2f}$ bit")
    ax.axhline(10, color="k", ls=":", lw=1)
    ax.text(62, 11, "10 bits: 1024 contra 1", fontsize=12)
    ax.set_title(tit, fontsize=14)
    ax.set_ylabel("evidência acumulada (bits)")
    ax.legend(fontsize=12, frameon=False, loc="upper left")
    print(f"  {tit}: inclinação média das 20 trajetórias = {np.mean(inclin):.3f} bit por jogada")
    ax.set_xlim(-5, 105)  # o mesmo eixo x nas duas figuras
    ax.set_xlabel("jogadas")
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_22{letra}.svg")

# código ótimo para o viciado usado no honesto (Huffman): 6 -> 1 bit; as outras 5 faces dividem 0.5
from heapq import heapify, heappop, heappush


def huffman(p):
    h = [(pi, i, [i]) for i, pi in enumerate(p)]
    heapify(h)
    comp = np.zeros(len(p), int)
    cont = len(p)
    while len(h) > 1:
        a, b = heappop(h), heappop(h)
        for s in a[2] + b[2]:
            comp[s] += 1
        heappush(h, (a[0] + b[0], cont, a[2] + b[2])); cont += 1
    return comp


L = huffman(vic)
print(f"comprimentos do código de Huffman do viciado (faces 1..6): {L.tolist()}")
print(f"médio sob o viciado = {(vic * L).sum():.3f} (H = {-(vic * np.log2(vic)).sum():.3f}); sob o honesto = {(hon * L).sum():.3f} "
      f"(H + D = {np.log2(6) + D_hv:.3f}; H = {np.log2(6):.3f})")
Lh = huffman(hon)
print(f"Huffman do honesto: {Lh.tolist()}, médio {(hon * Lh).sum():.3f}")

# ---------------------------------------------------------------- 23: log loss de um modelo constante
print("\n== 23: target com 10% de positivos, modelo que prevê q fixo")
pp = 0.1
Hpq = lambda q: -(pp * np.log2(q) + (1 - pp) * np.log2(1 - q))
Hp = Hpq(pp)
for q in (0.01, 0.1, 0.3, 0.5):
    print(f"q = {q}: cross-entropy {Hpq(q):.3f} bits, KL = {Hpq(q) - Hp:.3f}; custo de um positivo {-np.log2(q):.2f}, de um negativo {-np.log2(1 - q):.2f}")
qs = np.linspace(0.005, 0.8, 400)
fig, ax = plt.subplots(figsize=(7, 5.5))
ax.plot(qs, Hpq(qs), "k", lw=2, label="$H(p, q)$: log loss média")
ax.axhline(Hp, color=CINZA, ls=":", lw=1.5)
ax.text(0.55, Hp - 0.09, f"$H(p) = {Hp:.2f}$ bit", color=CINZA, fontsize=13)
for q in (0.01, 0.3, 0.5):
    ax.plot([q, q], [Hp, Hpq(q)], color=VERMELHO, lw=3)
    ax.text(q + 0.012, (Hp + Hpq(q)) / 2, f"$D_{{KL}} = {Hpq(q) - Hp:.2f}$", color=VERMELHO, fontsize=12)
ax.plot(pp, Hp, "o", color=VERMELHO, ms=8)
ax.set(xlabel="probabilidade $q$ que o modelo dá ao positivo", ylabel="bits por exemplo", ylim=(0, 1.3))
ax.legend(fontsize=12, frameon=False, loc="upper center")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_23.svg")

# ---------------------------------------------------------------- 24: KL entre gaussianas de uma variável
print("\n== 24: P = N(0, 1), Q = N(0.5, 0.6^2)")
mP, sP, mQ, sQ = 0.0, 1.0, 0.5, 0.6
kl1 = lambda m0, s0, m1, s1: np.log(s1 / s0) + (s0**2 + (m0 - m1) ** 2) / (2 * s1**2) - 0.5
pdfP, pdfQ = (lambda x: norm.pdf(x, mP, sP)), (lambda x: norm.pdf(x, mQ, sQ))
num_pq = quad(lambda x: pdfP(x) * np.log(pdfP(x) / pdfQ(x)), -12, 12)[0]
num_qp = quad(lambda x: pdfQ(x) * np.log(pdfQ(x) / pdfP(x)), -12, 12)[0]
print(f"KL(P||Q): fórmula {kl1(mP, sP, mQ, sQ):.4f}, integral {num_pq:.4f} nats; parcelas ln(sQ/sP) = {np.log(sQ / sP):.4f}, "
      f"(sP^2 + d^2)/(2 sQ^2) = {(sP**2 + (mP - mQ) ** 2) / (2 * sQ**2):.4f}")
print(f"KL(Q||P): fórmula {kl1(mQ, sQ, mP, sP):.4f}, integral {num_qp:.4f} nats; parcelas ln(sP/sQ) = {np.log(sP / sQ):.4f}, "
      f"(sQ^2 + d^2)/(2 sP^2) = {(sQ**2 + (mP - mQ) ** 2) / (2 * sP**2):.4f}")
x = np.linspace(-4, 4, 800)
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.fill_between(x, pdfP(x), color=CLARO, label="$P = \\mathcal{N}(0, 1)$")
ax.plot(x, pdfQ(x), color=VERMELHO, lw=2, label="$Q = \\mathcal{N}(0.5, 0.6^2)$")
ax.legend(fontsize=12, frameon=False, loc="upper left")
ax.set_ylabel("densidade")
ax.set_xlim(-4, 4)  # o mesmo eixo x nas três figuras
ax.set_xlabel("$x$")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_24a.svg")
for letra, f, g, tit, v in (("b", pdfP, pdfQ, r"$p \ln \frac{p}{q}$", num_pq), ("c", pdfQ, pdfP, r"$q \ln \frac{q}{p}$", num_qp)):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    y = f(x) * np.log(f(x) / g(x))
    ax.fill_between(x, y, where=y > 0, color=VERMELHO, alpha=0.8, lw=0)
    ax.fill_between(x, y, where=y < 0, color=CINZA, alpha=0.6, lw=0)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_title(f"{tit}: área $= {v:.2f}$ nat", fontsize=14)
    ax.set_ylabel("nats por unidade de $x$")
    ax.set_xlim(-4, 4)
    ax.set_xlabel("$x$")
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_24{letra}.svg")
