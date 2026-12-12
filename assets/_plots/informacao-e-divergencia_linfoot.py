# (1) matriz de Linfoot (exata e estimada) que não é semidefinida positiva
# (2) dependência não linear com covariância nula, e o ponto cego do sinal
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

linfoot = lambda I: np.sqrt(1 - np.exp(-2 * max(I, 0.0)))
ang = np.deg2rad([0, 45, 90, 135])          # vetores unitários no plano
R = 0.9 * np.cos(ang[:, None] - ang[None, :]) + 0.1 * np.eye(4)  # correlação válida
L_ex = np.abs(R)                             # Linfoot exato de gaussianas = |rho|
print("autovalores de R      :", np.round(np.linalg.eigvalsh(R), 4) + 0.0)
print("autovalores de |R|    :", np.round(np.linalg.eigvalsh(L_ex), 4) + 0.0)
D = np.diag([1.0, 2.0, 5.0, 10.0])           # desvios-padrão: congruência preserva a inércia
print("autovalores de D|R|D  :", np.round(np.linalg.eigvalsh(D @ L_ex @ D), 4) + 0.0)

rng = np.random.default_rng(2)
X = rng.multivariate_normal(np.zeros(4), R, size=2000)
L = np.eye(4)
for i in range(4):
    for j in range(i + 1, 4):
        L[i, j] = L[j, i] = linfoot(ksg(X[:, i], X[:, j]))
print("Linfoot estimado:\n", np.round(L, 3))
print("autovalores estimados :", np.round(np.linalg.eigvalsh(L), 4) + 0.0)

x = rng.standard_normal(5000); z = 0.5 * rng.standard_normal(5000)
for nome, y in (("y =  x^2 + z", x**2 + z), ("y = -x^2 + z", -x**2 + z)):
    I = ksg(x, y)
    print(f"{nome}: Pearson={np.corrcoef(x, y)[0, 1]:+.4f}  I_KSG={I:.4f}  r_Linfoot={linfoot(I):.4f}")
