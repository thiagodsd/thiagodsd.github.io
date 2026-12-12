import numpy as np
from scipy import integrate, stats

# 1) h(X) de N(0, s^2): fórmula fechada contra a integral numérica de -p ln p (nats)
print("1) entropia diferencial de N(0, s^2), em nats")
for s in [0.05, 0.1, 1 / np.sqrt(2 * np.pi * np.e), 1.0, 10.0]:
    formula = 0.5 * np.log(2 * np.pi * np.e * s**2)
    f = lambda x: -np.exp(stats.norm.logpdf(x, 0, s)) * stats.norm.logpdf(x, 0, s)
    integral, _ = integrate.quad(f, -40 * s, 40 * s, points=[0.0], limit=200)
    print(f"   s = {s:8.4f}   h_formula = {formula:+.4f}   h_integral = {integral:+.4f}")

# 2) quantização: H(X^Delta) + ln(Delta) tende a h(X) quando Delta -> 0 (X ~ N(0, 1))
print("2) quantização de N(0, 1); h = 1.4189 nats")
for k in [0, 2, 4, 8]:
    d = 2.0**-k
    borda = np.arange(-12.0, 12.0 + d, d)
    p = np.diff(stats.norm.cdf(borda))
    p = p[p > 0]
    H = -np.sum(p * np.log(p))
    print(f"   Delta = {d:.6f}   H = {H:8.4f}   H + ln(Delta) = {H + np.log(d):.4f}")

# 3) KL entre duas gaussianas em R^2 antes e depois de y = A x + b (mesma A e b nas duas)
def kl(m0, S0, m1, S1):  # D(N0 || N1), fórmula fechada, nats
    S1i, dm = np.linalg.inv(S1), m1 - m0
    return 0.5 * (np.trace(S1i @ S0) + dm @ S1i @ dm - len(m0) + np.log(np.linalg.det(S1) / np.linalg.det(S0)))

def h(S):  # entropia diferencial de N(m, S), nats
    return 0.5 * np.log((2 * np.pi * np.e) ** len(S) * np.linalg.det(S))

m0, S0 = np.array([0.0, 0.0]), np.array([[1.0, 0.3], [0.3, 0.5]])
m1, S1 = np.array([1.0, -0.5]), np.array([[2.0, -0.4], [-0.4, 1.0]])
A, b = np.array([[3.0, 1.0], [0.5, 0.2]]), np.array([10.0, -7.0])
T = lambda m, S: (A @ m + b, A @ S @ A.T)
print("3) gaussianas em R^2 sob y = A x + b, |det A| =", f"{abs(np.linalg.det(A)):.4f}")
print(f"   KL antes  = {kl(m0, S0, m1, S1):.6f}   KL depois = {kl(*T(m0, S0), *T(m1, S1)):.6f}")
print(f"   h antes   = {h(S0):+.6f}   h depois  = {h(T(m0, S0)[1]):+.6f}")
print(f"   h depois - h antes = {h(T(m0, S0)[1]) - h(S0):+.6f}   ln|det A| = {np.log(abs(np.linalg.det(A))):+.6f}")

# 4) Monte Carlo: a razão de log-densidades é a mesma ponto a ponto, então a média também
rng = np.random.default_rng(0)
x = rng.multivariate_normal(m0, S0, size=200_000)
y = x @ A.T + b
lx = stats.multivariate_normal(m0, S0).logpdf(x) - stats.multivariate_normal(m1, S1).logpdf(x)
(n0, C0), (n1, C1) = T(m0, S0), T(m1, S1)
ly = stats.multivariate_normal(n0, C0).logpdf(y) - stats.multivariate_normal(n1, C1).logpdf(y)
print(f"4) KL por Monte Carlo: em x = {lx.mean():.4f}   em y = {ly.mean():.4f}   max|diferença ponto a ponto| = {np.max(np.abs(lx - ly)):.2e}")
assert np.isclose(kl(m0, S0, m1, S1), kl(*T(m0, S0), *T(m1, S1)))
