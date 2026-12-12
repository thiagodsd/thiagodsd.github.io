# Checagens: V - A + F, chi do simplexo cheio, Euler-Poincaré via postos e um caso em que chi não vê o desacoplamento.
from itertools import combinations
from math import comb
import numpy as np

def cliques(n, arestas):
    adj = {frozenset(a) for a in arestas}
    return [S for k in range(1, n + 1) for S in combinations(range(n), k)
            if all(frozenset(e) in adj for e in combinations(S, 2))]

def chi_e_betti(n, arestas):
    K = cliques(n, arestas)
    por_dim = {}
    for S in K: por_dim.setdefault(len(S) - 1, []).append(S)
    chi = sum((-1) ** d * len(v) for d, v in por_dim.items())
    # posto da matriz de bordo D_d (faces de dim d-1 x simplexos de dim d), coeficientes reais
    posto = {0: 0}
    for d in range(1, max(por_dim) + 2):
        lin, col = por_dim.get(d - 1, []), por_dim.get(d, [])
        idx = {s: i for i, s in enumerate(lin)}
        D = np.zeros((len(lin), len(col)))
        for j, S in enumerate(col):
            for i in range(len(S)): D[idx[S[:i] + S[i + 1:]], j] = (-1) ** i
        posto[d] = np.linalg.matrix_rank(D) if D.size else 0
    betti = [int(len(por_dim[d]) - posto[d] - posto[d + 1]) for d in sorted(por_dim)]
    return chi, betti

# 1. superfície do cubo: V - A + F com faces quadradas
print("cubo: V - A + F =", 8 - 12 + 6)
# 2. simplexo cheio (clique complex de K_n): soma alternada de binomiais dá 1
print("chi(K_n), n=1..10:", [sum((-1) ** k * comb(n, k + 1) for k in range(n)) for n in range(1, 11)])
print("número de simplexos de K_n (2^n - 1):", {n: 2 ** n - 1 for n in (8, 30, 100)})
# 3. Euler-Poincaré: chi pela contagem = soma alternada de Betti (tetraedro cheio e quadrado oco)
tetra_oco = [S for S in combinations(range(4), 2)]  # clique complex de K4 é o tetraedro cheio
for nome, n, A in [("tetraedro cheio", 4, tetra_oco), ("quadrado oco C4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)])]:
    chi, b = chi_e_betti(n, A)
    print(f"{nome}: chi = {chi}, Betti = {b}, soma alternada = {sum((-1) ** k * x for k, x in enumerate(b))}")
# 4. anel C8 (um componente) contra dois anéis C4 (dois componentes): mesmo chi
C8 = [(i, (i + 1) % 8) for i in range(8)]
dois_C4 = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4)]
for nome, A in [("C8", C8), ("2 x C4", dois_C4)]:
    print(nome, "-> chi, Betti =", chi_e_betti(8, A))
# 5. matrizes de correlação válidas (anel C8 contra dois anéis C4, r = 0.4) com curvas de Euler idênticas
def chi_t(R, t):
    return chi_e_betti(8, [(i, j) for i, j in combinations(range(8), 2) if abs(R[i, j]) >= t])
R1, R2 = np.eye(8), np.eye(8)
for i, j in C8: R1[i, j] = R1[j, i] = 0.4
for i, j in dois_C4: R2[i, j] = R2[j, i] = 0.4
print(f"menor autovalor: R1 {np.linalg.eigvalsh(R1).min():.3f}, R2 {np.linalg.eigvalsh(R2).min():.3f}")
for t in (0.0, 0.2, 0.4, 0.6):
    print(f"t = {t:.1f}: R1 -> {chi_t(R1, t)}, R2 -> {chi_t(R2, t)}")
