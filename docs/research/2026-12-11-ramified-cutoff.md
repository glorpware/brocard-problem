# How often do the first ramified blocks suffice?

Use the notation of [the signed-block note](2026-12-11-parity.md) and [the growing-cutoff note](2026-12-11-growing.md) with $c=\log 2-1$. Test the criterion

$$
A\prod_{p\le y,\ 2\mid e_p}p^{e_p}>\sqrt N,\qquad N=n!/4=AE,
 \tag{3}
$$

for $2\le y\le n$. This variant of [A6.88–89](../../branches/A-ray-blocks.md) includes the dyadic block by trying both its possible signs, even when it is ramified. In the undoubled branch $t=0$, assume the intrinsic ramified relation of [A6.84](../../branches/A-ray-blocks.md) and individual $\lambda_p$ at the tested **odd** even-exponent primes are supplied. Here $\lambda_p$ means the order exponent of [A6.80–87](2026-12-11-ray-profiles.md), obtainable with absolute narrow class number and individual ray counts, or by marking one principal cycle. All odd ramified signs are determined by [A6.84](../../branches/A-ray-blocks.md). Inconsistent labels reject the branch. Thus (3) gives at most two Chinese remainder candidates for $a$, by the same reasoning as [A6.88–89](../../branches/A-ray-blocks.md). The doubled branch can be tested independently as there, for all sufficiently large $n$. Interpreting (3) only as a statement of sufficient mass avoids any issue of locating a calibrating prime through $y$. This cutoff measures the size of the moduli *after* the specified global information has been given.

Revert to $\lambda_p=\log p/(p-1)$ and $W(y)=\sum_{p\le y}\lambda_p$. Let $T_n$ be the least integer $y\ge2$ for which (3) holds. Let $S_{>y}=\sum_{p>y}\lambda_p\sigma_p$ with independent fair signs. Over the samples in [the signed-block note](2026-12-11-parity.md) (5), for every fixed integer $y\ge2$,

$$
\Pr(T_n>y)\longrightarrow\Pr(c-W(y)+S_{>y}\ge0).
$$

The limit lies strictly between zero and one and tends to zero as $y$ grows. For $y=y(X)\to\infty$ with $y^2=o(\mathcal Y)$ where $\mathcal Y=\sqrt{\log X\log\log X}$,

$$
-\log\Pr(T_n>y)\sim
 \frac12\exp(C-c-J_{\rm fair})\frac{y^2}{\log y}.
 \tag{4}
$$

Here $C=\lim(W(y)-\log y)$ and $J_{\rm fair}$ is the integral in [the growing-cutoff note](2026-12-11-growing.md) §4. These are probabilities over *all* sampled factorial indices, without conditioning on a Brown solution.

Indeed (3) fails exactly when

$$
U_{n,y}=-\sum_{p\le y} b_{n,p}+\sum_{p>y} b_{n,p}\epsilon_p\ge0.
$$

The fixed limit follows from [the signed-block note](2026-12-11-parity.md) (6), including the finite-coordinate convergence, and the atomless full support of the remaining series. Its variance tends to zero and $W(y)$ diverges. For growing $y$, comparison (15) holds with this $U_{n,y}$ and $c-W(y)+S_{>y}$ because the first $y$ prime cutoffs use deterministic values $-1$ and all tail variables are as before. More precisely replace the coordinates at primes $p\le y$ by $-1$. The boundedness, concentration and total-variation estimates are unchanged, and there is no logarithmic correction term.

For the model, take $D=a y^2$, $s=D/\log D$ and any fixed $a>0$. Set $K(s)=\log\mathbf E\exp(s(c-W(y)+S_{>y}))$. Apply the full fair-sign prime-sum estimate in [the growing-cutoff note](2026-12-11-growing.md) §4. Removing $p\le y$ subtracts $W(y)+o(1)$ from both the derivative and the value divided by $s$. For the derivative this follows because $s\lambda_p\gg y$ there and $1-\tanh(s\lambda_p)\le2e^{-2s\lambda_p}$. For the value, $0\le u-\log\cosh u\le\log 2$ for $u\ge0$ and $\pi(y)/s=o(1)$. Thus

$$
K'(s)=c-2W(y)+W(D)+J_{\rm fair}+o(1)
 =\log(a/a_0)+o(1),\quad
 K(s)/s=\log(a/a_0)-1+o(1),
$$

where $a_0=\exp(C-c-J_{\rm fair})$. The variance under the tilted measure is bounded by $\sum_{p>y}\lambda_p^2=o(1)$. Markov at $a_0$ and tilting at fixed $a>a_0$ as in [the signed-block note](2026-12-11-parity.md) (9), then taking $a\downarrow a_0$, give (4) for the model. The same argument applies to either shifted constant $c\pm\varepsilon$. Since $y^2=o(\mathcal Y)$ gives $y^2/\log y=o(\sqrt{\log X/\log\log X})$, these model probabilities dominate the additive errors of (15). Let $\varepsilon\downarrow0$ after the limit. The limit law alone makes no assertion about solutions on its exceptional sets.
