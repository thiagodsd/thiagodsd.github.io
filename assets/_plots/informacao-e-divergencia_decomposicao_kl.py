# Decomposição da KL(P||Q) entre gaussianas em 3 variáveis, conferida por Monte Carlo
import numpy as np
from scipy.stats import multivariate_normal as mvn

def kl_gauss(mp, Sp, mq, Sq):
    A = np.linalg.inv(Sq); d = mq - mp; k = len(mp)
    return 0.5 * (d @ A @ d + np.trace(A @ Sp) - k + np.log(np.linalg.det(Sq) / np.linalg.det(Sp)))

Sp = np.array([[1.0, 0.6, 0.3], [0.6, 1.0, 0.5], [0.3, 0.5, 1.0]])   # covariância não diagonal
R = np.array([[1.0, 0.6, 0.3], [0.6, 1.0, 0.0], [0.3, 0.0, 1.0]])     # Q perde a correlação 2-3
D = np.diag([1.0, 1.0, 1.5]); Sq = D @ R @ D                          # e a variável 3 tem desvio 1.5x
mp = np.zeros(3); mq = np.array([0.5, 0.0, 0.0])                       # média desloca só na variável 1

A = np.linalg.inv(Sq); d = mq - mp; k = 3
logdet = np.log(np.linalg.det(Sp) / np.linalg.det(Sq))
media = np.round(0.5 * d * (A @ d), 12) + 0.0   # ½ δ_i (Aδ)_i, sem "-0.0"
traco = 0.5 * np.diag(A @ Sp)                   # ½ (AΣ_P)_ii
ld = -logdet / (2 * k) * np.ones(k)             # log-det repartido igualmente
c = media + traco + ld - 0.5
total = kl_gauss(mp, Sp, mq, Sq)
x = mvn(mp, Sp).rvs(400000, random_state=0)
r = mvn(mp, Sp).logpdf(x) - mvn(mq, Sq).logpdf(x); mc, ep = r.mean(), r.std() / np.sqrt(len(r))
print("var   media    traco    logdet   c_i")
for i in range(k):
    print(f"{i+1:3d} {media[i]:8.4f} {traco[i]:8.4f} {ld[i]:8.4f} {c[i]:8.4f}")
print(f"soma c_i = {c.sum():.6f}  KL fechada = {total:.6f}  KL Monte Carlo = {mc:.4f} +- {ep:.4f}")
print(f"delta' A delta = {d @ A @ d:.4f}  contra delta_1^2/Sigma_Q,11 = {d[0]**2 / Sq[0, 0]:.4f}")
print(f"ln det(Sq)/det(Sp) = {-logdet:.4f}  soma ln(Sq_ii/Sp_ii) = {np.sum(np.log(np.diag(Sq) / np.diag(Sp))):.4f}")
# Jeffreys: soma das duas KL e a forma em que os log-determinantes se cancelam
Ap = np.linalg.inv(Sp)
J = kl_gauss(mp, Sp, mq, Sq) + kl_gauss(mq, Sq, mp, Sp)
J2 = 0.5 * d @ (A + Ap) @ d + 0.5 * np.trace(A @ Sp + Ap @ Sq - 2 * np.eye(k))
print(f"Jeffreys: KL+KL = {J:.6f}  forma sem log-det = {J2:.6f}")
# piso nos autovalores de Sigma_Q: variável 3 com variância zero na referência
f = 0.01; Sq0 = Sq.copy(); Sq0[2, :] = 0.0; Sq0[:, 2] = 0.0
w, V = np.linalg.eigh(Sq0); lam = f * np.mean(np.diag(Sq0))
Sqf = V @ np.diag(np.maximum(w, lam)) @ V.T
mq3 = np.array([0.0, 0.0, 0.5])                 # agora o deslocamento está na variável 3
A3 = np.linalg.inv(Sqf)
print(f"lambda_min = {lam:.4f}  KL com piso = {kl_gauss(mp, Sp, mq3, Sqf):.2f}")
print(f"termo de media var 3 = {0.5 * 0.25 * A3[2, 2]:.2f}  delta^2/(2 lambda_min) = {0.25 / (2 * lam):.2f}  termo de traco var 3 = {0.5 * (A3 @ Sp)[2, 2]:.2f}")
