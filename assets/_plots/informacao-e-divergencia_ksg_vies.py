# Viés do KSG (k=3) e do r de Linfoot em amostra pequena: média de 300 réplicas
import numpy as np
from scipy.spatial import cKDTree
from scipy.special import digamma

def ksg(x, y, k=3):
    x, y = x / x.std(), y / y.std()
    n = len(x); xy = np.c_[x, y]
    r = np.nextafter(cKDTree(xy).query(xy, k + 1, p=np.inf)[0][:, -1], 0)
    nx = cKDTree(x[:, None]).query_ball_point(x[:, None], r, p=np.inf, return_length=True) - 1
    ny = cKDTree(y[:, None]).query_ball_point(y[:, None], r, p=np.inf, return_length=True) - 1
    return digamma(k) + digamma(n) - np.mean(digamma(nx + 1) + digamma(ny + 1))

rng = np.random.default_rng(1)
for rho in (0.0, 0.1, 0.5, 0.9):
    I_ex = -0.5 * np.log(1 - rho**2) + 0.0
    for n in (50, 200, 1000):
        est = []
        for _ in range(300):
            x = rng.standard_normal(n); y = rho * x + np.sqrt(1 - rho**2) * rng.standard_normal(n)
            est.append(ksg(x, y))
        est = np.array(est); cort = np.maximum(est, 0)  # corte em zero, como na referência
        r = np.sqrt(1 - np.exp(-2 * cort))
        print(f"rho={rho:.1f} n={n:4d}  I={I_ex:.4f}  vies_bruto={est.mean() - I_ex:+.4f}  "
              f"dp={est.std():.4f}  vies_cortado={cort.mean() - I_ex:+.4f}  "
              f"frac_neg={np.mean(est < 0):.2f}  media_r={r.mean():.4f}")
