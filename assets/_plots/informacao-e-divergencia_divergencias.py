# P = N(0,1), Q = N(mu,1): KL, Jeffreys, JSD (integração numérica) e o limitante softplus
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.stats import norm

def jsd(mu):
    # JSD = 1/2 KL(P||M) + 1/2 KL(Q||M), M = (P+Q)/2, em nats
    p = lambda x: norm.pdf(x)
    q = lambda x: norm.pdf(x, mu)
    m = lambda x: 0.5 * (p(x) + q(x))
    f = lambda x: 0.5 * (p(x) * np.log(p(x) / m(x)) + q(x) * np.log(q(x) / m(x)))
    return quad(f, -12, mu + 12, limit=200)[0]

def limitante(kl_pq, kl_qp):
    # ln 2 - 1/2 softplus(-KL(P||Q)) - 1/2 softplus(-KL(Q||P))
    return np.log(2) - 0.5 * np.log1p(np.exp(-kl_pq)) - 0.5 * np.log1p(np.exp(-kl_qp))

mus = np.linspace(0, 6, 121)
kl = mus**2 / 2                      # KL(P||Q) = KL(Q||P) = mu^2/2
J = 2 * kl                           # Jeffreys (1946): soma das duas KL
js = np.array([jsd(m) for m in mus])
lim = limitante(kl, kl)
assert np.all(js <= lim + 1e-9) and np.all(lim <= J / 4 + 1e-12)  # JSD <= limitante <= J/4 (Lin 1991)

print("mu     KL      J       JSD     limit.  J/4     J/8     JSD/J")
for m in [0.1, 0.5, 1.0, 2.0, 3.0, 6.0]:
    i = np.argmin(abs(mus - m)); k = kl[i]
    print(f"{m:4.1f} {k:7.4f} {J[i]:7.4f} {js[i]:7.4f} {lim[i]:7.4f} {J[i]/4:7.4f} {J[i]/8:7.4f} {js[i]/J[i]:7.4f}")
print(f"ln 2 = {np.log(2):.4f}")

from pathlib import Path
from matplotlib import font_manager
for f in Path("/usr/share/texmf/fonts/opentype/public/lm").glob("lmroman10-*.otf"):  # Latin Modern, a fonte do LaTeX
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.size": 16, "font.family": "serif", "font.serif": ["Latin Modern Roman", "CMU Serif", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True})
fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(mus, kl, color="0.6", label=r"KL$(P\|Q)$")
ax.plot(mus, J, color="k", label="Jeffreys (KL+KL)")
ax.plot(mus, lim, "k--", label="limitante softplus")
ax.plot(mus, js, color="#c00", lw=2.5, label="JSD (numérica)")
ax.axhline(np.log(2), color="gray", lw=1, ls=":", label=r"$\ln 2$")
ax.set_ylim(0, 2); ax.set_xlabel(r"$\mu$"); ax.set_ylabel("nats")
ax.legend(fontsize=12); fig.tight_layout()
fig.savefig("informacao-e-divergencia_6.svg")
