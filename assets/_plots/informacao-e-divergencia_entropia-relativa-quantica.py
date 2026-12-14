# Figuras da seção "entropia relativa quântica" do post "informação e divergência", com a amostra de 6 pontos
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib --with scipy python -I ../assets/_plots/informacao-e-divergencia_entropia-relativa-quantica.py
# grava img/informacao-e-divergencia_55a.svg, _55b.svg, _56a.svg a _56f.svg e _57.svg; todo número do texto sai dos print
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

# a amostra: os mesmos 6 pontos das seções anteriores
X = np.array([[2, 1], [-2, -1], [1, 2], [-1, -2], [1, -1], [-1, 1]], dtype=float)
S = X.T @ X / len(X)
assert np.allclose(S, [[2, 1], [1, 2]])


def fun(A, f):
    # função de matriz simétrica: f nos autovalores, autovetores mantidos
    w, V = np.linalg.eigh(A)
    return V @ np.diag(f(w)) @ V.T


def S_vn(r):
    w = np.linalg.eigvalsh(r)
    w = w[w > 1e-15]
    return float(-np.sum(w * np.log(w)))


def S_rel(r, s):
    # D(r || s) = Tr r (ln r - ln s); infinita se s tem direção nula em que r põe peso
    ws, Vs = np.linalg.eigh(s)
    if np.any(ws < 1e-12) and np.any(np.abs(Vs[:, ws < 1e-12].T @ r @ Vs[:, ws < 1e-12]) > 1e-12):
        return np.inf
    return float(np.trace(r @ (fun(r, np.log) - fun(s, np.log))))


def KL_gauss(mp, Sp, mq, Sq):
    if np.linalg.det(Sq) < 1e-12:
        return np.inf
    Qi = np.linalg.inv(Sq)
    d = mp - mq
    return float(0.5 * (np.trace(Qi @ Sp) - len(mp) + d @ Qi @ d + np.log(np.linalg.det(Sq) / np.linalg.det(Sp))))


rho_ = lambda C: C / np.trace(C)
rot = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
klp = lambda p, q: float(np.sum(p * np.log(p / q)))

# 1. a matriz densidade dos 6 pontos
rho = rho_(S)
p, U = np.linalg.eigh(rho)
p, U = p[::-1], U[:, ::-1]
print("traço de S =", np.trace(S), " rho =", rho.tolist(), " autovalores p =", p.round(4).tolist())
assert np.allclose(p, [0.75, 0.25])
print(f"S(rho) = {S_vn(rho):.4f} nats;  ln 0.75 = {np.log(0.75):.4f}, ln 0.25 = {np.log(0.25):.4f}")
print("ln rho =", fun(rho, np.log).round(4).tolist(), " rho ln rho =", (rho @ fun(rho, np.log)).round(4).tolist())
H_diag = klp(np.diag(rho), np.ones(2)) * -1
print(f"não exemplo: Shannon da diagonal {np.diag(rho).tolist()} = {H_diag:.4f} = ln 2 = {np.log(2):.4f}")

# 2. sigma = I/2: as variâncias dos 6 pontos sem a correlação (a Q da seção de uma variável a várias)
sig0 = np.eye(2) / 2
s0, s0r = S_rel(rho, sig0), S_rel(sig0, rho)
kl0 = KL_gauss(np.zeros(2), S, np.zeros(2), 2 * np.eye(2))
print(f"S(rho || I/2) = {s0:.4f} = KL(p || (0.5, 0.5)) = {klp(p, np.array([0.5, 0.5])):.4f};  inversa S(I/2 || rho) = {s0r:.4f}")
print(f"  cruzada -Tr rho ln sigma = {-np.trace(rho @ fun(sig0, np.log)):.4f} = ln 2;  KL entre as gaussianas = {kl0:.4f}")
assert np.isclose(s0, klp(p, np.array([0.5, 0.5])))
assert np.isclose(s0r, kl0)  # coincidência de d = 2: com sigma = I/d, S(sigma||rho) = -ln d - (1/d) sum ln p e KL = -(d/2) ln d - (1/2) sum ln p
p3 = np.array([0.5, 0.3, 0.2])
S3 = np.diag(p3)
assert not np.isclose(S_rel(np.eye(3) / 3, S3), KL_gauss(np.zeros(3), S3, np.zeros(3), np.eye(3) / 3))
print(f"  em d = 3, p = {p3.tolist()}: S(I/3 || rho) = {S_rel(np.eye(3) / 3, S3):.4f}, KL = {KL_gauss(np.zeros(3), S3, np.zeros(3), np.eye(3) / 3):.4f}")

# decomposição da diagonal de M = rho (ln rho - ln sigma), em duas bases
M = rho @ (fun(rho, np.log) - fun(sig0, np.log))
Mu = U.T @ M @ U
print(f"M_jj nos eixos x: {np.diag(M).round(4).tolist()};  nos eixos u1, u2: {np.diag(Mu).round(4).tolist()};  traço {np.trace(M):.4f}")
print(f"  0.75 ln 1.5 = {0.75 * np.log(1.5):.4f}, 0.25 ln 0.5 = {0.25 * np.log(0.5):.4f}")

# 3. sigma girada de theta: W, a fórmula fechada e a cota de Klein
ln3 = np.log(3)
print(f"(0.75 - 0.25) ln 3 = {0.5 * ln3:.4f}")
for g in (30, 45, 60, 90):
    t = np.radians(g)
    sig = rot(t) @ rho @ rot(t).T
    q, V = np.linalg.eigh(sig)
    q, V = q[::-1], V[:, ::-1]
    W = (U.T @ V) ** 2
    r = W @ q
    s = S_rel(rho, sig)
    assert np.isclose(s, 0.5 * ln3 * np.sin(t) ** 2)
    assert np.isclose(s, np.sum(W * (p[:, None] * np.log(p)[:, None] - p[:, None] * np.log(q)[None, :])))
    assert s >= klp(p, r) - 1e-12
    print(f"theta = {g}: sigma = {sig.round(4).tolist()}, W = {W.round(4).tolist()}, S = {s:.4f}, r = {r.round(4).tolist()}, "
          f"cota KL(p || r) = {klp(p, r):.4f}, KL gaussianas = {KL_gauss(np.zeros(2), S, np.zeros(2), rot(t) @ S @ rot(t).T):.4f}")

# 4. o que a entropia relativa ignora e o que ela vê
D = np.diag([10.0, 1.0])
casos = [("deslocada", np.array([2.0, 2.0]), S),
         (r"$\times 2$", np.zeros(2), 4 * S),
         (r"girada $90^\circ$", np.zeros(2), rot(np.pi / 2) @ S @ rot(np.pi / 2).T),
         ("sem correlação", np.zeros(2), 2 * np.eye(2)),
         (r"$x_1 \times 10$", np.zeros(2), D @ S @ D),
         ("correlação 1", np.zeros(2), np.array([[2.0, 2.0], [2.0, 2.0]]))]
res = []
for nome, m, C in casos:
    s, k = S_rel(rho, rho_(C)), KL_gauss(np.zeros(2), S, m, C)
    res.append((s, k))
    print(f"{nome}: Sigma = {C.round(3).tolist()}, rho = {rho_(C).round(4).tolist()}, autovalores {np.linalg.eigvalsh(rho_(C))[::-1].round(4).tolist()}, "
          f"S(rho||sigma) = {s:.4f}, KL(P||Q) = {k:.4f}")
assert res[0][0] == 0 and abs(res[1][0]) < 1e-12 and np.isinf(res[5][0])
DSD = D @ S @ D
v_ = np.linalg.eigh(DSD)[1][:, -1]
print(f"x1 x 10: ângulo do eixo maior com x1 = {np.degrees(np.arctan(abs(v_[1] / v_[0]))):.2f} graus")
Qo = rot(0.7)
assert np.isclose(S_rel(Qo @ rho @ Qo.T, Qo @ sig0 @ Qo.T), s0)  # rodar as duas juntas não muda S

ang = np.linspace(0, 2 * np.pi, 300)
circ = np.array([np.cos(ang), np.sin(ang)])


def elipse(C, k=1.0):
    w, V = np.linalg.eigh(C)
    return V @ np.diag(np.sqrt(np.clip(w, 0, None))) @ circ * k


# figura 55: rho dos 6 pontos e as duas distribuições de 2 números
fig, ax1 = plt.subplots(figsize=(7, 5.8))
ax1.scatter(*X.T, s=110, color="k", zorder=3)
ax1.plot(*elipse(S), color="k", lw=1.5)
for i, (dx, dy) in enumerate(((0.15, 0.25), (0.3, -0.9))):
    v = U[:, i] * np.sqrt(4 * p[i]) * np.sign(U[0, i])
    ax1.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", lw=2.5, color=VERMELHO, mutation_scale=22))
    ax1.text(v[0] + dx, v[1] + dy, f"$p_{i + 1} = {p[i]:.2f}$", color=VERMELHO)
ax1.set(xlim=(-2.9, 2.9), ylim=(-2.9, 2.9), xlabel="$x_1$", ylabel="$x_2$", aspect="equal", xticks=[-2, 0, 2], yticks=[-2, 0, 2])
fig.tight_layout()
fig.savefig("informacao-e-divergencia_55a.svg", bbox_inches="tight")
plt.close(fig)
fig, ax2 = plt.subplots(figsize=(7, 4.7))
xs = np.array([0, 1])
ax2.bar(xs - 0.2, p, width=0.36, color=VERMELHO, label=rf"autovalores, $H(\rho) = {S_vn(rho):.3f}$")
ax2.bar(xs + 0.2, np.diag(rho), width=0.36, color=CINZA, label=f"diagonal, ${H_diag:.3f}$")
ax2.set(xticks=xs, xticklabels=["1", "2"], ylim=(0, 1.15), yticks=[0, 0.25, 0.5, 0.75])
ax2.legend(frameon=False, fontsize=19, loc="upper right")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_55b.svg", bbox_inches="tight")
plt.close(fig)

# figura 56: a elipse de rho em cada caso (vermelha) contra a dos 6 pontos (pontilhada)
fmt = lambda v: r"\infty" if np.isinf(v) else f"{v:.2f}"
for letra, (nome, m, C), (s, k) in zip("abcdef", casos, res):
    fig, ax = plt.subplots(figsize=(3.5, 3.7))
    ax.plot(*elipse(rho), color=CINZA, lw=2, ls=":")
    ax.plot(*elipse(rho_(C)), color=VERMELHO, lw=2.2)
    ax.set_title(f"{nome}\n$D = {fmt(s)}$, $D_{{KL}} = {fmt(k)}$", fontsize=19)
    ax.set(xlim=(-1.05, 1.05), ylim=(-1.05, 1.05), aspect="equal", xticks=[], yticks=[])
    for lado in ("left", "bottom"):
        ax.spines[lado].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_56{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# figura 57: S contra o giro, com a KL entre as gaussianas em cinza
th = np.linspace(0, np.pi / 2, 200)
Sth = 0.5 * ln3 * np.sin(th) ** 2
Kth = [KL_gauss(np.zeros(2), S, np.zeros(2), rot(t) @ S @ rot(t).T) for t in th]
fig, ax = plt.subplots(figsize=(7, 5.6))
ax.plot(np.degrees(th), Kth, color=CINZA, lw=2, ls="--", label="KL entre gaussianas")
ax.plot(np.degrees(th), Sth, color=VERMELHO, lw=2.5, label=r"$D(\rho \Vert \sigma_\theta)$")
for g in (45, 90):
    ax.scatter([g], [0.5 * ln3 * np.sin(np.radians(g)) ** 2], color="k", s=70, zorder=3)
    ax.text(g - 2, 0.5 * ln3 * np.sin(np.radians(g)) ** 2 + 0.04, f"{0.5 * ln3 * np.sin(np.radians(g)) ** 2:.3f}", ha="right", fontsize=19)
ax.set(xlabel=r"giro $\theta$ (graus)", ylabel="nats", xticks=[0, 45, 90], ylim=(0, 0.75))
ax.legend(frameon=False, fontsize=19, loc="upper left")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_57.svg", bbox_inches="tight")
plt.close(fig)
