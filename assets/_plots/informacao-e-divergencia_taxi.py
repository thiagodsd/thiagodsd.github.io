# Ilustrações do post "informação e divergência" com os dados do Kaggle "NYC Taxi Trip Duration" (jan a jun de 2016)
# dados (exige conta no Kaggle e aceite das regras da competição), numa pasta própria fora do repo:
#   uv run -q --no-project --with kaggle --with six kaggle competitions download -c nyc-taxi-trip-duration -f train.zip -p <pasta>
# rodar de dentro de img/:
#   uv run -q --no-project --with numpy,pandas,matplotlib python -I ../assets/_plots/informacao-e-divergencia_taxi.py <pasta>/train.zip
# grava img/informacao-e-divergencia_{9a-b,10a-c,12a-b,13,17a-b}.svg (um arquivo por painel); todo número do texto sai dos print
import sys

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import PowerNorm
from matplotlib.patches import Ellipse, Rectangle

from pathlib import Path
from matplotlib import font_manager
for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 16, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "axes.spines.top": False, "axes.spines.right": False})
VERMELHO, CINZA, CLARO = "#c00", "0.45", "0.82"
L2 = np.log2


def H(p):
    p = p[p > 0]
    return -(p * L2(p)).sum()


def kl(p, q):
    m = p > 0
    return (p[m] * L2(p[m] / q[m])).sum()


# ---------------------------------------------------------------- limpeza igual à de surrogado_taxi.py
cols = ["pickup_datetime", "pickup_longitude", "pickup_latitude", "dropoff_longitude", "dropoff_latitude", "trip_duration"]
df = pd.read_csv(sys.argv[1], usecols=cols, parse_dates=["pickup_datetime"])
n_bruto = len(df)
lat, lon = ["pickup_latitude", "dropoff_latitude"], ["pickup_longitude", "dropoff_longitude"]
df = df[df[lat].apply(lambda c: c.between(40.5, 41.0)).all(axis=1) & df[lon].apply(lambda c: c.between(-74.3, -73.6)).all(axis=1)]
df = df[df.trip_duration.between(60, 4 * 3600)]
la1, lo1, la2, lo2 = (np.radians(df[c].to_numpy()) for c in ["pickup_latitude", "pickup_longitude", "dropoff_latitude", "dropoff_longitude"])
df["dist"] = 2 * 6371 * np.arcsin(np.sqrt(np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2))
df = df[df.dist.between(0.1, 50)].copy()
df["h"] = df.pickup_datetime.dt.hour
df["fds"] = df.pickup_datetime.dt.day_of_week >= 5
df["vel"] = df.dist / (df.trip_duration / 3600)  # km/h
print(f"{n_bruto} corridas no arquivo, {len(df)} depois da limpeza, de {df.pickup_datetime.min():%Y-%m-%d} a {df.pickup_datetime.max():%Y-%m-%d}")

# ---------------------------------------------------------------- 9: entropia como área
print("\n== 9: hora do embarque, entropia como área")
p = np.bincount(df.h, minlength=24) / len(df)
print(f"H = {H(p):.4f} bits; log2(24) = {L2(24):.4f}; 2^H = {2 ** H(p):.2f}")
for h in (5, 18):
    print(f"  {h}h: P = {p[h]:.4f}, log2(1/P) = {-L2(p[h]):.3f} bits")

figs = [plt.subplots(figsize=(7, 3.6)), plt.subplots(figsize=(7, 5))]
(_, a1), (_, a2) = figs
x0 = 0.0
for w, c in zip([0.5, 0.25, 0.25], ["a", "b", "c"]):
    a1.add_patch(Rectangle((x0, 0), w, L2(1 / w), fc=CLARO, ec="k"))
    a1.text(x0 + w / 2, L2(1 / w) / 2, f"{c}\n${w}\\times{L2(1 / w):.0f}$", ha="center", va="center", fontsize=13)
    x0 += w
a1.set(xlim=(0, 1), ylim=(0, 2.6), ylabel=r"$\log_2 \frac{1}{P(x)}$", title=r"$H = 0.5 + 0.5 + 0.5 = 1.5$ bit", xticks=[0, 0.5, 0.75, 1],
       xlabel="largura = $P(x)$")
x0 = 0.0
for h in range(24):
    destaque = h in (5, 18)
    a2.add_patch(Rectangle((x0, 0), p[h], -L2(p[h]), fc=VERMELHO if destaque else CLARO, ec="k", lw=0.6))
    if destaque:
        a2.text(x0 + p[h] / 2, -L2(p[h]) + 0.15, f"{h}h", ha="center", color=VERMELHO, fontsize=13)
    x0 += p[h]
a2.axhline(L2(24), color="k", ls=":", lw=1.5)
a2.text(0.3, L2(24) + 0.15, r"uniforme: $\log_2 24 = 4.58$", fontsize=12)
a2.set(xlim=(0, 1), ylim=(0, 7.4), xlabel="largura = $P(x)$, horas de 0 a 23", ylabel=r"$\log_2 \frac{1}{P(x)}$",
       title=f"táxi: $H = {H(p):.2f}$ bits")
for (fg, _), letra in zip(figs, "ab"):
    fg.tight_layout()
    fg.savefig(f"informacao-e-divergencia_9{letra}.svg")

# ---------------------------------------------------------------- 10: KL hora a hora, dia útil contra fim de semana
print("\n== 10: hora do embarque, dia útil contra fim de semana")
pu = np.bincount(df.h[~df.fds], minlength=24) / (~df.fds).sum()
pf = np.bincount(df.h[df.fds], minlength=24) / df.fds.sum()
cu, cf = pu * L2(pu / pf), pf * L2(pf / pu)
print(f"n útil = {(~df.fds).sum()}, n fds = {df.fds.sum()}")
print(f"D(útil||fds) = {cu.sum():.4f} bits; D(fds||útil) = {cf.sum():.4f} bits")
print(f"madrugada 0-4h: soma em D(fds||útil) = {cf[:5].sum():+.4f}; rush 6-9h: soma em D(útil||fds) = {cu[6:10].sum():+.4f}")
for h in (2, 7):
    print(f"  {h}h: P_útil = {pu[h]:.4f}, P_fds = {pf[h]:.4f}, termo útil||fds = {cu[h]:+.4f}, termo fds||útil = {cf[h]:+.4f}")

figs = [plt.subplots(figsize=(7, 3.8)) for _ in range(3)]
axs = [ax for _, ax in figs]
axs[0].step(range(24), pu, where="mid", color="k", lw=2, label="dia útil")
axs[0].step(range(24), pf, where="mid", color=VERMELHO, lw=2, label="fim de semana")
axs[0].set(ylabel="$P$(hora)")
axs[0].legend(fontsize=12, frameon=False)
for ax, c, tit in ((axs[1], cu, r"$D_{KL}(\mathrm{útil} \Vert \mathrm{fds})$"), (axs[2], cf, r"$D_{KL}(\mathrm{fds} \Vert \mathrm{útil})$")):
    ax.bar(range(24), c, color=[VERMELHO if v > 0 else CINZA for v in c])
    ax.axhline(0, color="k", lw=0.8)
    ax.set_title(f"{tit} $= {c.sum():.2f}$ bit, hora a hora", fontsize=13)
    ax.set(ylabel="bits", ylim=(-0.04, 0.09))
for (fg, ax), letra in zip(figs, "abc"):
    ax.set(xlabel="hora do embarque", xticks=[0, 4, 8, 12, 16, 20], xlim=(-0.6, 23.6))  # o mesmo eixo x nas três figuras
    fg.tight_layout()
    fg.savefig(f"informacao-e-divergencia_10{letra}.svg")

# ---------------------------------------------------------------- 12: hora contra velocidade
print("\n== 12: hora contra velocidade média da corrida")
lv = np.log(df.vel)
print(f"Pearson(hora, velocidade) = {np.corrcoef(df.h, df.vel)[0, 1]:.4f}")
bordas = np.quantile(lv, np.linspace(0, 1, 21))  # 20 faixas de velocidade com 5% das corridas cada
bordas[0], bordas[-1] = -np.inf, np.inf
J = np.histogram2d(df.h, lv, bins=[np.arange(25) - 0.5, bordas])[0]
J /= J.sum()
Ph, Pv = J.sum(1), J.sum(0)
cond = J / Ph[:, None]  # P(v | h), cada linha soma 1
D_h = np.array([kl(cond[h], Pv) for h in range(24)])
I_bins = (Ph * D_h).sum()
print(f"I(hora; faixa de velocidade) com 24 x 20 caixas = {I_bins:.4f} bits = média de D_KL(P(v|h) || P(v)) ponderada por P(h)")
med = df.groupby("h").vel.median()
print(f"velocidade mediana: 5h {med[5]:.1f}, 12h {med[12]:.1f}, 18h {med[18]:.1f}, 23h {med[23]:.1f} km/h")
for h in (5, 12):
    print(f"  {h}h: D_KL(P(v|h) || P(v)) = {D_h[h]:.4f} bits")

figs = [plt.subplots(figsize=(7, 4)) for _ in range(2)]
axs = [ax for _, ax in figs]
# vintis: sem dependência, toda coluna seria cinza uniforme, 5% em cada faixa
axs[0].imshow(cond.T, origin="lower", aspect="auto", cmap="Greys", extent=(-0.5, 23.5, 0, 20), norm=PowerNorm(0.5, 0, cond.max()))
axs[0].plot(range(24), np.searchsorted(bordas[1:-1], np.log(med.to_numpy())) + 0.5, color=VERMELHO, lw=2.5, label="mediana")
axs[0].set_title(r"$P(v \mid \mathrm{hora})$, faixas de 5% das corridas", fontsize=13)
axs[0].set(ylabel="faixa de velocidade", yticks=[0, 10, 20])
axs[0].legend(fontsize=12, loc="upper right")
axs[1].bar(range(24), D_h, color=VERMELHO)
axs[1].set(ylabel="bits")
axs[1].set_title(rf"$D_{{KL}}(P(v \mid h) \Vert P(v))$; média $= {I_bins:.3f}$ bit", fontsize=13)
for (fg, ax), letra in zip(figs, "ab"):
    ax.set(xlabel="hora do embarque", xticks=[0, 4, 8, 12, 16, 20], xlim=(-0.5, 23.5))  # o mesmo eixo x nas duas figuras
    fg.tight_layout()
    fg.savefig(f"informacao-e-divergencia_12{letra}.svg")

# ---------------------------------------------------------------- 13: a elipse de (ln distância, ln duração)
print("\n== 13: ln distância contra ln duração")
X = np.c_[np.log(df.dist), np.log(df.trip_duration)]
mu, S = X.mean(0), np.cov(X.T)
lam, Q = np.linalg.eigh(S)
Q = Q * np.sign(Q.sum(0) + Q[0])  # orientação: eixo maior para cima e à direita, menor para baixo
print(f"média = {mu.round(4)}; S = {S.round(4).tolist()}; autovalores = {lam.round(4)}; autovetores (colunas) = {Q.round(3).tolist()}")
print(f"correlação = {np.corrcoef(X.T)[0, 1]:.4f}; ângulo do eixo maior = {np.degrees(np.arctan2(Q[1, 1], Q[0, 1])):.1f} graus")
print(f"Q Lambda Q^T recompõe S: {np.allclose(Q @ np.diag(lam) @ Q.T, S)}")
A, B = mu + 1.0 * Q[:, 1], mu + 1.0 * Q[:, 0]  # a 1 unidade do centro, no eixo maior e no menor
Si = np.linalg.inv(S)
mah = lambda z: np.sqrt((z - mu) @ Si @ (z - mu))
print(f"A e B a distância euclidiana 1 do centro: Mahalanobis A = {mah(A):.2f}, B = {mah(B):.2f}")

fig, ax = plt.subplots(figsize=(7, 7))
amostra = X[np.random.default_rng(0).choice(len(X), 4000, replace=False)]
ax.plot(*amostra.T, ".", color=CLARO, ms=3)
for r in (1, 2):
    ang = np.degrees(np.arctan2(Q[1, 1], Q[0, 1]))
    ax.add_patch(Ellipse(mu, 2 * r * np.sqrt(lam[1]), 2 * r * np.sqrt(lam[0]), angle=ang, fill=False, ec="k", lw=1.5, ls="-" if r == 1 else "--"))
for j in (0, 1):
    ax.annotate("", xy=mu + np.sqrt(lam[j]) * Q[:, j], xytext=mu, arrowprops=dict(arrowstyle="-|>", lw=2.5, color=VERMELHO))
for z, nome in ((A, "A"), (B, "B")):
    ax.plot(*z, "ko", ms=8)
    ax.annotate(f"{nome}: {mah(z):.2f}", z, textcoords="offset points", xytext=(8, 6), fontsize=13)
ax.set(aspect="equal", xlim=(mu[0] - 3, mu[0] + 3), ylim=(mu[1] - 2.6, mu[1] + 2.6),
       xlabel="ln distância (km)", ylabel="ln duração (s)")
fig.tight_layout()
fig.savefig("informacao-e-divergencia_13.svg")

# ---------------------------------------------------------------- 17: PSI e JSD de cada dia contra janeiro
print("\n== 17: hora do embarque de cada dia contra janeiro inteiro")
EPS = 1e-6  # caixa vazia: soma-se EPS às duas proporções, senão o PSI é infinito
ref = np.bincount(df.h[df.pickup_datetime.dt.month == 1], minlength=24)
ref = ref / ref.sum()
dias = df.groupby(df.pickup_datetime.dt.normalize())
linhas = []
for data, g in dias:
    q = np.bincount(g.h, minlength=24) / len(g)
    psi = ((q - ref) * np.log((q + EPS) / (ref + EPS))).sum()
    m = (q + ref) / 2
    jsd = 0.5 * kl(q, m) + 0.5 * kl(ref, m)
    linhas.append((data, len(g), psi, jsd, q))
tab = pd.DataFrame(linhas, columns=["data", "n", "psi", "jsd", "q"]).set_index("data")
print(f"corridas por dia: mediana {tab.n.median():.0f}; PSI mediano {tab.psi.median():.3f}")
dom = tab[tab.index.dayofweek == 6]
print(f"domingos: {len(dom)}, com PSI > 0.1: {(dom.psi > 0.1).sum()}; dias úteis com PSI > 0.1: {(tab[tab.index.dayofweek < 5].psi > 0.1).sum()} de {(tab.index.dayofweek < 5).sum()}")
for data, r in tab.sort_values("psi", ascending=False).head(4).iterrows():
    print(f"  {data:%Y-%m-%d}: {r.n} corridas, PSI = {r.psi:.3f}, JSD = {r.jsd:.3f} bit, horas vazias = {(r.q == 0).sum()}")
q23 = tab.loc["2016-01-23", "q"]
for e in (1e-6, 1e-4, 1e-2):
    print(f"  23/jan com epsilon {e:g}: PSI = {((q23 - ref) * np.log((q23 + e) / (ref + e))).sum():.3f}")

figs = [plt.subplots(figsize=(7, 4.2)) for _ in range(2)]
(_, a1), (_, a2) = figs
neve = tab.index.isin(pd.to_datetime(["2016-01-23", "2016-01-24"]))
for ax, col in ((a1, "psi"), (a2, "jsd")):
    ax.plot(tab.index[~neve], tab[col][~neve], "o", color=CINZA, ms=3)
    ax.plot(tab.index[neve], tab[col][neve], "o", color=VERMELHO, ms=7)
a1.set(yscale="log", ylabel="PSI (nats)")
for v in (0.1, 0.25):
    a1.axhline(v, color="k", ls=":", lw=1)
    a1.text(tab.index[-1], v, f" {v}", va="center", fontsize=11)
a1.annotate("nevasca, 23 e 24/jan", (tab.index[neve][0], tab.psi[neve].iloc[0]), textcoords="offset points", xytext=(14, -6), color=VERMELHO, fontsize=13)
a2.axhline(1, color="k", ls=":", lw=1)
a2.text(tab.index[60], 0.93, "teto: 1 bit", fontsize=12, va="top")
a2.set(ylabel="JSD (bits)", ylim=(0, 1.05))
dia = pd.Timedelta(days=3)
for (fg, ax), letra in zip(figs, "ab"):
    ax.set_xlim(tab.index[0] - dia, tab.index[-1] + dia)  # o mesmo eixo de datas nas duas figuras
    ax.tick_params(axis="x", labelsize=12)
    fg.autofmt_xdate()
    fg.tight_layout()
    fg.savefig(f"informacao-e-divergencia_17{letra}.svg")
