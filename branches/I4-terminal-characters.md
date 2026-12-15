# Prime phases near the top of the factorial

The primes $n/2<p\le n$ have exponent one in $N=n!/4$ for
$n\ge4$ apart from any adjustment at two. They control very
fine intervals in the logarithm of the ratio of two coprime
factors. We first estimate characters on this band **assuming
[Dirichlet GRH, B3.15](B-witness-scales.md)**, including the
Riemann hypothesis for zeta. B3.15 stays explicit here.
[The local source guide](R-grh-shift-rank.md#which-theorem-transfers)
records the upstream verification reports and the absence of a
local rebuild. The unconditional estimates use smaller moduli
and lower frequencies.

### I4.29 A translated triangle in the explicit formula

**Plain statement:** Assume Dirichlet GRH. Put
$\ell=(\log 2)/2$, $l=\log(n/\sqrt2)$,
$H(x)=\max(0,1-|x|/\ell)$ and

$$
J(v)=2^{-1/4}\int_{-\ell}^{\ell}e^{(1/2+iv)x}H(x)\thinspace dx,\qquad
 A=J(0)=2^{-1/4}\frac{16\sinh^2(\ell/4)}{\ell}>0.29.
$$

For any Dirichlet character $\chi$ modulo $B$ with primitive
conductor $q$, uniformly for $\log B\le C\sqrt n$ with $C$
fixed and all real $v$,

$$
\left|\sum_{n/2<p\le n} \frac{\log p}{\sqrt p}
     H(\log p-l)\chi(p)p^{iv}
 -\mathbf1_{\chi\ {\rm principal}}\sqrt n\thinspace e^{ivl}J(v)\right|
 \le\log q+\log(2+|v|)+O_C(\log^2 n). \tag{1}
$$

**Proof idea:** Use a triangular function centered at zero.
Its Fourier transform is nonnegative, so the explicit formula
bounds the absolute contribution of the zeros. Shifting the
triangle to the desired primes only rotates those terms when
the zeros are on the critical line. The gamma factor accounts
for the logarithm of the frequency.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.translated_error`](../lean/drafts/TranslatedZeros.lean) — Given nonnegative weights, unit phases, the translated identity and both error bounds. The explicit formula under Dirichlet GRH is an input.

**Input.** H. L. Montgomery and R. C. Vaughan, *Multiplicative
Number Theory I. Classical Theory*, Cambridge University Press
(2006), [DOI](https://doi.org/10.1017/CBO9780511618314.014),
[§12.2, Theorem 12.13, (12.20)–(12.22), printed p. 410](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/16.0_pp_397_418_Explicit_formulae.pdf#page=14).
We apply the theorem to the primitive character inducing
$\chi$, including the character of conductor one. Its test
function is $F(x)=2\pi w(-2\pi x)$ with $w$ compactly
supported and Lipschitz for each choice of parameters. Thus
the exponential integrability and variation conditions,
the midpoint convention and the regularity at zero hold.
Real and imaginary parts may be used separately.

**Central test.** Take $w(x)=e^{ivx}H(x)$. At a zero
$\rho=1/2+i\gamma$ the transform in the theorem is
$\int H(x)e^{i(\gamma+v)x}dx\ge0$ since $H$ is the
autocorrelation of the indicator of $[-\ell/2,\ell/2]$
divided by $\ell$. There are no prime terms since $\ell<\log2$.
The possible pole terms are bounded independently of $v$.
The value at zero contributes $\log q+O(1)$ since there are
only two parities. With parity parameter $\kappa=0$ or $1$ the
remaining integral is

$$
\int_0^\infty\frac{e^{-(1+2\kappa)x/2}}{1-e^{-2x}}
      (2-2H(x)\cos(vx))\thinspace dx
 =\int_0^\ell\frac{1-\cos(vx)}x\thinspace dx+O(1)
 =\log(2+|v|)+O(1).
$$

Use the expansion $1/(2x)+O(1)$ of the kernel at zero.
After rescaling, integration by parts bounds the cosine
integral from one to any larger endpoint. Consequently the
nonnegative zero sum converges and is bounded by
$\log q+\log(2+|v|)+O(1)$.

**Translated test.** Take $w(x)=e^{ivx}H(x-l)$. This multiplies
each zero term by $e^{i(\gamma+v)l}$, of magnitude one. The
prime sum for the primitive character now occurs with negative
sign, with its conjugate absent since $w(-\log m)=0$ at
positive prime powers $m$. The value at zero vanishes and
the gamma integral costs $O(n^{-1/2})$ by its exponential
kernel. The two transforms at one and zero for the principal
character give the displayed main term and an $O(n^{-1/2})$
remainder respectively. The contribution from proper powers
of primes is $O(\log^2 n)$, counting at most $\sqrt n$
bases for each of $O(\log n)$ exponents. Dropping primes
of $B$ in the band costs $O((\log B)/\sqrt n)$. This proves
(1). Integrating the triangle gives the value of $A$.
For the numerical margin use $\sinh x>x$ at $x>0$,
$2^{-1/4}>0.84$ and $\log2>0.693$ by the first three positive
terms of $2\sum_{j\ge0}(1/3)^{2j+1}/(2j+1)$.

### I4.30 Uniform phase separation in a fixed progression

**Plain statement:** Assume Dirichlet GRH. Let $d\ge1$ be fixed,
$d\mid B$, and let $G$ be the subgroup of units modulo $B$
that are one modulo $d$. Among primes in $(n/2,n]$ belonging
to $G$, retain all but $o(n/\log n)$ in a set $\mathcal P$.
Fix $\epsilon>0$. Suppose

$$
\log B+\log(2+|v|)\le(A/\varphi(d)-\epsilon)\sqrt n.
$$

For any character $\psi$ of $G$ and real $\theta$,

$$
\sum_{p\in\mathcal P}|1-e^{i\theta}\psi(p)p^{iv}|^2
 \gg_{d,\epsilon,v_0} n/\log n \tag{2}
$$

if $\psi$ is nonprincipal or $|v|\ge v_0$ for any fixed
$v_0>0$. Onset can also depend on the deletion bound.

**Proof idea:** Average (1) over extensions of the subgroup
character. The principal term disappears for nontrivial
characters of the subgroup. At high frequencies it is small
for every character. For bounded frequencies of the principal
character use the strict triangle inequality in the limiting
integral.

**Lean:** Uncompiled draft.

- [`Brocard.Draft.Split.deficit_chords`](../lean/drafts/PhaseGap.lean) — Turning a weighted deficit into unweighted separation, given the bound from the explicit formula.

**Proof.** The map from the units modulo $B$ to the units
modulo $d$ is onto by prime-power lifting and the Chinese
remainder theorem. Extend $\psi$ to the units modulo $B$.
To extend a character over one extra generator, if its least
positive power in the current subgroup is the $r$-th, choose
any $r$-th root of the prescribed value for its image. This
gives a well-defined extension, and iteration suffices.
There are $\varphi(d)$ extensions by multiplication by the
characters of the quotient. Averaging their values imposes
the subgroup by orthogonality.

Give each prime the nonnegative weight in (1) before
$\chi(p)p^{iv}$. The weight on $\mathcal P$ is
$(A/\varphi(d)+o(1))\sqrt n$. To see this, average (1) with
modulus $d$ over all its characters at $v=0$. Each prime costs
$O(\log n/\sqrt n)$, so the removed primes and the
$O(\sqrt n/\log n)$ band primes of $B$ are negligible.

For a nonprincipal $\psi$, (1) thus bounds the absolute
weighted sum of $\psi(p)p^{iv}$ on $\mathcal P$ by the
total weight minus at least $\epsilon\sqrt n/2$ eventually.
For the principal character one extension contributes a
main term of magnitude $\sqrt n|J(v)|/\varphi(d)$ in the
average. This costs at most $\epsilon\sqrt n/4$ once
$|v|$ exceeds a sufficiently large fixed constant, by
integration by parts. On the remaining compact range
bounded away from zero, average (1) again with modulus $d$
before the deletions. This gives the same main term with
uniform $o(\sqrt n)$ error after the deletions.
There $|J(v)|<A$ with a uniform gap since $e^{ivx}$ is
nonconstant on the open interval. In every case twice the
difference between the total weight and this absolute sum
bounds the weighted version of (2) from below. Divide by
the maximum allowed weight to finish.
