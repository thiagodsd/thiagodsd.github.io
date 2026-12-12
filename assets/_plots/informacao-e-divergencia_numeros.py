# números da seção "teoria da informação" do informacao-e-divergencia (_posts/2026-12-12-informacao-e-divergencia.md) e o diagrama das áreas
# rodar da raiz do repo: uv run -q --no-project --with matplotlib python -I assets/_plots/informacao-e-divergencia_numeros.py
# grava img/informacao-e-divergencia_5.svg; o gráfico do Exemplo 7 sai de assets/_plots/informacao-e-divergencia_informacao.py
from math import comb, log2
from pathlib import Path

import matplotlib.pyplot as plt

IMG = Path(__file__).resolve().parents[2] / "img"
# X = qual dado (honesto ou viciado, 1/2 cada); Y = número de 6 em N = 10 jogadas
seis, N = {"honesto": 1 / 6, "viciado": 1 / 2}, 10
honesto, viciado = [1 / 6] * 6, [1 / 10] * 5 + [1 / 2]  # faces 1 a 6
adulterado = [0, 1 / 6, 1 / 6, 1 / 6, 1 / 6, 1 / 3]  # dois 6 e nenhum 1


def entropia(ps):
    return sum(p * log2(1 / p) for p in ps if p > 0)


def kl(p, q):
    if any(a > 0 and b == 0 for a, b in zip(p, q)):
        return float("inf")  # p dá peso a um resultado que q diz impossível
    return sum(a * log2(a / b) for a, b in zip(p, q) if a > 0)


P = {(x, n): comb(N, n) * p ** n * (1 - p) ** (N - n) / 2 for x, p in seis.items() for n in range(N + 1)}
P_n = [P["honesto", n] + P["viciado", n] for n in range(N + 1)]
H_X, H_Y, H_XY = 1.0, entropia(P_n), entropia(P.values())
print(f"Exemplo 4: P(honesto, n = 0) = {P['honesto', 0]:.4f} | P(viciado, n = 0) = {P['viciado', 0]:.4f} | P(n = 0) = {P_n[0]:.4f}")
print(f"conteúdo: um 6 no honesto = {log2(6):.2f} | no viciado = {log2(2):.2f} | um 1 no viciado = {log2(10):.2f} bits")
print(f"entropia: H(honesto) = {entropia(honesto):.3f} | H(viciado) = {entropia(viciado):.3f} bits")
print(f"Exemplo 5: H(Y) = {H_Y:.3f} | H(X,Y) = {H_XY:.3f} | H(X|Y) = {H_XY - H_Y:.3f} | H(Y|X) = {H_XY - H_X:.3f}")
post = {n: [P["honesto", n] / P_n[n], P["viciado", n] / P_n[n]] for n in range(N + 1)}
for n in (0, 1, 3, 5):
    print(f"   n = {n}: P(n) = {P_n[n]:.3f} | P(viciado | n) = {post[n][1]:.3f} | H(X | n) = {entropia(post[n]):.3f}")
nao6 = [1 / 5] * 5
print(f"viciado: H(face) = {entropia(viciado):.3f} | H(face | não deu 6) = {entropia(nao6):.3f} | média H(face | deu 6?) = {0.5 * 0 + 0.5 * entropia(nao6):.3f}")
print(f"KL: D(honesto || viciado) = {kl(honesto, viciado):.3f} | D(viciado || honesto) = {kl(viciado, honesto):.3f}")
print(f"    D(honesto || adulterado) = {kl(honesto, adulterado)} | D(adulterado || honesto) = {kl(adulterado, honesto):.3f}")
prior = [0.5, 0.5]
I = H_X - (H_XY - H_Y)
print(f"I(X;Y) = {I:.3f} | via KL(conjunta || produto) = {kl(list(P.values()), [0.5 * P_n[n] for x, n in P]):.3f}"
      f" | via média das KL(posterior || prior) = {sum(P_n[n] * kl(post[n], prior) for n in range(N + 1)):.3f}")

# targets de classificação: binário com 10% de positivos e 5 classes com 60%, 20%, 10%, 5% e 5%
bin_ = [0.9, 0.1]
cinco = [0.6, 0.2, 0.1, 0.05, 0.05]
print("binário com 10%% de positivos: h(positivo) = %.3f | h(negativo) = %.3f bits | 5 classes balanceadas: h = %.3f" % (log2(1 / 0.1), log2(1 / 0.9), log2(5)))
print("5 classes: h =", [round(log2(1 / p), 2) for p in cinco])
print("entropia binária: H(0,5) = %.3f | H(0,9) = %.3f | H(0,99) = %.3f bits" % (entropia([0.5, 0.5]), entropia(bin_), entropia([0.99, 0.01])))
print("5 classes: H(uniforme) = %.3f | H(60, 20, 10, 5 e 5%%) = %.3f | H(0,96 e o resto dividido) = %.3f bits" % (entropia([0.2] * 5), entropia(cinco), entropia([0.96] + [0.01] * 4)))

# exercício 8.2 do MacKay, com a tabela conjunta do exercício 8.6 (linhas y = 1..4, colunas x = 1..4)
from fractions import Fraction as F
tabela = [[F(1, 8), F(1, 16), F(1, 32), F(1, 32)],
          [F(1, 16), F(1, 8), F(1, 32), F(1, 32)],
          [F(1, 16), F(1, 16), F(1, 16), F(1, 16)],
          [F(1, 4), F(0), F(0), F(0)]]
Px = [sum(linha[x] for linha in tabela) for x in range(4)]
Py = [sum(linha) for linha in tabela]
HX = entropia([float(p) for p in Px])
HX_y = [entropia([float(p / Py[y]) for p in tabela[y]]) for y in range(4)]
print("exercício 8.2: P(x) =", [str(p) for p in Px], "| P(y) =", [str(p) for p in Py])
print(f"   H(X) = {HX:.4f} | H(X|y) = {[round(h, 4) for h in HX_y]} | H(X|Y) = {sum(float(Py[y]) * HX_y[y] for y in range(4)):.4f}")

# diagrama das áreas (figura 8.1 do MacKay) com os números de N = 10
H_X_Y, H_Y_X = H_XY - H_Y, H_XY - H_X
from pathlib import Path
from matplotlib import font_manager
for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 15, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True})
fig, ax = plt.subplots(figsize=(8, 3.6))
barras = [(3, 0, H_XY, r"$H(X, Y)$"), (2, 0, H_X, r"$H(X)$"), (1, H_XY - H_Y, H_Y, r"$H(Y)$"),
          (0, 0, H_X_Y, r"$H(X \mid Y)$"), (0, H_X_Y, I, r"$I(X; Y)$"), (0, H_X, H_Y_X, r"$H(Y \mid X)$")]
for y, x0, w, nome in barras:
    ax.barh(y, w, left=x0, height=0.7, color="white", edgecolor="black")
    ax.text(x0 + w / 2, y, f"{nome}\n{w:.2f}", ha="center", va="center", fontsize=12)
ax.set(xlim=(0, H_XY), xlabel="bits", yticks=[])
for lado in ("top", "right", "left"):
    ax.spines[lado].set_visible(False)
fig.tight_layout()
fig.savefig(IMG / "informacao-e-divergencia_5.svg")
print("ok")
