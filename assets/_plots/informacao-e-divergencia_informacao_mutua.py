# KSG (algoritmo 1, k=3) contra a informação mútua exata da gaussiana bivariada
import numpy as np, matplotlib.pyplot as plt
from scipy.spatial import cKDTree
from scipy.special import digamma
from sklearn.feature_selection import mutual_info_regression

def ksg(x, y, k=3):
    x, y = x / x.std(), y / y.std()  # mesma escala que a referência; a norma do máximo depende dela
    n = len(x); xy = np.c_[x, y]
    # distância (norma do máximo) ao k-ésimo vizinho; o 1o resultado é o próprio ponto
    eps = cKDTree(xy).query(xy, k + 1, p=np.inf)[0][:, -1]
    r = np.nextafter(eps, 0)  # contagem estrita: distância < eps
    nx = cKDTree(x[:, None]).query_ball_point(x[:, None], r, p=np.inf, return_length=True) - 1
    ny = cKDTree(y[:, None]).query_ball_point(y[:, None], r, p=np.inf, return_length=True) - 1
    return digamma(k) + digamma(n) - np.mean(digamma(nx + 1) + digamma(ny + 1))

rng = np.random.default_rng(0)
n, rhos = 1000, np.round(np.arange(0, 0.951, 0.05), 2)
I_ex, I_est = -0.5 * np.log(1 - rhos**2) + 0.0, []
for rho in rhos:
    x = rng.standard_normal(n); y = rho * x + np.sqrt(1 - rho**2) * rng.standard_normal(n)
    I_est.append(ksg(x, y))
    if rho == 0.5:  # conferência com a implementação de referência
        sk = mutual_info_regression(x[:, None], y, n_neighbors=3, random_state=0)[0]
        print(f"rho=0.5: KSG próprio {I_est[-1]:.4f}, scikit-learn {sk:.4f}")
I_est = np.array(I_est)
r_lin = np.sqrt(1 - np.exp(-2 * np.clip(I_est, 0, None)))  # Linfoot da estimativa
for a, b, c, d in zip(rhos, I_ex, I_est, r_lin):
    print(f"rho={a:.2f}  I_exata={b:.4f}  I_KSG={c:.4f}  r_Linfoot={d:.4f}")

from pathlib import Path
from matplotlib import font_manager
for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 16, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True})
fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(rhos, I_ex, "k-", label="$I$ exata $= -\\frac{1}{2}\\ln(1-\\rho^2)$")
ax.plot(rhos, I_est, "o", color="0.55", label="KSG, $k=3$, $n=1000$ (nats)")
ax.plot(rhos, r_lin, "s", color="#c00", label="$r$ de Linfoot da estimativa")
ax.plot(rhos, rhos, "k:", label="$r=\\rho$")
ax.set_xlabel("$\\rho$ verdadeiro"); ax.legend(fontsize=11); fig.tight_layout()
fig.savefig("informacao-e-divergencia_7.svg")
