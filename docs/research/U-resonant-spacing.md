# Spacing of factorial residues with a prescribed harmonic sum

Written proof, 2026-12-10. Unconditional. No assertion of literature priority
or Lean verification is made here.

## A joint condition on two prime residues

For an odd prime $p$ and $0\le n<p$ define

$$
F_n=n!+1,\qquad H_n=\sum_{j=1}^n j^{-1}\in\mathbb F_p,
\qquad W_p=\frac{(p-1)!+1}{p}\in\mathbb Z.
$$

Set $H_0=0$. Call $n$ **resonant** at $p$ if $p\mid F_n$ and
$H_n\equiv W_p\pmod p$. The reason to impose both conditions is the
reflection between $n$ and $k=p-1-n$. When $n$ is odd, $k$ is odd and
Wilson's theorem gives $p\mid F_n$ if and only if $p\mid F_k$. For such a
pair there is a second congruence:

$$
\frac{F_n}{p}+\frac{F_k}{p}\equiv W_p-H_k\pmod p. \tag{1}
$$

Indeed $T=\prod_{j=1}^k(p-j)\equiv-k!(1-pH_k)\pmod{p^2}$. For singular
rows, $-k!=1-F_k\equiv1\pmod p$, so $T\equiv1-F_k-pH_k\pmod{p^2}$.
The identity $TF_n=T-1+pW_p$ and $p\mid F_n$ now give (1). Because the
nonzero residues modulo $p$ have inverses summing to zero, removing the
last $k$ terms of $H_{p-1}$ gives $H_n=H_k$ in $\mathbb F_p$.

Both members of an odd reflected pair with $p^2\mid F_n$ and
$p^2\mid F_k$ are therefore resonant. If a singular odd pair is not
resonant, at least one member has valuation exactly one, so at least one
is excluded by the modulus $p^2$. For distinct resonant rows, equation
(1) by itself permits nonzero opposite digits algebraically; no assertion
is made that such a pair exists. At a self-reflected resonant row the
two digits are equal, so their sum can vanish only if both vanish.
For example, at $p=11$ the self-reflected row $n=k=5$ is resonant with
both digits zero. The proof of (1) does not require the reflected rows
to be distinct.

## A gap-dependent integer obstruction

The spacing argument applies to any fixed nonzero $a\in\mathbb F_p$ and
any $b\in\mathbb F_p$. Suppose $0\le x<x+d<p$ satisfy

$$
x!\equiv(x+d)!\equiv a\pmod p,\qquad H_x=H_{x+d}=b.
$$

Define monic polynomials and an integer

$$
P_d(X)=\prod_{j=1}^d(X+j),\qquad f_d=P_d-1,\qquad
R_d=\operatorname{Res}(f_d,f' _ d).
$$

Then

$$
p\mid R_d,\qquad 0<|R_d|\le d^d(d^d+1)^{d-1}. \tag{2}
$$

Moreover, if $d$ is even and $2x+d+1\ne p$, then

$$
p^2\mid R_d. \tag{3}
$$

Thus a fixed nonzero gap can occur at only finitely many primes, uniformly
in the starting index, the chosen factorial residue and the harmonic sum.
Taking $a=-1$ and $b=W_p\bmod p$ specializes the result to resonant rows.
The argument does not assume a distribution for Wilson quotients.

### Proof of the divisibility assertions

The factorial equality gives $P_d(x)=1$ in $\mathbb F_p$. Since none of
$x+1,\ldots,x+d$ vanishes there, the derivative identity

$$
P' _ d(x)=P_d(x)\sum_{j=1}^d(x+j)^{-1}=0
$$

follows from the harmonic equality. So $f_d$ and $f' _ d$ have a common
root modulo $p$.

For clarity, $R_d$ can be defined as the determinant of multiplication by
$f' _ d$ on the free rank $d$ module $\mathbb Z[X]/(f_d)$ in the monomial
basis. This is the resultant convention for a monic first polynomial.
It is an integer. After reduction modulo $p$, evaluation at a common root
is a nonzero linear functional killing the image of that multiplication
map. Its determinant therefore vanishes modulo $p$.

For even $d$, the symmetry $P_d(-d-1-X)=P_d(X)$ yields a second common
root $-d-1-x$ modulo $p$. It is distinct from $x$ unless
$2x+d+1\equiv0\pmod p$. Under the stated index bounds this positive
integer is less than $2p$, so the only possible equality is $2x+d+1=p$.
When the roots are distinct their evaluation functionals are independent:
on $1,X$ the two rows have nonzero determinant. Hence the reduced matrix
has rank at most $d-2$. To see that this forces $p^2\mid R_d$, choose
rows giving a basis of its row space modulo $p$. Subtract integer lifts
of the appropriate linear combinations of these rows from the remaining
rows. At least two rows are now divisible by $p$, and these operations
preserve the determinant. This proves (3).

### Nonvanishing and the size of the obstruction

The derivative $P' _ d$ has exactly one real root in each of the $d-1$
intervals between successive roots $-d,\ldots,-1$ of $P_d$: Rolle's
theorem supplies these distinct roots and the degree permits no others.
At each such critical point the absolute value of $P_d$ is maximal in its
gap, since both endpoints are zeros and there is no other critical point
in the gap.

At the midpoint of the gap between $-j-1$ and $-j$, with $1\le j<d$,
the absolute product is $B_jB_{d-j}$, where

$$
B_s=\prod_{i=1}^s(i-1/2).
$$

The ratio of consecutive midpoint products is
$(j+1/2)/(d-j-1/2)$, so the minimum occurs at a central gap. For
$d=5$ the minimum is $B_2B_3=45/32>1$. As $d$ increases beyond five,
each step multiplies the central minimum by a factor greater than one.
Consequently $|P_d(c)|>1$ at every critical point $c$ for $d\ge5$.
In particular $P_d(c)\ne1$.

For the small degrees the following exact values use the same convention.
The discriminant is $(-1)^{d(d-1)/2}R_d$ because $f_d$ is monic.

| $d$ | $R_d$ | $\operatorname{disc}(f_d)$ |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | $-5$ | 5 |
| 3 | 23 | $-23$ |
| 4 | $-448$ | $-448$ |

Here is a direct check. The derivative is one for $d=1$. For $d=2$
the critical value of $f_2$ is $-5/4$. For $d=3$, set $z=X+2$ so
$f_3=z^3-z-1$; its critical values at $z=\pm1/\sqrt3$ have product
$23/27$. For $d=4$, set $z=X+5/2$ so
$f_4=(z^2-9/4)(z^2-1/4)-1$; the critical values at $0,\pm\sqrt5/2$
are $-7/16,-2,-2$.

To verify the size estimate and the small-degree computations, the
critical-value product formula here is

$$
R_d=d^d\prod_{P' _ d(c)=0} f_d(c).
$$

Indeed, multiplication by $X$ in the monomial basis has companion matrix
with characteristic polynomial $f_d$. Triangularizing that matrix over
$\mathbb C$ gives $R_d=\prod_{f_d(\alpha)=0} f' _ d(\alpha)$ with roots
counted with multiplicity. Factoring the degree $(d-1)$ polynomial
$f' _ d$ and interchanging the products gives the displayed formula: the
leading coefficient contributes $d^d$ and the sign is
$(-1)^{d(d-1)}=1$. The empty product covers $d=1$.

Every critical point is between $-d$ and $-1$, so $|c+j|\le d$ for each
factor and $|f_d(c)|\le d^d+1$. All these factors are nonzero by the
preceding argument. This proves the size and nonvanishing assertions of
(2). The sign $P_d-1$ is essential: for example,
$P_4+1=(X^2+5X+5)^2$ is not squarefree.

## Explicit spacing and its limits

Let $s=1$ in general and $s=2$ under the additional hypotheses of (3).
For an actual pair, $d=1$ is impossible by (2). Taking logs gives

$$
s\log p\le d\log d+(d-1)\log(d^d+1)
\le d^2\log d+(d-1)\log2. \tag{4}
$$

For $p\ge5$ this implies the explicit lower bound

$$
d\ \ge\ \sqrt{\frac{s\log p}
 {\max\lbrace s,\thinspace\tfrac12\log\log p+\log2\rbrace}}.
$$

Indeed if $d>\sqrt{\log p}$ the conclusion is immediate from the first
entry of the maximum; otherwise use $\log d\le\tfrac12\log\log p$ in
(4) and $(d-1)\log2\le d^2\log2$. In particular the asymptotic lower
constant is $\sqrt{2s}-o(1)$ on the scale
$\sqrt{\log p/\log\log p}$. For two odd resonant rows, $d$ is even,
and the stronger constant applies whenever the pair is not itself a
reflection.

This is a local restriction on a specific joint residue. It does not
limit gaps between arbitrary Brocard indices, force a singular prime for
an individual factorial, or show that a resonant row actually has two
vanishing valuation digits. In particular, on long intervals the known
$O(L^{2/3})$ bound for a single prescribed factorial residue can yield a
stronger count than spacing alone. Its source and hypotheses are given in
the [literature audit](U-prime-literature-audit.md). The additional
information here is a gap-dependent finite exceptional set of primes for
the joint factorial and harmonic condition.
