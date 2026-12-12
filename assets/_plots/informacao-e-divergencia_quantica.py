# Entropia relativa quântica entre covariâncias normalizadas pelo traço.
import numpy as np
from scipy.stats import entropy

def logm_h(A):
    # logaritmo de matriz simétrica positiva definida pela autodecomposição
    w, V = np.linalg.eigh(A)
    return V @ np.diag(np.log(w)) @ V.T

def rho(S):
    return S / np.trace(S)

def M(r, s):
    # S(r||s) = Tr M, com M = r (ln r - ln s)
    return r @ (logm_h(r) - logm_h(s))

rng = np.random.default_rng(0)
Sig = np.array([[1.0, 0.3, 0.1], [0.3, 2.0, 0.4], [0.1, 0.4, 1.5]])
Sig2 = Sig.copy()
Sig2[0, 1] = Sig2[1, 0] = -0.9  # mesmas variâncias, correlação 0.21 -> -0.64
X = rng.multivariate_normal(np.zeros(3), Sig, size=5000)
P = rho(np.cov(X.T))

casos = {
    "(1) media deslocada": np.cov((X + np.array([5.0, -3.0, 10.0])).T),
    "(2) Sigma vezes 4": np.cov((2.0 * X).T),
    "(3) correlacao mudou": np.cov(rng.multivariate_normal(np.zeros(3), Sig2, size=5000).T),
}
for nome, C in casos.items():
    s = np.trace(M(P, rho(C)))
    print(f"{nome}: S = {round(s, 12) + 0.0:.6f}  (|S| = {abs(s):.1e})")

# (4) mesmo par rodado por uma matriz ortogonal Q
Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
Sq = rho(casos["(3) correlacao mudou"])
Ma, Mb = M(P, Sq), M(Q @ P @ Q.T, Q @ Sq @ Q.T)
print("(4) base original: c_j =", np.round(np.diag(Ma), 4), " soma =", f"{np.trace(Ma):.6f}")
print("(4) base rodada:   c_j =", np.round(np.diag(Mb), 4), " soma =", f"{np.trace(Mb):.6f}")

# autoverificação: caso que comuta = KL dos autovalores
p, q = np.array([0.5, 0.3, 0.2]), np.array([0.2, 0.3, 0.5])
assert np.isclose(np.trace(M(np.diag(p), np.diag(q))), entropy(p, q))
print(f"comuta: Tr = {np.trace(M(np.diag(p), np.diag(q))):.6f}, KL = {entropy(p, q):.6f}")
print(f"assimetria: S(P||Q) = {np.trace(M(P, Sq)):.6f}, S(Q||P) = {np.trace(M(Sq, P)):.6f}")
