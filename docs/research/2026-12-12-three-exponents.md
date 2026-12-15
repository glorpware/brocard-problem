# Pair separation using only three possible exponents

**PRO-11. Conditional on a restricted Dedekind GRH.** Let $n,R$ be integers, $n\ge10^9$, $L=\log n$, and

$$
n+1\le R,\qquad B=\log R\le 1.00001\sqrt n/17 .
$$

There is no simultaneous solution in positive integers

$$
x^2=1+n!,\qquad y^2=1+R n!, \tag{1}
$$

assuming GRH for the three fields in §2. It suffices to assume that every nontrivial zero of the Dedekind zeta function has real part $1/2$ for Galois number fields of degrees $2,4,6,20,42$. The fields used here have a cyclic normal subgroup with cyclic quotient. This hypothesis is unproved. We use no abc or announcement hypothesis.

Thus every two Brown indices $n,n+j$, $j\ge1$, would satisfy

$$
\boxed{j>\frac{\sqrt n}{17\log n}}\qquad(n\ge10^9). \tag{2}
$$

Indeed, a smaller or equal $j$ gives $B\le j(L+j/n)$ for their factorial quotient. The right side in (2) increases and is greater than 89 at $10^9$. Under the hypothesis the only pairs of Brown indices at distances through 89 would be $(4,5),(5,7),(4,7)$. For starts below $10^9$ this uses [P2.1](../../ai/P2.1.md), the published computation by Berndt and Galway, which we did not rerun. Such a start is at most 7 and an endpoint at these distances is at most 96.

The [degree-32 argument](2026-12-12-bounded-fields.md) still gives a different result with only extensions of degree a power of two. Here even the maximum degree 42 is independent of the index. The starting point is the [two-radical argument](2026-12-12-two-radicals.md). This version also uses a restriction on exact powers of those radicals and counts splitting over a subfield of half the original degree.

## 1. Selecting the exponent

Suppose (1), put $N=n!$ and $K=\mathbb Q(\sqrt R)$. We have $R<N$ by $N\ge2^{n-1}$. A square $R$ is impossible since $R-1$ is smaller than the gap below $(x\sqrt R)^2$. Also $K\ne\mathbb Q(\sqrt5)$ by the [regulator bound (2)](2026-12-12-regulator-gap.md). Otherwise the unit $(1+\sqrt5)/2$ would give $8B>n/(215r^2)$ where $r=15+\frac65\log(L/\log(10^9))$. But $8\cdot1.00001\cdot215r^2/\sqrt n<17$ at $10^9$ and decreases.

Write $\gamma_\pm=(y+x\sqrt R)/(\sqrt R\pm1)$ as before. Neither ratio is a seventh power in $K$. Indeed [the unconditional proof, §1](2026-12-12-odd-exponents.md#1-no-seventh-powers) applies verbatim with the present larger bound for $B$. The only use after $R<N$ is at its final comparison, which would require

$$
\tfrac37 n(L-1)\le\log7+\tfrac12 B+.35nL,
$$

impossible since $(\log7+B/2)/n<.001$ and $L>20.72$.

Choose $\ell=3$ if neither ratio is a cube in $K$. Otherwise choose $\ell=5$ if neither is a fifth power there. In the remaining case use $\ell=7$. In that case one ratio is a cube and the other a fifth power. To justify “the other”, neither ratio can be a fifteenth power. The modulus-15 proof in the same note, §2, still applies. Its only numerical use of the old $B$ bound after the size check is $(\log30+B/2)/n<.001$, still true. A cube that is a fifth power is a fifteenth power by Bézout's identity.

## 2. Passing to the smaller field

Write $M=K(\zeta_\ell)$. Its degree is $2(\ell-1)$ because the unique quadratic subfield of the prime cyclotomic field is imaginary at 3 and 7 (complex conjugation is nonsquare in the cyclic Galois group) and is $\mathbb Q(\sqrt5)$ at 5 by $\zeta_5+\zeta_5^{-1}$. Let $\sigma$ act by conjugation on $K$ and inversion on the roots of unity, and set $F=M^{\langle\sigma\rangle}$. Its degree is $m=\ell-1$ and its Galois group is cyclic by this description.

For each ratio $\gamma$ let $w^\ell=\gamma$, $H=M(w)$. The norm to $K$ and Bézout's identity show $\gamma$ is still not an $\ell$-th power in $M$. Hence $H/M$ is cyclic of degree $\ell$, being a nontrivial splitting field with group contained in the $\ell$-th roots of unity. The field $H$ is normal over $\mathbb Q$ since each automorphism on $M$ sends $\gamma$ to itself or its inverse. Extend $\sigma$ to $H$ by $w\mapsto w^{-1}$. This is an involution, central since each conjugate of $w$ has the form $\zeta_\ell^i w^{\pm1}$ and $\sigma$ inverts the entire expression. Thus

$$
E=H^{\langle\sigma\rangle}
$$

is Galois over $\mathbb Q$ and $E/F$ is cyclic of degree $\ell$. The fields for our hypothesis are $F,E_+,E_-$, with the two choices of $\gamma$. The last two may coincide.

Outside $2\ell R(R-1)$, a prime $\mathfrak q$ of $F$ of norm at most $n$ splits completely in at least one of $E_\pm$. Indeed over $M$ the ratio for equal signs or for opposite signs respectively reduces to a sign since the rational prime is at most $n$. As in §4 of the two-radical proof, every prime of $M$ above $\mathfrak q$ splits in the corresponding $H$. These extensions are unramified at the primes in question by the unit discriminant test. The Frobenius in $E/F$ therefore has order dividing the intervening residue degree, 1 or 2, and also dividing $\ell$, so is trivial.

## 3. Bounding the total discriminant

Write $\rho_D=\log|\Delta_D|/[D:\mathbb Q]$. It cannot increase on passing to a subfield. We have $\rho_M\le\frac12 B+\log2+\log\ell$. Put $\delta_\ell=1$ for $\ell=3,5$ and $\delta_7=1/3$. For an integer-normalized prime valuation $v$ on $M$,

$$
\sum_\pm {\bf1} _ {\ell\nmid v(\gamma_\pm)}
 \le\delta_\ell\sum_\pm |v(\gamma_\pm)|
 \le\delta_\ell v(R-1).
$$

For seven, every nonzero valuation has magnitude at least three by the choice in §1. The second inequality follows from the numerator norm and the product of the denominators, as in the two-radical proof. Namely, $0\le v(y+x\sqrt R)\le v(R-1)$ and the two nonnegative denominator valuations sum to $v(R-1)$.

Use [the local lattice with floors in §3](2026-12-12-two-radicals.md#3-the-ramification-cost-of-both-extensions) for the two extensions $H/M$. Taking norms and passing to subfields gives

$$
\begin{aligned}
 \rho_F+\rho_{E_+}+\rho_{E_-}
 &\le3\rho_M+2\log\ell+(1-1/\ell)\delta_\ell\log(R-1)\\
 &<c_\ell B+12,\qquad
 (c_3,c_5,c_7)=(13/6,23/10,25/14).
 \end{aligned} \tag{3}
$$

This is where the two exceptional power conditions **help**. Choosing seven without them would be more expensive.

## 4. Splitting contradiction

Use the smoothed sum $S_D$ of (5)–(7) of the bounded-degree proof, with prime-power weight $(\log N\mathfrak p)(1-N\mathfrak p^a/n)$ up to $n$. Splitting gives, unconditionally,

$$
S_F\le\frac{S_{E_+}+S_{E_-}}{\ell}+mL\frac{\log(2\ell R(R-1))}{\log2}.
 \tag{4}
$$

Each excluded rational prime costs at most $mL$ by counting powers separately. Now assume the specified GRH. Apply the same Grenié–Molteni inequality (7) for each of the three fields. By (3) and (4) we obtain

$$
\frac{1-2/\ell}{2}
 \le\frac{.538 m(c_\ell B+12)+5.388(1+2/\ell)}{\sqrt n}
 +\frac{3m(L+9)}n +\frac{mL(2B+\log(2\ell))}{n\log2}.
$$

After substituting $B\le1.00001\sqrt n/17$, every term beyond $.538m c_\ell\thinspace1.00001/17$ decreases. The total of these remaining terms is below $.003$ at $10^9$ even with $m=6$, $1+2/\ell\le5/3$, using $\sqrt n>31622$, $L<20.724$, $\log14<3$, $\log2>.69$. Thus the upper bounds for the right side at $\ell=3,5,7$ are respectively $.141,.295,.343$, all strictly below the left sides $1/6,3/10,5/14$. This proves (2). Without GRH the same proof forces a failure of the smoothed estimate in at least one of the specified fields.

## Sources and scope

The explicit analytic input is L. Grenié and G. Molteni (2016), [Explicit smoothed prime ideals theorems under GRH](https://doi.org/10.1090/mcom3039), *Mathematics of Computation* 85, 1875–1899, [Theorem 1.1](https://arxiv.org/pdf/1312.4465#page=3). The finite input is B. C. Berndt and W. F. Galway (2000), [On the Brocard–Ramanujan Diophantine equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$, *Ramanujan Journal* 4, 41–42, p. 41 near (2). The explicit progression estimates for the odd-power exclusions come from O. Ramaré and R. Rumely (1996), [Primes in arithmetic progressions](https://doi.org/10.1090/S0025-5718-96-00669-2), *Mathematics of Computation* 65, 397–425, Theorems 1 and 2, as detailed in the linked proof.

This argument concerns a pair of squares with a small quotient of the numbers one below them. Neither a full classification of pairs nor any exclusion of one isolated large Brown index follows.
