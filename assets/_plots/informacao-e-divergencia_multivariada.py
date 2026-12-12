# Covariância por pares completos com autovalor negativo, piso de autovalores,
# e número de bins por Sturges e Freedman-Diaconis.
import numpy as np

rng = np.random.default_rng(0)
m = 200                                    # linhas por bloco
def par(rho):                              # m pares normais padrão com correlação rho
    a, b = rng.standard_normal((2, m))
    return a, rho * a + np.sqrt(1 - rho**2) * b
X = np.full((3 * m, 3), np.nan)            # colunas x, y, z; NaN = faltante
X[:m, 0], X[:m, 1] = par(0.9)              # bloco 1: só x e y observados
X[m:2*m, 0], X[m:2*m, 2] = par(-0.9)       # bloco 2: só x e z
X[2*m:, 1], X[2*m:, 2] = par(0.9)          # bloco 3: só y e z

p = X.shape[1]
S = np.empty((p, p))
for i in range(p):
    for j in range(p):
        ok = ~np.isnan(X[:, i]) & ~np.isnan(X[:, j])   # linhas completas no par
        S[i, j] = np.cov(X[ok, i], X[ok, j], ddof=1)[0, 1]
d = np.sqrt(np.diag(S))
print("S_ij/(s_i s_j), com s_i de todas as linhas da variável (não é Pearson por pares):\n", np.round(S / np.outer(d, d), 3))
w, V = np.linalg.eigh(S)
print("autovalores de S:", np.round(w, 4))
try:
    np.linalg.cholesky(S)
except np.linalg.LinAlgError:
    print("Cholesky de S: falhou (S não é definida positiva)")

# Piso: todo autovalor abaixo de f * média da diagonal sobe para esse limiar.
f = 0.01
piso = f * np.mean(np.diag(S))
S_piso = V @ np.diag(np.maximum(w, piso)) @ V.T
print("piso =", round(piso, 4), "| autovalores após o piso:", np.round(np.linalg.eigvalsh(S_piso), 4))
np.linalg.cholesky(S_piso)                 # levantaria erro se não fosse definida positiva
print("Cholesky de S_piso: ok")
print("variâncias antes:", np.round(np.diag(S), 4), "depois:", np.round(np.diag(S_piso), 4))
lam = piso - w.min()                       # ridge que leva o menor autovalor ao mesmo piso
print("ridge lambda =", round(lam, 4), "| autovalores:", np.round(np.linalg.eigvalsh(S + lam * np.eye(p)), 4))

# Bins para n = 500 de uma normal padrão.
x = rng.standard_normal(500)
n = x.size
k_st = int(np.ceil(np.log2(n))) + 1
iqr = np.subtract(*np.percentile(x, [75, 25]))
h_fd = 2 * iqr * n ** (-1 / 3)
k_fd = int(np.ceil(np.ptp(x) / h_fd))
print("n =", n, "| Sturges: k =", k_st, "| largura =", round(np.ptp(x) / k_st, 4))
print("FD: IQR =", round(iqr, 4), "| h =", round(h_fd, 4), "| amplitude =", round(np.ptp(x), 4), "| k =", k_fd)
print("regra combinada (menor largura, logo maior k):", max(k_st, k_fd), "bins")
