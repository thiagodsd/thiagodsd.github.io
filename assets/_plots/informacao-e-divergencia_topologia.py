# Figuras da seção "topologia" do post "informação e divergência": poliedros de Euler, complexos simpliciais,
# as 4 variáveis dos 6 pontos (x1, x2, x1 + x2, x1 - x2) e curvas de Euler
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib --with scipy python -I ../assets/_plots/informacao-e-divergencia_topologia.py
# grava img/informacao-e-divergencia_60a.svg a _60c, _61a a _61f, _62a a _62d, _63 e _64a a _64c, um painel por arquivo; todo número do texto sai dos print
from itertools import combinations
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 22, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False,
                     "axes.spines.right": False})
VERMELHO, CINZA = "#c00", "0.55"


# ---------- utilidades: complexo de cliques, característica de Euler e números de Betti ----------
def complexo(n, arestas):
    """Complexo de cliques: todo conjunto de vértices ligados dois a dois."""
    adj = {frozenset(a) for a in arestas}
    return [S for k in range(1, n + 1) for S in combinations(range(n), k)
            if all(frozenset(e) in adj for e in combinations(S, 2))]


def chi_betti(K):
    """chi pela soma alternada e Betti pelos postos das matrizes de bordo (coeficientes reais)."""
    por_dim = {}
    for S in K:
        por_dim.setdefault(len(S) - 1, []).append(tuple(S))
    chi = sum((-1) ** d * len(v) for d, v in por_dim.items())
    posto = {0: 0}
    for d in range(1, max(por_dim) + 2):
        lin, col = por_dim.get(d - 1, []), por_dim.get(d, [])
        idx = {s: i for i, s in enumerate(lin)}
        D = np.zeros((len(lin), len(col)))
        for j, S in enumerate(col):
            for i in range(len(S)):
                D[idx[S[:i] + S[i + 1:]], j] = (-1) ** i
        posto[d] = np.linalg.matrix_rank(D) if D.size else 0
    betti = [int(len(por_dim[d]) - posto[d] - posto[d + 1]) for d in sorted(por_dim)]
    assert chi == sum((-1) ** k * b for k, b in enumerate(betti))  # Euler-Poincaré
    return chi, betti


def contagem(K):
    m = max(len(S) for S in K)
    return [sum(len(S) == k + 1 for S in K) for k in range(m)]


def complexo_t(R, t):
    p = len(R)
    return complexo(p, [(i, j) for i, j in combinations(range(p), 2) if abs(R[i, j]) >= t])


def contribuicoes(R):
    # cada clique S com |S| >= 2 existe enquanto t <= min |r_ij| em S e contribui (-1)^(|S|-1)
    p = len(R)
    return [(min(abs(R[i, j]) for i, j in combinations(S, 2)), (-1) ** (k - 1))
            for k in range(2, p + 1) for S in combinations(range(p), k)]


def chi_t(contrib, p, t):
    return p + sum(s for v, s in contrib if v >= t - 1e-12)


def area(RP, RQ):
    cP, cQ, p = contribuicoes(RP), contribuicoes(RQ), len(RP)
    b = np.unique(np.clip([0.0, 1.0] + [v for v, _ in cP + cQ], 0, 1))
    return sum((b1 - b0) * abs(chi_t(cP, p, b1) - chi_t(cQ, p, b1)) for b0, b1 in zip(b[:-1], b[1:]))


# ---------- 1. poliedros de Euler: tetraedro, cubo e moldura (não exemplo) ----------
def arestas_de(faces):
    return {frozenset((f[i], f[(i + 1) % len(f)])) for f in faces for i in range(len(f))}


tetra_V = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
tetra_F = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
cubo_V = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], float)
cubo_F = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
# moldura: quadrado de lado 3 com furo de lado 1, espessura 0.6; 4 trapézios em cima, 4 embaixo, 4 faces de fora, 4 de dentro
fora = [(0, 0), (3, 0), (3, 3), (0, 3)]
dentro = [(1, 1), (2, 1), (2, 2), (1, 2)]
mold_V = np.array([[x, y, z] for z in (0, 0.6) for x, y in fora + dentro], float)  # 0-3 fora/baixo, 4-7 dentro/baixo, 8-11 fora/cima, 12-15 dentro/cima
mold_F = []
for i in range(4):
    j = (i + 1) % 4
    mold_F += [(i, j, 4 + j, 4 + i), (8 + i, 8 + j, 12 + j, 12 + i), (i, j, 8 + j, 8 + i), (4 + i, 4 + j, 12 + j, 12 + i)]
poliedros = []
for nome, V, F in (("tetraedro", tetra_V, tetra_F), ("cubo", cubo_V, cubo_F), ("moldura", mold_V, mold_F)):
    nV, nA, nF = len(V), len(arestas_de(F)), len(F)
    print(f"{nome}: V = {nV}, A = {nA}, F = {nF}, V - A + F = {nV - nA + nF}")
    poliedros.append((nome, V, F, nV, nA, nF))
assert [p[3] - p[4] + p[5] for p in poliedros] == [2, 2, 0]
# cubo com cada face cortada pela diagonal: 6 arestas e 6 faces a mais, a soma não muda
print("cubo triangulado: V - A + F =", 8, "-", 12 + 6, "+", 12, "=", 8 - 18 + 12)
# o tetraedro oco é um complexo simplicial: 4 vértices, 6 arestas, 4 triângulos, sem o sólido
tetra_oco = [S for k in (1, 2, 3) for S in combinations(range(4), k)]
print("tetraedro oco: contagem", contagem(tetra_oco), "chi, Betti =", chi_betti(tetra_oco))
# a moldura com cada face cortada pela diagonal vira complexo simplicial: superfície do toro
tri = {tuple(sorted(T)) for a, b, c, d in mold_F for T in ((a, b, c), (a, c, d))}
mold_K = sorted({tuple(sorted(S)) for T in tri for k in (1, 2, 3) for S in combinations(T, k)}, key=lambda S: (len(S), S))
print("moldura triangulada: contagem", contagem(mold_K), "chi, Betti =", chi_betti(mold_K))
assert chi_betti(mold_K) == (0, [1, 2, 1]) and chi_betti(tetra_oco) == (2, [1, 0, 1])

for letra, (nome, V, F, nV, nA, nF) in zip("abc", poliedros):
    fig = plt.figure(figsize=(6.5, 5.7))
    ax = fig.add_subplot(projection="3d")
    cor = VERMELHO if nome == "moldura" else "k"
    ax.add_collection3d(Poly3DCollection([V[list(f)] for f in F], facecolor="0.88", edgecolor=cor, lw=1.6, alpha=0.75))
    ax.scatter(*V.T, color=cor, s=30, depthshade=False)
    lo, hi = V.min(0), V.max(0)
    c, r = (lo + hi) / 2, (hi - lo).max() / 2
    ax.set(xlim=(c[0] - r, c[0] + r), ylim=(c[1] - r, c[1] + r), zlim=(c[2] - r, c[2] + r))
    ax.set_box_aspect((1, 1, 1))
    ax.set_axis_off()
    ax.view_init(elev={"tetraedro": 12, "cubo": 20, "moldura": 35}[nome], azim={"tetraedro": -15, "cubo": -60, "moldura": -60}[nome])
    ax.set_title(f"${nV} - {nA} + {nF} = {nV - nA + nF}$", color=cor, pad=-4)
    fig.savefig(f"informacao-e-divergencia_60{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# ---------- 2. construindo o triângulo peça por peça ----------
passos = [("3 vértices", [(0,), (1,), (2,)]),
          ("aresta 1-2", [(0,), (1,), (2,), (0, 1)]),
          ("aresta 2-3", [(0,), (1,), (2,), (0, 1), (1, 2)]),
          ("aresta 1-3", [(0,), (1,), (2,), (0, 1), (1, 2), (0, 2)]),
          ("face 1-2-3", [(0,), (1,), (2,), (0, 1), (1, 2), (0, 2), (0, 1, 2)])]
P3 = np.array([[0, 0], [1, 0], [0.5, 0.87]])
for letra, (rot, K) in zip("abcde", passos):
    fig, ax = plt.subplots(figsize=(4, 3.8))
    chi, b = chi_betti(K)
    print(f"{rot}: contagem {contagem(K)}, chi = {chi}, Betti = {b}")
    novo = K[-1]
    for S in K:
        cor = VERMELHO if (S == novo and len(passos[0][1]) < len(K)) else "k"
        if len(S) == 3:
            ax.add_patch(Polygon(P3, closed=True, facecolor=VERMELHO, alpha=0.45, lw=0))
        elif len(S) == 2:
            ax.plot(*P3[list(S)].T, color=cor, lw=3)
    ax.scatter(*P3.T, s=110, color="k", zorder=3)
    b1 = b[1] if len(b) > 1 else 0
    ax.set_title(rf"$\chi = {chi}$", pad=4)
    ax.text(0.5, -0.33, rf"$\beta_0 = {b[0]},\ \beta_1 = {b1}$", ha="center", fontsize=20)
    ax.set(xlim=(-0.2, 1.2), ylim=(-0.45, 1.0), aspect="equal")
    ax.set_axis_off()
    fig.savefig(f"informacao-e-divergencia_61{letra}.svg", bbox_inches="tight")
    plt.close(fig)
# não exemplo: a face sem a aresta 1-3 não é complexo (falta um subconjunto da face)
fig, ax = plt.subplots(figsize=(4, 3.8))
ax.add_patch(Polygon(P3, closed=True, facecolor="0.8", lw=0))
ax.plot(*P3[[0, 1]].T, color="k", lw=3)
ax.plot(*P3[[1, 2]].T, color="k", lw=3)
ax.plot(*P3[[0, 2]].T, color=VERMELHO, lw=2.5, ls=":")
ax.scatter(*P3.T, s=110, color="k", zorder=3)
ax.set_title("não é complexo", color=VERMELHO, pad=4, fontsize=20)
ax.set(xlim=(-0.2, 1.2), ylim=(-0.45, 1.0), aspect="equal")
ax.set_axis_off()
fig.savefig("informacao-e-divergencia_61f.svg", bbox_inches="tight")
plt.close(fig)

# ---------- 3. as 4 variáveis dos 6 pontos ----------
X = np.array([[2, 1], [-2, -1], [1, 2], [-1, -2], [1, -1], [-1, 1]], dtype=float)
V4 = np.column_stack([X[:, 0], X[:, 1], X[:, 0] + X[:, 1], X[:, 0] - X[:, 1]])
NOMES = ["x1", "x2", "x1+x2", "x1-x2"]
print("x1 + x2 nos 6 pontos:", V4[:, 2].tolist(), " x1 - x2:", V4[:, 3].tolist())
R2 = np.corrcoef(X.T)
print(f"2 variáveis: r = {R2[0, 1]:.2f}; chi(t <= 0.5) = {chi_betti(complexo_t(R2, 0.5))[0]}, chi(t > 0.5) = {chi_betti(complexo_t(R2, 0.6))[0]}")
R = np.corrcoef(V4.T)
print("R das 4 variáveis:\n", np.round(R, 3))
assert np.allclose(R, [[1, .5, np.sqrt(3) / 2, .5], [.5, 1, np.sqrt(3) / 2, -.5],
                       [np.sqrt(3) / 2, np.sqrt(3) / 2, 1, 0], [.5, -.5, 0, 1]])
print("ângulos (graus):", {f"{NOMES[i]}-{NOMES[j]}": round(float(np.degrees(np.arccos(R[i, j]))), 1)
                           for i, j in combinations(range(4), 2)})
print("autovalores de R:", np.round(np.linalg.eigvalsh(R), 3), "(postos 2: as 4 variáveis vivem num plano)")
for t in (0.9, 0.7, 0.5, 0.0):
    K = complexo_t(R, t)
    print(f"4 variáveis, t = {t}: contagem {contagem(K)}, chi, Betti = {chi_betti(K)}")
c4 = contribuicoes(R)
print("cliques (min |r|, sinal):", sorted((round(v, 3), s) for v, s in c4))
assert [chi_t(c4, 4, t) for t in (0.9, 0.7, 0.5, 0.0)] == [4, 2, 1, 1]

fig, ax = plt.subplots(figsize=(5.5, 5.5))
ang = {"x1": 30, "x2": -30, "x1+x2": 0, "x1-x2": 90}  # c1 e c2 a 60 graus, como no cosseno 0.5
vec = {k: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]) for k, a in ang.items()}
vec["x1+x2"] *= np.sqrt(3)  # comprimento de c1 + c2 em unidades de |c1|
ax.plot(*np.array([[0, 0], vec["x1"], vec["x1+x2"], vec["x2"], [0, 0]]).T, color=CINZA, lw=1, ls="--")
ax.plot(*np.array([vec["x2"], vec["x1"]]).T, color=CINZA, lw=1, ls="--")
rot = {"x1": "$x_1$", "x2": "$x_2$", "x1+x2": "$x_1 + x_2$", "x1-x2": "$x_1 - x_2$"}
off = {"x1": (0.05, 0.05), "x2": (0.05, -0.25), "x1+x2": (0.08, -0.08), "x1-x2": (0.08, -0.05)}
for k, v in vec.items():
    cor = VERMELHO if k == "x1-x2" else "k"
    ax.annotate("", v, (0, 0), arrowprops=dict(arrowstyle="-|>", color=cor, lw=2.2, mutation_scale=22))
    ax.text(v[0] + off[k][0], v[1] + off[k][1], rot[k], color=cor, fontsize=20)
ax.set(xlim=(-0.2, 2.9), ylim=(-1.2, 1.35), aspect="equal")
ax.set_axis_off()
ax.set_title(r"$r = \cos \theta$", pad=4)
fig.savefig("informacao-e-divergencia_62a.svg", bbox_inches="tight")
plt.close(fig)
POS = np.array([[0, 0.8], [0, -0.8], [-1, 0], [1, 0]])  # x1 em cima, x2 embaixo, soma à esquerda, diferença à direita
LBL = ["$x_1$", "$x_2$", "$x_1{+}x_2$", "$x_1{-}x_2$"]
anterior = set()
for letra, t in zip("bcd", (0.9, 0.7, 0.5)):
    fig, ax = plt.subplots(figsize=(5.5, 5.5))
    K = complexo_t(R, t)
    chi, _ = chi_betti(K)
    for S in K:
        cor = VERMELHO if S not in anterior else "k"
        if len(S) == 3:
            ax.add_patch(Polygon(POS[list(S)], closed=True, facecolor=cor, alpha=0.3, lw=0))
        elif len(S) == 2:
            ax.plot(*POS[list(S)].T, color=cor, lw=3)
    anterior = set(K)
    ax.scatter(*POS.T, s=130, color="k", zorder=3)
    for (x, y), l, (dx, dy) in zip(POS, LBL, [(0.1, 0.12), (0.1, -0.3), (-0.55, 0.2), (-0.2, 0.2)]):
        ax.text(x + dx, y + dy, l, fontsize=19)
    ax.set_title(rf"$t = {t},\ \chi = {chi}$", pad=4)
    ax.set(xlim=(-1.4, 1.5), ylim=(-1.25, 1.25), aspect="equal")
    ax.set_axis_off()
    fig.savefig(f"informacao-e-divergencia_62{letra}.svg", bbox_inches="tight")
    plt.close(fig)

# ---------- 4. distância entre curvas: as 4 variáveis contra 4 independentes ----------
I4 = np.eye(4)
D4 = area(R, I4)
print(f"D(4 variáveis, independentes) = {D4:.4f} = 3 x 0.5 + 2 x ({np.sqrt(3) / 2:.4f} - 0.5) = {1.5 + 2 * (np.sqrt(3) / 2 - 0.5):.4f}")
assert np.isclose(D4, 1.5 + 2 * (np.sqrt(3) / 2 - 0.5))
tt = np.linspace(0.0005, 1, 2000)
yP = np.array([chi_t(c4, 4, x) for x in tt])
yQ = np.array([chi_t(contribuicoes(I4), 4, x) for x in tt])
fig, ax = plt.subplots(figsize=(8, 6))
ax.fill_between(tt, yP, yQ, step="post", color=VERMELHO, alpha=0.3, lw=0)
ax.step(tt, yQ, where="post", color=CINZA, lw=2.5)
ax.step(tt, yP, where="post", color="k", lw=2.5)
ax.text(0.05, 4.15, "independentes", color=CINZA, fontsize=20)
ax.text(0.05, 1.2, "as 4 variáveis", fontsize=20)
ax.text(0.45, 2.7, f"área {D4:.2f}", color=VERMELHO, fontsize=20)
ax.set(xlabel="limiar $t$", ylabel=r"$\chi(t)$", xlim=(0, 1), ylim=(0, 4.8), yticks=[0, 1, 2, 3, 4])
fig.tight_layout()
fig.savefig("informacao-e-divergencia_63.svg", bbox_inches="tight")
plt.close(fig)

# ---------- 5. laços: um ciclo de 4, e o ciclo de 8 contra dois ciclos de 4 (não exemplo) ----------
def ciclo(p, pares, r=0.4):
    M = np.eye(p)
    for i, j in pares:
        M[i, j] = M[j, i] = r
    return M


C4 = ciclo(4, [(i, (i + 1) % 4) for i in range(4)])
print(f"ciclo de 4: autovalores {np.round(np.linalg.eigvalsh(C4), 3)}; t = 0.3: contagem {contagem(complexo_t(C4, 0.3))}, "
      f"chi, Betti = {chi_betti(complexo_t(C4, 0.3))}; t = 0: {chi_betti(complexo_t(C4, 0.0))}")
anel8 = [(i, (i + 1) % 8) for i in range(8)]
dois4 = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4)]
R8, R44 = ciclo(8, anel8), ciclo(8, dois4)
print(f"menor autovalor: ciclo de 8 {np.linalg.eigvalsh(R8).min():.3f}, dois ciclos de 4 {np.linalg.eigvalsh(R44).min():.3f}")
for t in (0.0, 0.3, 0.6):
    print(f"t = {t}: ciclo de 8 -> {chi_betti(complexo_t(R8, t))}, dois ciclos de 4 -> {chi_betti(complexo_t(R44, t))}")
D8 = area(R8, R44)
print(f"D(ciclo de 8, dois ciclos de 4) = {D8:.4f}")
assert D8 == 0 and chi_betti(complexo_t(R8, 0.3))[1] != chi_betti(complexo_t(R44, 0.3))[1]

T03 = r"$t = 0.3$: $8 - 8 = 0$" + "\n"  # o título comum aos dois ciclos vai em cada um
fig, ax = plt.subplots(figsize=(4.5, 3.8))
a8 = np.linspace(0, 2 * np.pi, 9)[:-1] + np.pi / 8
P8 = np.column_stack([np.cos(a8), np.sin(a8)])
ax.plot(*np.vstack([P8, P8[:1]]).T, color="k", lw=2.5)
ax.scatter(*P8.T, s=90, color="k", zorder=3)
ax.set_title(T03 + r"$\beta_0 = 1,\ \beta_1 = 1$", fontsize=20)
ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25), aspect="equal")
ax.set_axis_off()
fig.savefig("informacao-e-divergencia_64a.svg", bbox_inches="tight")
plt.close(fig)
fig, ax = plt.subplots(figsize=(4.5, 3.8))
for dx in (-0.65, 0.65):
    Q = np.array([[dx - 0.45, -0.45], [dx + 0.45, -0.45], [dx + 0.45, 0.45], [dx - 0.45, 0.45]])
    ax.plot(*np.vstack([Q, Q[:1]]).T, color=VERMELHO, lw=2.5)
    ax.scatter(*Q.T, s=90, color=VERMELHO, zorder=3)
ax.set_title(T03 + r"$\beta_0 = 2,\ \beta_1 = 2$", fontsize=20, color=VERMELHO)
ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25), aspect="equal")
ax.set_axis_off()
fig.savefig("informacao-e-divergencia_64b.svg", bbox_inches="tight")
plt.close(fig)
fig, ax = plt.subplots(figsize=(7.4, 3.6))
y8 = np.array([chi_t(contribuicoes(R8), 8, x) for x in tt])
y44 = np.array([chi_t(contribuicoes(R44), 8, x) for x in tt])
assert np.array_equal(y8, y44)
ax.step(tt, y8, where="post", color="k", lw=4)
ax.step(tt, y44, where="post", color=VERMELHO, lw=2, ls="--")
ax.set(xlabel="limiar $t$", ylabel=r"$\chi(t)$", xlim=(0, 1), ylim=(-0.5, 8.8), yticks=[0, 4, 8])
fig.savefig("informacao-e-divergencia_64c.svg", bbox_inches="tight")
plt.close(fig)

# ---------- 6. custo e o Exemplo (mesma conta do informacao-e-divergencia_euler.py, semente 7) ----------
print(f"subconjuntos não vazios: 8 variáveis {2**8 - 1}, 100 variáveis {2**100 - 1:.3e}")
rng = np.random.default_rng(7)
fl = rng.normal(size=(300, 2))
XP = np.repeat(fl, 4, axis=1) + 0.5 * rng.normal(size=(300, 8))
XQ = rng.normal(size=(300, 8))
RP, RQ = np.corrcoef(XP.T), np.corrcoef(XQ.T)
print(f"Exemplo: |r| dentro do bloco >= {min(abs(RP[i, j]) for i, j in combinations(range(4), 2)):.3f}, "
      f"entre blocos <= {np.abs(RP[:4, 4:]).max():.3f}, em Q <= {np.abs(RQ[np.triu_indices(8, 1)]).max():.3f}; "
      f"chi_P(0.5) = {chi_t(contribuicoes(RP), 8, 0.5)}, chi_Q(0.5) = {chi_t(contribuicoes(RQ), 8, 0.5)}, "
      f"área {area(RP, RQ):.4f}")
