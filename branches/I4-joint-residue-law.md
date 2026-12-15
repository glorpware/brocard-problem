# I4 continuation II — Joint logarithmic local laws and exact congruences

Date: 2026-12-09. Parent: 4c3ceb4e60219f6828386c4c9b5526683a3a81d8.
This is an unconditional written-proof draft extending
[I4's fine local law](I4-fine-local-law.md). No abc, RH, or GRH is assumed.
The proof is self-audited, not independently refereed; no new claim is
promoted in the claims registry. The finite evidence has been executed
and replayed. No novelty or Brocard classification is asserted.

## 1. Statements and scope

Use the notation of [I4.4–I4.9](I4-random-coprime-splits.md):
$N=n!/4$ for integers $n\ge4$, uniform ordered coprime splits $uv=N$,
$X_n=\log(v/u)/n$, and the limiting positive analytic density $f$.
Write $L=\log n$, $J_n=L^{3/2}/\sqrt{\log L}$ for sufficiently large $n$,
$\tau_\ast=(133.66)^{-1/2}$, $T_n=\exp(\tau J_n)$ for fixed
$0<\tau<\tau_\ast$, $M=\lfloor n/2\rfloor$, and
$\mathcal B=\lbrace p\text{ prime}:M<p\le2M\rbrace$.
Put $m=|\mathcal B|$, $w_p=\log p/n$ for $p\in\mathcal B$, and
$S=\sum_{\mathcal B}w_p$. Thus $m\sim n/(2L)$, $S\to1/2$;
the primes in the band are all exponent-one blocks.

Call an integer modulus $q$ **regular at $n$** in this note if

$$
2\le q\le\sqrt n/L^4,\qquad
\operatorname{card}\lbrace p\in\mathcal B:p\equiv a\pmod q\rbrace\ge
\frac{n}{4L\varphi(q)}
\quad\text{for every } a\in(\mathbb Z/q\mathbb Z)^\times. \tag{1}
$$

This is a sufficient, not necessary, prime-distribution condition.
All regular moduli divide $N$ and are coprime to every band prime
for sufficiently large $n$ (proved below).

**Joint gap local law.** For fixed $\tau$ as above and any sequence
$h_n>0$ tending to zero with $h_n T_n\to\infty$,
uniformly in all regular $q$, units $g\bmod q$, and $x\in\mathbb R$,

$$
\frac{\varphi(q)}{h_n}
\Pr(x<X_n\le x+h_n,\ v-u\equiv g\pmod q)=f(x)+o(1). \tag{2}
$$

Equivalently the supremum of the absolute error tends to zero;
this is not a relative error assertion in the far tails of $f$.
The measure is the stated uniform assignment experiment, not a
probability model for whether Brocard has a solution at an index.

**Range of moduli.** For every fixed $A>0$, every integer
$2\le q\le L^A$ is regular eventually, uniformly in $q$.
For each fixed $D>0$ there is a fixed $B\ge4$ (one may take
$B\ge\max(4,D+6)$ using the cited version of BV) such that, for
$P=\lfloor\sqrt n/L^B\rfloor$, all but $O_D(P/L^D)$ integers
$2\le q\le P$ are regular. The same relative exception bound
holds in dyadic subintervals within that range. There is no
assertion that all moduli in the larger range are regular.

**Biased terminal-band targeting, with entropy.** Give the band signs
common mean $\mu$, independently, with $\theta=(1+\mu)/2$,
$|\mu|\le\rho<1$. Define $Y=\sum_{\mathcal B}\epsilon_p w_p$,
$x=\mu S$, $\sigma^2=(1-\mu^2)\sum_{\mathcal B}w_p^2$, and
$R=\prod_{p\in\mathcal B:\epsilon_p=1}p\bmod q$.
For fixed $0<\kappa<\tau_\ast$ and $h=\exp(-\kappa J_n)$,
uniformly in regular $q$, units $r$, and such $\mu$,

$$
\Pr(x<Y\le x+h,\ R=r)=
\frac{h}{\varphi(q)\sigma}\left(\frac1{\sqrt{2\pi}}+o(1)\right).
\tag{3}
$$

The number of distinct band sign assignments satisfying the event is

$$
\exp\lbrace m H(\theta)+o(m)\rbrace,\qquad
H(\theta)=-\theta\log\theta-(1-\theta)\log(1-\theta), \tag{4}
$$

uniformly under the same restrictions. In particular, for every fixed
$a<1/2$ every target $x\in[-a,a]$ can be used by taking $\mu=x/S$.

**Arbitrary prefix and congruence completion.** Write
$c_\ast=\exp(\gamma-1/2)$ as in the preceding continuation.
Fix $0<c<c_\ast$ and $0<\kappa<\tau_\ast$. For all sufficiently
large $n$, for every assignment of all blocks with $p\le c\sqrt n$,
every regular $q$, and every unit $g\bmod q$, there are at least
$\exp(C(c)n/\log n)$ distinct completions, for some $C(c)>0$,
with

$$
0<v-u\le\sqrt N\exp(-\kappa J_n),\qquad v-u\equiv g\pmod q. \tag{5}
$$

The sufficiently-large threshold can depend on the fixed parameters.
In particular one may set $g=1$. The quantifier is for each
modulus/residue separately; different moduli need not admit the
same completion. Several congruences can be combined if their CRT
target is a unit and their least common multiple is regular in (1).

**Full prime-power obstruction.** For any fixed prime $p$ set
$q_n=p^{v_p(N)}$ (with $n$ large enough that the exponent is positive).
The distribution of $v-u\bmod q_n$ over all uniform splits is supported
on at most $2^{\pi(n)}$ units. Its total variation distance from the
uniform unit distribution tends to one. The residue law cannot be
extrapolated to full factorial prime-power moduli.

## 2. Inputs, including an audit of the preceding continuation

The preceding proof, sections 3–6, gives two inputs:
1. For any fixed $0<\tau'<\tau_\ast$, all sufficiently large $n$ and
   $n/(100L)\le |s|\le\exp(\tau'J_n)$ have at least $n/(4L)$
   primes $p\in\mathcal B$ with

   $$d_\pi(s w_p)\ge c_0/L^2, \tag{6}$$

   for some absolute positive $c_0$, where $d_\pi$ is distance
   to $\pi\mathbb Z$. This holds for the entire interval of real
   frequencies, not a sampled grid.
2. The truncated finite characteristic functions
   $\phi_n(t)=\mathbb E e^{itX_n}$ converge in $L^1(\mathbb R)$ to
   $\phi$ of I4.4 when extended by zero beyond $[-T_n,T_n]$.
   The same smoothing construction removes smoothing with uniform
   interval mass error $O(1/T_n)$ when truncated $L^1$ norms are bounded.

The earlier proof of (6) was rechecked in its three relevant ranges:
direct interval counts for $n/(100L)\le |s|\le n^{3/2}$,
monotone-increment summation for the Fejer harmonic frequencies
below $M$, and Ford's theorem for harmonic frequencies at least $M$.
Kevin Ford, *Vinogradov's Integral and Bounds for the Riemann Zeta
Function*, PLMS 85 (2002), 565–633, [DOI](https://doi.org/10.1112/S0024611502013655),
[author text p.4](https://www.ford126.web.illinois.edu/wwwpapers/zetabd.pdf#page=4),
Theorem 2, was inspected again visually. It has the exact constant
133.66 and hypothesis $s\ge M$ for the shifted integer sums.
The $u\downarrow0$ limit and complex conjugation used in the previous
proof are valid for finite sums. The high-frequency saving is uniform
because the fixed exponent $1/(133.66(\tau')^2)$ is strictly greater
than one. No prime exponential-sum estimate follows merely from
bounding the analogous integer sum: the preceding proof counts bad
integers via a nonnegative Fejer kernel, then takes the prime subset.
No correction to this part of the previous proof was found.
Its low-frequency estimate, smoothing and biased-sign normalization
were also checked in the present derivations.

New number-theoretic inputs are the classical Siegel–Walfisz and
Bombieri–Vinogradov theorems. Reference:
R. C. Vaughan, [The Bombieri–Vinogradov theorem, pp. 2–3](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=2).
The statements on both pages were visually checked. We use the
character version of Siegel–Walfisz on p.2, with its factor $x$ in the
error term:

$$
\psi(x;\chi)-\delta_\chi x\ll_A x\exp(-c\sqrt{\log x})
\quad(q\le(\log x)^A).
$$

Orthogonality supplies the corresponding residue-class version.
Here $\delta_\chi=1$ for the principal character and zero otherwise,
and $\psi$ denotes the von Mangoldt sum. For BV use the maximal error
$E_q(n)=\max_{(a,q)=1}\sup_{y\le n}|\psi(y;q,a)-y/\varphi(q)|$.
The bound on Vaughan p.3 is, for any fixed $D>0$,

$$
\sum_{q\le P}E_q(n)\ll_D n L^{-D}+\sqrt n P(\log(nP))^6. \tag{7}
$$

Only the statements and adjacent definitions were used; this is not
a new proof of those published number-theory inputs.

## 3. Regularity of moduli

For sufficiently large $n$ and $2\le q\le\sqrt n/L^4$,
each prime divisor $p$ of $q$ satisfies
$v_p(N)\ge\lfloor n/p\rfloor-2\ge\lfloor n/q\rfloor-2$,
which exceeds $\log q/\log2$ eventually. Thus $q\mid N$.
Also $q<M$, so all band primes are units modulo $q$.

For every such $q$ with $E_q(n)\le n/(32q)$, at each reduced
residue $a$ the band von Mangoldt sum is at least

$$
\psi(2M;q,a)-\psi(M;q,a)\ge M/\varphi(q)-2E_q(n).
$$

Removing contributions from higher prime powers costs at most
$O(\sqrt n L^2)$ even over all integers: for every exponent
$2\le k\le L/\log2$ there are at most $\sqrt n$ possible bases,
each contributing at most $L$. This is $o(n/\varphi(q))$ uniformly
for $q\le\sqrt n/L^4$. Using $2E_q(n)\le n/(16\varphi(q))$
and $M=n/2+O(1)$, the log-weighted prime sum in the band is at least
$n/(4\varphi(q))$ eventually. Since each $\log p\le L$, this gives (1).

For the smaller range $q\le L^A$, it is enough to apply
Siegel–Walfisz at the two endpoints $M,2M$, not over every
$y\le n$. Use exponent $A+1$ to allow for $\log M<L$.
The error $O_A(n\exp(-c\sqrt L))$ is $o(n/\varphi(q))$ uniformly,
and higher powers are negligible there as well. Thus (1) holds
for every such modulus eventually.

If $P\le\sqrt n/L^B$ with $B\ge\max(4,D+6)$, (7) is $O_D(n/L^D)$.
An irregular modulus in $[U,2U]\subset[2,P]$ must have
$E_q(n)>n/(32q)\ge n/(64U)$. Summing over irregular moduli
gives at most $O_D(U/L^D)$ of them. Directly using $q\le P$
gives the stated total bound $O_D(P/L^D)$. This is an averaged
assertion with explicitly retained exceptional moduli.

## 4. Uniform mixed Fourier estimate for the band

Let $\chi$ be a nonprincipal character of the finite unit group,
with order $d\ge2$; $d\mid\varphi(q)$, so $d\le q$.
For $p\in\mathcal B$ write $\chi(p)=e^{i\alpha_p}$ with
$d\alpha_p\in2\pi\mathbb Z$. Independently choose signs with
common mean $\mu$ as in (3). Then

$$
\Psi_\chi(t)=\mathbb E(e^{itY}\chi(R))
=\prod_{p\in\mathcal B}
\left(\theta e^{itw_p}\chi(p)+(1-\theta)e^{-itw_p}\right).
$$

The squared modulus of each factor is exactly

$$
1-(1-\mu^2)\sin^2(tw_p+\alpha_p/2). \tag{8}
$$

Thus, writing $d_\pi$ as above, its modulus is bounded by
$\exp(-c_\rho d_\pi(tw_p+\alpha_p/2)^2)$, since
$|\sin z|\ge 2d_\pi(z)/\pi$ and $1-u\le e^{-u}$.

For $|t|\le n/(100dL)$, use the primes with $\chi(p)\ne1$.
The kernel of $\chi$ contains at most half the units. By (1)
there are at least $n/(8L)$ such primes. Their initial phases
have $d_\pi(\alpha_p/2)\ge\pi/d$, and $|tw_p|\le1/(100d)$.
Consequently their perturbed distances exceed $1/d$, giving
a bound $\exp(-C_\rho n/(d^2 L))$ for the product.

For $n/(100dL)\le |t|\le T_n$, choose once and for all
$\tau<\tau'<\tau_\ast$. Since $\log d\le\log q\le L/2=o(J_n)$,
the frequency $d t$ lies in the range of (6) for all
sufficiently large $n$. For its good primes,

$$
d_\pi(tw_p+\alpha_p/2)
\ \ge\ d_\pi(dtw_p)/d
\ \ge\ c_0/(dL^2).
$$

The first inequality holds because multiplying by $d$ multiplies
the distance to a given multiple of $\pi$ by $d$, and
$d\alpha_p/2\in\pi\mathbb Z$. It is valid for characters of
arbitrary order, not just quadratic characters. With at least
$n/(4L)$ good primes this proves the mixed estimate

$$
\sup_{|t|\le T_n}|\Psi_\chi(t)|
\le \exp\left(-C_\rho\frac{n}{q^2L^5}\right)
\le \exp(-C_\rho L^3). \tag{9}
$$

Here $C_\rho>0$ can be chosen independently of $q,\chi,\mu,t$,
and the last inequality uses $q\le\sqrt n/L^4$.
This argument uses the older *untwisted* nonresonance estimate
at the multiplied frequency. It does not assume a prime
exponential-sum bound twisted by Dirichlet characters.

In particular

$$
q T_n e^{-C_\rho L^3}\longrightarrow0. \tag{10}
$$

The number of characters and the length of the frequency interval
are accounted for in (10). Centering $Y$ changes only the phase,
and the same estimate holds at standardized frequency $z=\sigma t$.

## 5. Exact CRT translation of gap congruences

This algebra applies to any coprime split $uv=N$ and any $q\mid N$
with $q\ge2$, without asymptotic assumptions.

Let $U_0$ and $V_0$ be the products of the full prime-power blocks
of $u$ and $v$ respectively at primes dividing $q$. Put
$N'=N/(U_0V_0)$ and $W=v/V_0$. Thus $W$ and $N'$ are units
modulo $q$, and $u=U_0 N'/W$ as an integer. In the residue ring,
the residue of the actual gap is

$$
g\equiv V_0W-U_0 N'W^{-1}\pmod q. \tag{11}
$$

For every prime power $p^a\Vert q$, exactly one of $U_0,V_0$
is divisible by $p^a$, and the other is a unit modulo $p^a$.
This proves $g$ is always a unit. Given a unit $g$, (11) is
equivalent to the local conditions

$$
W\equiv
\begin{cases}
g V_0^{-1}\pmod{p^a},&p\mid U_0,\\
-U_0 N'g^{-1}\pmod{p^a},&p\mid V_0.
\end{cases} \tag{12}
$$

Each right-hand side is a unit. By the Chinese remainder
theorem these conditions select exactly one unit residue
$W_g$ modulo $q$. Thus, when the allocation of the $q$-prime
blocks is fixed, (11) is a bijection on the unit group.
The symbol $W$ denotes the unit part of $v$, not necessarily
$v$ itself, which may be noninvertible.

For regular $q$, all $q$-prime blocks lie outside $\mathcal B$.
If every outside-band sign is fixed, then $U_0,V_0$ are fixed
and $W=W_0R$, with $W_0$ a fixed unit determined by the remaining
outside-band blocks. The condition $v-u\equiv g\pmod q$ is
therefore exactly $R=W_g W_0^{-1}$ in the terminal band.
This target can depend arbitrarily on the fixed outside signs,
which causes no issue for the uniform mixed estimate.

## 6. Global joint local law

For the uniform sign experiment define a nonnegative finite measure

$$
\nu_{n,q,g}(I)=\varphi(q)\Pr(X_n\in I,\ v-u\equiv g\pmod q).
$$

Write $X_n=O+Y$ with $O$ the signed sum outside the band
and $Y$ the unbiased terminal sum. Conditional on the outside
signs the gap condition is $R=r(O,\text{outside signs})$ by (12).
Character orthogonality on the finite unit group gives

$$
\varphi(q)\mathbb E(e^{itY}\mathbf1_{R=r})
=\sum_{\chi\bmod q}\overline{\chi(r)}\thinspace\Psi_\chi(t).
$$

Multiplying by $e^{itO}$ and averaging over outside signs,
the principal term is exactly $\phi_n(t)$, by independence.
The target may depend on more than $O$; only the fact that
it is fixed under the conditioning is used. The nonprincipal
terms satisfy

$$
|\widehat\nu_{n,q,g}(t)-\phi_n(t)|
\le q e^{-C_0 L^3}\quad(|t|\le T_n).
$$

The bound and (10), together with the earlier truncated
$L^1$ convergence of $\phi_n$, prove

$$
\sup_{q,g}\int_{\mathbb R}
|\mathbf1_{[-T_n,T_n]}(t)\widehat\nu_{n,q,g}(t)-\phi(t)|\thinspace dt
\ \longrightarrow\ 0. \tag{13}
$$

Here and below suprema are over the regular moduli and unit targets.

To remove smoothing, use the same nonnegative normalized kernel
$K(x)=c_K(\sin(x/4)/(x/4))^4$ as in the earlier proof,
whose Fourier transform is supported in $[-1,1]$ and whose first
absolute moment is finite. Set $K_T(x)=T K(Tx)$. If a nonnegative
finite measure $\nu$ has $\int_{-T}^T|\widehat\nu|\le A$, its
convolved density is bounded by $A/(2\pi)$. The lower bound
$K_T(z)\ge cT$ on $|z|\le1/T$ implies
$\nu([x-1/T,x+1/T])\ll A/T$ uniformly in $x$.
Cover longer intervals and average the two endpoint strips of
width $|U|$ for an independent kernel shift $U$ with density $K_T$.
Since $\mathbb E|U|\ll1/T$, one gets

$$
\sup_I|\nu(I)-(\nu\ast K_T)(I)|\ll A/T. \tag{14}
$$

The argument works for finite positive measures, not just probability
measures; the endpoint estimates use closed strips so any inclusion
convention is allowed. Equation (13) gives uniformly bounded $A$.
Fourier inversion and dominated convergence against the integrable
$\phi$ show $\Vert\nu_{n,q,g}\ast K_{T_n}-f\Vert_\infty\to0$
uniformly. With $h_n T_n\to\infty$, divide (14) by $h_n$,
and compare the average of $f$ over the interval with $f(x)$,
using the bounded derivative from I4.4. This proves (2).

A useful quantitative consequence at fixed $x=0$ and
$h_n=e^{-\kappa J_n}$, by choosing $\kappa<\tau<\tau_\ast$,
is that the number of ordered splits with $0<X_n\le h_n$
and $v-u\equiv g\pmod q$ is

$$
\frac{2^{\pi(n)}h_n}{\varphi(q)}(f(0)+o(1))
=\exp\lbrace(\log2+o(1))\thinspace n/\log n\rbrace
$$

uniformly in regular $q,g$. The first expression is the
asymptotic count; the second uses $J_n=o(n/L)$, $\log q=O(L)$,
the PNT and strict positivity of $f(0)$.
No numerical evaluation of $f(0)$ is needed.

## 7. Biased local law and number of completions

Let $|\mu|\le\rho<1$; then $\sigma^2\asymp_\rho L/n$.
For the standardized terminal variable $Z=(Y-\mu S)/\sigma$,
the truncated principal characteristic functions on
$[-\sigma T_n,\sigma T_n]$ converge in $L^1$ uniformly in
$\mu$ to $e^{-z^2/2}$. For clarity, the Taylor/CLT argument
on bounded $z$ uses independent centered summands of $Z$ with
total variance one and maximal magnitude
$O_\rho(\sqrt{L/n})$; the sum of cubic remainders is bounded
by a constant times $|z|^3\sqrt{L/n}$.
The sum of squares of the second-order terms vanishes as well,
so the product converges uniformly on every bounded interval.
For $|t|\le n/(100L)$, $z=\sigma t$, (8) with $\chi=1$ gives
$e^{-c z^2}$ as an integrable majorant. Indeed $|tw_p|\le1/100$
and the sum of $(1-\mu^2)t^2w_p^2$ is $z^2$.
For $n/(100L)\le|t|\le T_n$ use (6) and (8) to bound the
product by $\exp(-C_\rho n/L^5)$. Its standardized integral
is negligible; $\sigma n/(100L)\to\infty$.
These estimates give the claimed uniform truncated convergence.

Use now the nonnegative measure
$\lambda(I)=\varphi(q)\Pr(Z\in I,R=r)$.
Character orthogonality, (9)–(10), and centering give the
same truncated $L^1$ convergence to the Gaussian characteristic
function, uniformly in $q,r,\mu$, with cutoff $\sigma T_n$.
Equation (14), applied at this cutoff, shows that interval
masses are approximated by integrals of smoothed densities
with uniform absolute error $O(1/(\sigma T_n))$.
The smoothed densities converge uniformly to the standard normal
density, by the same Fourier argument as (13).
Take the standardized interval $(0,h/\sigma]$ for
$h=e^{-\kappa J_n}$, where $\kappa<\tau<\tau_\ast$.
Then $h/\sigma\to0$ and $(h/\sigma)(\sigma T_n)=hT_n\to\infty$.
The error is $o(h/\sigma)$ and the normal density at zero is
$1/\sqrt{2\pi}$. This proves (3), including positivity.
Uniformity in $\mu$ permits a target depending on $n$ and on
the previously prescribed blocks.

To obtain (4), let $j$ be the number of plus signs in an
assignment in the interval in (3). Since $\log p=L+O(1)$
throughout the band, uniformly over assignments

$$
Y=(2j-m)L/n+O(m/n),\qquad
\mu S=\mu m L/n+O(m/n).
$$

Thus $j-\theta m=O(m/L+nh/L)=o(m)$ for every such assignment.
Its probability in the biased experiment is
$\theta^j(1-\theta)^{m-j}=\exp(-mH(\theta)+o(m))$ uniformly,
because $\theta$ stays in a compact subinterval of $(0,1)$.
Equation (3) gives log total event probability
$\log h-\log\varphi(q)-\log\sigma+O(1)=o(m)$.
Bounding the count by the event probability divided by the
largest/smallest possible individual probability proves (4).
Distinct assignments give distinct ordered band products by
unique factorization. No Gaussian assumption was made for
the large deviations of the unbiased band law.

For the prefix corollary, use the previous proof's capacity identity

$$
2A_n-D_n=2\log(c/c_\ast)+o(1),
$$

where $A_n=\sum_{p\le c\sqrt n}b_{n,p}$ is prefix mass,
$D_n=\log N/n$, and $b_{n,p}=v_p(N)\log p/n$.
Set $\delta=\log(c_\ast/c)>0$. The fixed prefix signed sum $s$
satisfies $|s|\le A_n$. The middle set excludes both prefix
and band, has total mass $D_n-A_n-S$, and largest weight $o(1)$.
Starting with all middle signs negative and flipping one at a time
approximates every point of its mass interval with error at most
twice its largest weight. Choose a middle sum $r_0$ approximating
the closest point to $-s$ in that interval. Then

$$
|s+r_0|\le\max(0,S-2\delta)+o(1).
$$

Since $S\to1/2$, choose fixed $a$ strictly between
$\max(0,1/2-2\delta)$ and $1/2$. All such residuals are in
$[-a,a]$ eventually, uniformly in the prefix assignment.
The outside-band signs are now fixed; by (12) choose the unit
target $r$ for the requested gap residue. Apply (3)–(4)
at $x=-(s+r_0)$, with $\mu=x/S$, bounded by some $\rho<1$
depending only on $c$. Use exponent $\kappa'$ strictly between
$\kappa$ and $\tau_\ast$. Each counted band completion satisfies
$0<X_n\le e^{-\kappa'J_n}$ and the prescribed gap congruence.
The entropy is bounded below by a positive constant on
$\theta\in[(1-\rho)/2,(1+\rho)/2]$, giving at least
$\exp(C(c)n/L)$ completions for large $n$.
Finally $v-u=2\sqrt N\sinh(n X_n/2)>0$ and $L=o(J_n)$;
the factor $n$ is absorbed by $\kappa'-\kappa$, giving (5).
The previously proved obstruction for $c>c_\ast$ still applies,
irrespective of congruence conditions. Equality $c=c_\ast$ remains open.

## 8. A fundamental obstruction at full prime powers

For a fixed prime $p$, Legendre's digit formula gives
$v_p(N)=n/(p-1)+O_p(\log n)$ (the subtraction at two is bounded).
Hence

$$
\log\varphi(p^{v_p(N)})=
\frac{n\log p}{p-1}+O_p(\log n).
$$

Every gap is a unit modulo this prime power by coprimality.
There are only $2^{\pi(n)}$ ordered splits, so their gap
residues lie in a set $A$ of at most that size. For the uniform
unit measure $U_q$, $U_q(A)\le2^{\pi(n)}/\varphi(q)$,
whereas the actual law gives $A$ mass one. Therefore its
total variation distance from uniform is at least

$$
1-\frac{2^{\pi(n)}}{\varphi(q)}
=1-\exp\left(-\frac{n\log p}{p-1}+o(n)\right)\to1.
$$

This is unconditional, using $\pi(n)=o(n)$. It is independent
of the fine local law and does not require actual residue
values to be distinct. It does not exclude the particular residue
$1$ from the support. At $p=2$, the full modulus is $2^{v_2(n!)-2}$,
with approximately $\exp(n\log2)$ size, far beyond (1).
The older atom obstruction I4.9 separately applies to the
absolute gap-one balancing window. Neither obstruction classifies
Brocard indices; both explain why a proof must go beyond the
small-modulus/smooth-distribution regime.

## 9. Exact computations and replay

The standard-library script
[joint_residue_check.py](../scripts/probability/joint_residue_check.py)
and [complete certificate](../docs/certificates/i4-joint-residue.json)
record two distinct exact computations.

Terminal band: six indices $64,100,160,200,256,320$, six
moduli $8,9,25,35,64,81$, and two closed ratio windows
$[2^k,2^{k+1}]$ for $k=0,\lfloor n/4\rfloor$.
These are band-only splits of $P=\prod_{\mathcal B}p$ with
$v_B$ a subset product, not full factorial splits. Every count is
an integer, with residues of $v_B$ listed in increasing order
of the units. For a window, $v_B$ lies in the exact interval
$[\lceil\sqrt{2^k P}\rceil,\lfloor\sqrt{2^{k+1}P}\rfloor]$.
Method A uses sieve primes, contiguous half subsets and binary
searches in sorted residue groups. Method B uses trial primes,
alternating half subsets and monotone two-pointer cumulative
counts; it subtracts counts below the exact lower endpoint.
All 72 residue-count vectors (1,680 entries) agree. A third
full enumeration at the four indices through 200 uses direct
integer comparisons $2^k u_B\le v_B\le2^{k+1}u_B$ and agrees
on all those vectors. No floating point arithmetic is used in
these tests.

Selected finite results (the modulus-81 unit group has size 54):

| n | k | Band primes | Assignments in window | Occupied units mod 81 |
|---:|---:|---:|---:|---:|
| 64 | 0 | 7 | 0 | 0 |
| 64 | 16 | 7 | 11 | 10 |
| 100 | 0 | 10 | 91 | 47 |
| 100 | 25 | 10 | 34 | 29 |
| 160 | 0 | 15 | 0 | 0 |
| 160 | 40 | 15 | 0 | 0 |
| 200 | 0 | 21 | 0 | 0 |
| 200 | 50 | 21 | 31,266 | 54 |
| 256 | 0 | 23 | 0 | 0 |
| 256 | 64 | 23 | 2,312 | 54 |
| 320 | 0 | 29 | 12 | 12 |
| 320 | 80 | 29 | 20 | 16 |

For $n=200,k=50$, counts per unit mod 81 range from 548 to
605; the total variation distance conditional on that window
from uniform on units is about 0.0091793 (computed from exact
counts as $\sum_r|54c_r-C|/(108C)$, $C$ the total).
Other finite rows have empty windows or sparse support even
when the number of available assignments is large.
These are important finite effects, not evidence for a uniform
finite cutoff: the band weights are nearly equal and integer
sign-count/parity constraints can dominate at modest $n$.
The theorem's width and eventual-modulus conditions are
asymptotic; these finite ratio windows do not certify it.

CRT: for every $4\le n\le50$, and each of
$2,3,4,8,9,12,16,25,27,35,64,81$ dividing $N$, the script
reconstructs all prime blocks exactly by repeated division.
It verifies (11)–(12) for all unit $W$ and all allocations
of the primes dividing the modulus, and checks the image
has the full unit-group size. Separately it enumerates all
ordered coprime splits of $N$, computes the actual signed
integer gap, strips its factor $v$ of the modulus-prime blocks
using a gcd, and checks (11) and the unit property.
There are 525 index–modulus pairs, 17,290 abstract unit-map
checks, and 2,981,248 actual split–modulus checks.
No full Brown-pair search beyond earlier work is claimed.

Reproduction from repository root:
~~~
python3 -m py_compile scripts/probability/joint_residue_check.py
python3 scripts/probability/joint_residue_check.py --output docs/certificates/i4-joint-residue.json
~~~
The script was run twice with byte-identical JSON.
Script SHA-256: f08621b9e143629bb58bb704d4bbc56768360b881b736683507cf846902e4427.
Certificate SHA-256: a7ab154ba62306889971d0e9bee07d9f02addb8551fa7e0a2e747ebf33027dcf.
Canonical rows SHA-256: 073b4b18f3f0ce0f9813b57294d1ad9a4ace3e90422eac6fb83e6af7b1f8686c.
Git blob hashes of the transferred script and certificate were
verified against the local executed bytes:
dc1e1f271c4b5d6ec93a478d19c72b7d27415a76 and
baf174eaf14ed2e98a528628d84044be3c2cda5f.

The prior continuation's script/certificate local blob hashes
also matched the remote committed bytes
(a571cac06751f39d3105501e3a0db270c0eb360c,
f386fe076cd230c3eaa81cff1bc81680f8ea1fa6).
The saved prior certificate and its replay were byte-identical.
The first 14 previous mass-threshold rows (through n=10000)
were rerun in this session and all matched.

## 10. Self-audit and verification limits

* The regularity theorem requires an eventual lower bound on every
  reduced residue class; the BV statement retains exceptions. No
  conclusion for an individual larger modulus follows from averaging.
* The mixed product concerns the selected product $R$, not the
  ratio of products squared. This is why nontrivial quadratic
  characters are correctly retained. The order $d$ multiplier
  moves a character shift by an integral multiple of pi.
* The strict choice $\tau<\tau'<\tau_\ast$ absorbs the entire
  multiplier $d\le q$ in the Fourier range; (10) accounts for
  the number of characters, not just an individual bound.
* The CRT map is used only for $q\mid N$ and unit gap residues.
  Nonunit residues are impossible, not asymptotically uniform.
  Conditioning on outside-band signs makes the target fixed.
* The normalized measures in (13)–(14) need not have total mass
  exactly one; positivity and truncated norms suffice. Uniformity
  in real interval locations follows from the kernel argument.
* The biased theorem centers at the requested target, rescales
  the Fourier cutoff by the actual standard deviation, and
  controls all individual event weights for the entropy count.
  It is not a Gaussian tail approximation for rare unbiased
  deviations. Strictly positive gap and the margin in the
  exponent in (5) are both needed.
* The finite experiments are exact counts for declared rational
  ratio windows, not measurements at the asymptotic microscopic
  width. The empty finite windows are kept in the evidence.
* The full prime-power support bound does not show that residue
  one is absent, nor does a small-modulus completion imply a
  Brown pair.

The remote I4 head was verified unchanged at its prior commit
at the start. Changed heads since the last audit were checked
by GitHub comparisons: A9 (3b489e2), R3 (3aedf22) and
abc-radical-gap-profile (30e4c70). R3 concerns transport of
canonical modular roots through factorial indices, not the
mixed distribution of coprime split gaps studied here.
No overlapping development of the selected I4 topic was found
in those visible changes. This is not a guarantee about unpushed work.

The pinned Lean/Lake toolchain, full repository checkout,
independent subagent execution, and lint/type-check executables
were unavailable in this session. Native Git access failed due to
DNS resolution; the available prior computation files and new
local computation files were used for the stated checks.
Publication uses the authenticated GitHub connector.
The standalone [auxiliary Lean draft](../lean/JointResidueDraft.lean)
only expresses the unit-group target equalities in (12);
it has not been built or axiom-audited and is outside generated
imports. No claim of formalization is made.
The full project test suite, registry generation and pinned
lint/type checks were not run. The claim registry and previous
proof statuses are preserved; this is a linked, unreviewed
continuation draft, not an independent hostile-referee pass.

## 11. Next research question

The remaining substantive gap is now explicit. A small-modulus
gap-one condition coexists with arbitrary-prefix superpolynomial
balance and exponentially many completions. Full prime-power
conditions at fixed small primes are instead far beyond the
uniform mixing regime. Study the actual multiplicative support
of the complementary prime-power products modulo such full
powers (especially the dyadic one), with simultaneous size
constraints; a result on the specific target residue rather
than a global uniform law would be needed. This note does not
assume or prove that support excludes the required target.

## Further continuation: exact reconstruction

[Exact prefix reconstruction and full dyadic support](I4-full-depth-support.md) gives an exact CRT reconstruction theorem at the cube-root prime cutoff, together with complete finite prefix reconstructions and shifted-lattice certificates for the full dyadic divisor condition. The new proof is not yet independently refereed or Lean-verified; registry statuses are preserved.
