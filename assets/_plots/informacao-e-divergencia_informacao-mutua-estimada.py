# Figuras e números da seção "informação mútua estimada" do post "informação e divergência", a partir da amostra de 6 pontos
# rodar de dentro de img/:
#   uv run -q --no-project --with matplotlib --with scipy python -I ../assets/_plots/informacao-e-divergencia_informacao-mutua-estimada.py
# grava img/informacao-e-divergencia_50a.svg, _50b.svg, _51a.svg, _51b.svg e _52.svg; todo número do texto sai dos print
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import Rectangle
from scipy import integrate, stats
from scipy.spatial import cKDTree
from scipy.special import digamma

for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 22, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False,
                     "axes.spines.right": False})
VERMELHO, CINZA, CLARO = "#c00", "0.55", "0.88"


def ksg(x, y, k=3):
    """Algoritmo 1 de Kraskov, Stögbauer e Grassberger (2004), norma do máximo, contagem estrita."""
    x, y = x / x.std(), y / y.std()
    n = len(x); xy = np.c_[x, y]
    r = np.nextafter(cKDTree(xy).query(xy, k + 1, p=np.inf)[0][:, -1], 0)
    nx = cKDTree(x[:, None]).query_ball_point(x[:, None], r, p=np.inf, return_length=True) - 1
    ny = cKDTree(y[:, None]).query_ball_point(y[:, None], r, p=np.inf, return_length=True) - 1
    return digamma(k) + digamma(n) - np.mean(digamma(nx + 1) + digamma(ny + 1))


linfoot = lambda I: np.sqrt(1 - np.exp(-2 * max(I, 0.0)))

# a amostra das partes anteriores
X = np.array([[2, 1], [-2, -1], [1, 2], [-1, -2], [1, -1], [-1, 1]], dtype=float)
S = X.T @ X / len(X)
assert np.allclose(S, [[2, 1], [1, 2]])
rho = S[0, 1] / np.sqrt(S[0, 0] * S[1, 1])
I_g = -0.5 * np.log(1 - rho**2)
print(f"rho = {rho}, I da gaussiana = -1/2 ln(1 - rho^2) = {I_g:.4f} nat")

# 1. a informação mútua como soma de entropias diferenciais
h1 = 0.5 * np.log(2 * np.pi * np.e * S[0, 0])
h12 = 0.5 * np.log((2 * np.pi * np.e) ** 2 * np.linalg.det(S))
print(f"h(x1) = h(x2) = {h1:.4f}, h(x1, x2) = {h12:.4f}, h(x1) + h(x2) - h(x1, x2) = {2 * h1 - h12:.4f}")
assert np.isclose(2 * h1 - h12, I_g)
A = np.diag([10.0, 1.0])  # x1 em unidade 10 vezes menor
S10 = A @ S @ A
h1_10 = 0.5 * np.log(2 * np.pi * np.e * S10[0, 0])
h12_10 = 0.5 * np.log((2 * np.pi * np.e) ** 2 * np.linalg.det(S10))
print(f"x1 vezes 10: h(x1) = {h1_10:.4f} (+{h1_10 - h1:.4f} = ln 10), h(x1, x2) = {h12_10:.4f} (+{h12_10 - h12:.4f}), "
      f"I = {h1_10 + h1 - h12_10:.4f}")
assert np.isclose(h1_10 + h1 - h12_10, I_g)

# 2. Linfoot
print(f"Linfoot dos 6 pontos: e^(-2I) = {np.exp(-2 * I_g):.4f}, r = {linfoot(I_g):.4f}")
assert np.isclose(linfoot(I_g), 0.5)
Xr = X * [1, -1]  # reflexão: x2 troca de sinal
rho_r = np.corrcoef(Xr.T)[0, 1]
print(f"refletidos (x2 -> -x2): correlação {rho_r:.2f}, I = {-0.5 * np.log(1 - rho_r**2):.4f}, r = {linfoot(-0.5 * np.log(1 - rho_r**2)):.4f}")

# 3. o não exemplo: dependência que a correlação não vê
rng = np.random.default_rng(7)
xp = rng.standard_normal(5000); yp = xp**2 + 0.5 * rng.standard_normal(5000)
I_p = ksg(xp, yp)
print(f"parábola y = x^2 + z, n = 5000: Pearson {np.corrcoef(xp, yp)[0, 1]:+.4f}, I_KSG = {I_p:.4f}, r_Linfoot = {linfoot(I_p):.4f}")
# 3b. a varredura do Exemplo com rho de 0 a 0.95 (mesma semente e ordem de informacao-e-divergencia_informacao_mutua.py)
rng0 = np.random.default_rng(0)
varr, amostra = {}, {}
for r_ in np.round(np.arange(0, 0.951, 0.05), 2):
    x = rng0.standard_normal(1000); y = r_ * x + np.sqrt(1 - r_**2) * rng0.standard_normal(1000)
    varr[r_], amostra[r_] = ksg(x, y), (x, y)
for r_ in (0.05, 0.5):
    print(f"rho = {r_}: I exata {-0.5 * np.log(1 - r_**2):.4f}, I_KSG(n = 1000) {varr[r_]:.4f}, r_Linfoot {linfoot(varr[r_]):.4f}")
assert abs(varr[0.5] - 0.1470) < 5e-5 and abs(varr[0.05] - 0.0376) < 5e-5

G = np.sqrt(2) * np.c_[amostra[0.5]]  # o sorteio de rho = 0.5, na escala de S (o KSG padroniza, então a estimativa é a mesma)
I_G = ksg(*G.T)
print(f"gaussiana com S, n = 1000: Pearson {np.corrcoef(G.T)[0, 1]:+.4f}, I_KSG = {I_G:.4f} (exata {I_g:.4f})")

fig, a1 = plt.subplots(figsize=(7, 5.5))
a1.scatter(*G.T, s=6, color=CINZA, lw=0)
a1.scatter(*X.T, s=110, color="k", zorder=3)
a1.set(xlim=(-5, 5), ylim=(-5, 5), aspect="equal", xlabel="$x_1$", ylabel="$x_2$")
a1.set_title(f"$\\rho = {np.corrcoef(G.T)[0, 1]:.2f}$, $\\hat{{I}} = {I_G:.2f}$ nat", fontsize=22)
fig.tight_layout()
fig.savefig("informacao-e-divergencia_50a.svg", bbox_inches="tight")
fig, a2 = plt.subplots(figsize=(7, 5.5))
a2.scatter(xp[:1000], yp[:1000], s=6, color=CINZA, lw=0)
t = np.linspace(-3.2, 3.2, 200)
a2.plot(t, t**2, color=VERMELHO, lw=2.5)
a2.text(1.2, 8.3, "$y = x^2$", color=VERMELHO)
a2.set(xlim=(-3.5, 3.5), ylim=(-2, 11), xlabel="$x$", ylabel="$y$")
a2.set_title(f"$\\rho = {abs(np.corrcoef(xp, yp)[0, 1]):.2f}$, $\\hat{{I}} = {I_p:.2f}$ nat", fontsize=22)  # abs: evita o "-0.00"
fig.tight_layout()
fig.savefig("informacao-e-divergencia_50b.svg", bbox_inches="tight")

# 4. KSG à mão nos 6 pontos, k = 1
print("\nKSG nos 6 pontos, k = 1, norma do máximo, contagem estrita")
N, k = len(X), 1
assert np.isclose(-1.0, digamma(1) - digamma(2))  # k = 1, N = 2: E[ln U] = -1
print(f"k = 1, N = 2: E[ln p] = -1 = psi(1) - psi(2) = {digamma(1) - digamma(2):.4f}; ln(1/2) = {np.log(0.5):.4f}")
linhas = []
for i in range(N):
    d = np.max(np.abs(X - X[i]), axis=1); d[i] = np.inf
    eps = np.sort(d)[k - 1]
    nx = int(np.sum(np.abs(X[:, 0] - X[i, 0]) < eps)) - 1
    ny = int(np.sum(np.abs(X[:, 1] - X[i, 1]) < eps)) - 1
    linhas.append((eps, nx, ny, digamma(nx + 1) + digamma(ny + 1)))
    print(f"  ponto {X[i].astype(int).tolist()}: eps = {eps:.0f}, n_x = {nx}, n_y = {ny}, "
          f"psi(n_x+1) + psi(n_y+1) = {linhas[-1][3]:.4f}")
media = np.mean([l[3] for l in linhas])
I6 = digamma(k) + digamma(N) - media
print(f"psi(1) = {digamma(1):.4f}, psi(2) = {digamma(2):.4f}, psi(3) = {digamma(3):.4f}, psi(6) = {digamma(6):.4f}")
print(f"média = {media:.4f}, I_KSG(6 pontos, k = 1) = {I6:.4f} nat, {I6 / I_g:.1f} vezes {I_g:.4f}")
assert np.isclose(I6, 0.6167, atol=1e-4)

for letra, i0 in (("a", 0), ("b", 4)):
    fig, ax = plt.subplots(figsize=(7, 6.5))
    eps0, nx0, ny0, _ = linhas[i0]
    xi, yi = X[i0]
    ax.axvspan(xi - eps0, xi + eps0, color=CLARO, lw=0)
    ax.axhspan(yi - eps0, yi + eps0, color=CLARO, lw=0)
    ax.add_patch(Rectangle((xi - eps0, yi - eps0), 2 * eps0, 2 * eps0, fill=False, ec=VERMELHO, lw=2.5))
    ax.scatter(*X.T, s=110, color="k", zorder=3)
    ax.scatter([xi], [yi], s=160, color=VERMELHO, zorder=4)
    cont = [j for j in range(N) if j != i0 and (abs(X[j, 0] - xi) < eps0 or abs(X[j, 1] - yi) < eps0)]
    ax.scatter(*X[cont].T, s=520, facecolors="none", edgecolors=VERMELHO, lw=2, zorder=4)
    ax.set_title(f"$({xi:.0f}, {yi:.0f})$: $\\epsilon = {eps0:.0f}$, $n_x = {nx0}$, $n_y = {ny0}$", fontsize=22)
    ax.set(xlim=(-3.3, 3.3), ylim=(-3.3, 3.3), aspect="equal", xlabel="$x_1$", ylabel="$x_2$", xticks=[-2, 0, 2], yticks=[-2, 0, 2])
    fig.tight_layout()
    fig.savefig(f"informacao-e-divergencia_51{letra}.svg", bbox_inches="tight")

# 6. Linfoot: curva r(I), com o caso dos 6 pontos e o erro pequeno de I perto de zero
I_ex05, I_est05 = -0.5 * np.log(1 - 0.05**2), varr[0.05]
print(f"perto de zero: r(I) = sqrt(2 I) aproximado; I {I_ex05:.4f} -> r {linfoot(I_ex05):.4f}; I {I_est05:.4f} -> r {linfoot(I_est05):.4f}; "
      f"sqrt(2 * {I_est05:.4f}) = {np.sqrt(2 * I_est05):.4f}")
erro = I_est05 - I_ex05
print(f"o mesmo erro de {erro:.4f} nat: perto de zero muda r em {linfoot(I_est05) - linfoot(I_ex05):.4f}; "
      f"em I = {I_g:.4f} muda r de 0.5 para {linfoot(I_g + erro):.4f} (+{linfoot(I_g + erro) - 0.5:.4f}); "
      f"razão {(linfoot(I_est05) - linfoot(I_ex05)) / (linfoot(I_g + erro) - 0.5):.2f}")
fig, ax = plt.subplots(figsize=(7, 5.6))
Ic = np.linspace(0, 0.6, 400)
ax.plot(Ic, np.sqrt(1 - np.exp(-2 * Ic)), "k", lw=2)
ax.plot([I_g, I_g, 0], [0, 0.5, 0.5], color=CINZA, ls=":", lw=1.5)
ax.scatter([I_g], [0.5], s=120, color="k", zorder=3)
ax.text(0.2, 0.45, "6 pontos", fontsize=18)
for Iv in (I_ex05, I_est05):
    ax.plot([Iv, Iv, 0], [0, linfoot(Iv), linfoot(Iv)], color=VERMELHO, lw=1.5, ls="--")
ax.scatter([I_ex05, I_est05], [linfoot(I_ex05), linfoot(I_est05)], s=90, color=VERMELHO, zorder=3)
ax.plot([I_g + erro, I_g + erro, 0], [0, linfoot(I_g + erro), linfoot(I_g + erro)], color=VERMELHO, lw=1.5, ls="--")
ax.scatter([I_g + erro], [linfoot(I_g + erro)], s=90, color=VERMELHO, zorder=3)
ax.text(0.21, 0.1, f"$I$ de {I_ex05:.4f} a {I_est05:.4f}:\n$r$ de {linfoot(I_ex05):.2f} a {linfoot(I_est05):.2f}",
        color=VERMELHO, fontsize=17)
ax.set(xlim=(0, 0.6), ylim=(0, 0.85), xlabel="$I$ (nat)", ylabel="$r$ de Linfoot")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_52.svg", bbox_inches="tight")

# 7. Ross (2014): rótulo discreto c = [x1 > 0] contra x2 contínua, na gaussiana com S
def ross(c, y, k=3):
    n = len(y); m = np.empty(n); nc = np.empty(n)
    for lab in np.unique(c):
        sel = c == lab
        d = cKDTree(y[sel, None]).query(y[sel, None], k + 1)[0][:, -1]  # k-ésimo vizinho com o mesmo rótulo
        m[sel] = cKDTree(y[:, None]).query_ball_point(y[sel, None], d, return_length=True) - 1  # todos, dentro do raio
        nc[sel] = sel.sum()
    return digamma(n) - np.mean(digamma(nc)) + digamma(k) - np.mean(digamma(m))


sd = np.sqrt(S[0, 0] - S[0, 1] ** 2 / S[1, 1])  # x1 dado x2 é N(x2 / 2, 1.5)
hb = lambda p: -(p * np.log(p) + (1 - p) * np.log1p(-p))
H_cond = integrate.quad(lambda v: stats.norm.pdf(v, 0, np.sqrt(2)) * hb(stats.norm.cdf(v / 2 / sd)), -15, 15)[0]
I_cd = np.log(2) - H_cond
rngr = np.random.default_rng(3)
est = []
for _ in range(100):
    Gr = rngr.multivariate_normal([0, 0], S, size=1000)
    est.append(ross((Gr[:, 0] > 0).astype(int), Gr[:, 1]))
print(f"\nRoss: c = [x1 > 0], y = x2: I exata = ln 2 - H(c | x2) = {np.log(2):.4f} - {H_cond:.4f} = {I_cd:.4f} nat; "
      f"estimada com n = 1000, k = 3, 100 sorteios: média {np.mean(est):.4f}, desvio-padrão {np.std(est):.4f}")
assert abs(np.mean(est) - I_cd) < 0.005

# 8. matriz de Linfoot: com 2 variáveis é sempre PSD; com 4 pode não ser (mesma semente de informacao-e-divergencia_linfoot.py)
print(f"\nLinfoot 2x2 dos 6 pontos: autovalores {np.linalg.eigvalsh([[1, 0.5], [0.5, 1]]).round(4).tolist()}")
ang = np.deg2rad([0, 45, 90, 135])
R = 0.9 * np.cos(ang[:, None] - ang[None, :]) + 0.1 * np.eye(4)
print(f"R: autovalores {(np.linalg.eigvalsh(R).round(4) + 0.0).tolist()}; |R|: {(np.linalg.eigvalsh(np.abs(R)).round(4) + 0.0).tolist()}"
      f"; 1 - 0.9 sqrt(2) = {1 - 0.9 * np.sqrt(2):.4f}")
Xq = np.random.default_rng(2).multivariate_normal(np.zeros(4), R, size=2000)
L = np.eye(4)
for i in range(4):
    for j in range(i + 1, 4):
        L[i, j] = L[j, i] = linfoot(ksg(Xq[:, i], Xq[:, j]))
print(f"Linfoot estimado pelo KSG, n = 2000: menor autovalor {np.linalg.eigvalsh(L).min():.4f}")
D = np.diag([1.0, 2.0, 5.0, 10.0])
print(f"D |R| D, desvios 1, 2, 5, 10: autovalores {(np.linalg.eigvalsh(D @ np.abs(R) @ D).round(4) + 0.0).tolist()}")
assert np.sum(np.linalg.eigvalsh(D @ np.abs(R) @ D) < 0) == np.sum(np.linalg.eigvalsh(np.abs(R)) < 0) == 1

# 9. dependência que só aparece com três: x, y sinais independentes e z = x y
P = {(x, y, x * y): 0.25 for x in (-1, 1) for y in (-1, 1)}
def I_pares(i, j):
    pij, pi, pj = {}, {}, {}
    for s, p in P.items():
        pij[s[i], s[j]] = pij.get((s[i], s[j]), 0) + p; pi[s[i]] = pi.get(s[i], 0) + p; pj[s[j]] = pj.get(s[j], 0) + p
    return sum(p * np.log(p / (pi[a] * pj[b])) for (a, b), p in pij.items())
pares = [I_pares(0, 1), I_pares(0, 2), I_pares(1, 2)]
I_z_xy = np.log(2)  # z é função de (x, y): I(z; x, y) = H(z) = ln 2
print(f"z = x y: I par a par = {[round(float(v), 4) for v in pares]}, I(z; (x, y)) = H(z) = {I_z_xy:.4f} nat")
assert np.allclose(pares, 0)
