# A pair gap using number fields of degree at most 32

**PRO-11. Conditional on GRH, with an unconditional alternative.** This takes the splitting argument in [Two radical extensions](2026-12-12-two-radicals.md) in a different direction. The degree stays bounded. Instead of making the prime exponent large enough to avoid global powers, we test eighth powers. A global eighth power would place a quarter of the factorial in just two residue classes.

## 1. Statement

Let $n\ge10^9$ and $R$ be integers, $L=\log n$, $B=\log R$, and suppose

$$
n+1\le R,\qquad B\le\frac{\sqrt n}{107}. \tag{1}
$$

Under the generalized Riemann hypothesis (GRH) for Dedekind zeta functions of the fields specified below, there are no simultaneous positive integer solutions of

$$
x^2=1+n!,\qquad y^2=1+R n!. \tag{2}
$$

It suffices to assume that all zeros with real part strictly between zero and one have real part $1/2$ for the Dedekind zeta functions of Galois extensions of $\mathbb Q$ of degree a power of two at most 32. We give more specific fields in §4. This is a hypothesis, with no reliance on a proof announcement or on abc.

In particular any two Brown indices $n,n+j$, $j\ge1$, must satisfy

$$
\boxed{j>\frac{\sqrt n}{108\log n}}\qquad(n\ge10^9) . \tag{3}
$$

Indeed, a smaller or equal $j$ would give $B=\log((n+j)!/n!)\le j(L+j/n)\le\sqrt n/107$. The right hand side of (3) increases and is greater than 14 at $10^9$. By [P2.1](../../ai/P2.1.md) the only pairs at distances at most 14 would therefore be $(4,5),(5,7),(4,7)$. Our finite input is the published search to $10^9$, not rerun here. If the first index lies below the search boundary it is $4,5$ or $7$, and the second in this range of gaps is at most 21.

We first set up the fields and a splitting inequality independent of the analytic hypothesis.

## 2. A fixed cyclotomic field and a norm

We have $R<n!$ since $2^{n-1}>R$. A square $R$ is impossible since $R-1$ is strictly between zero and the gap below $(x\sqrt R)^2$. Also $K=\mathbb Q(\sqrt R)$ cannot equal $\mathbb Q(\sqrt2)$. In that case the unit $1+\sqrt2$ and [the unconditional regulator estimate, (2)](2026-12-12-regulator-gap.md) would force

$$
8B>n/(215r^2),\qquad r=15+\tfrac65\log(L/\log(10^9)).
$$

But $8\cdot215r^2/\sqrt n<107$ at $10^9$ and decreases.

Set

$$
M=K(\zeta_{16}),\qquad
 \sigma(\sqrt R)=-\sqrt R,\quad \sigma(\zeta_{16})=\zeta_{16}^{-1},
 \qquad F=M^{\langle\sigma\rangle}.
$$

The three quadratic subfields of $\mathbb Q(\zeta_{16})$ are $\mathbb Q(i),\mathbb Q(\sqrt2),\mathbb Q(\sqrt{-2})$, by the group $(\mathbb Z/16)^\times\simeq C_2\times C_4$ and the exhibited square roots. Thus $M/\mathbb Q$ is abelian of degree 16, $\sigma$ is well defined, and $[F:\mathbb Q]=8$. Write

$$
\mathcal T=\lbrace z\in M^\times:z\sigma(z)=1\rbrace,\quad
 \alpha=y+x\sqrt R,\quad u_\pm=\sqrt R\pm1,\quad
 \gamma_\pm=\alpha/u_\pm .
$$

Since all three numerators and denominators have the same quadratic norm $1-R$, the two ratios lie in $\mathcal T$, as does $\zeta_{16}$. Both ratios are positive and greater than 1 in the chosen embedding.

### If a ratio is not an eighth power

For $\gamma$ one of the two ratios outside $\mathcal T^8$, take the largest $a\in\lbrace0,1,2\rbrace$ with $\gamma=z^{2^a}$ for $z\in\mathcal T$. Put

$$
d(z)=2+z+1/z,\qquad E=F(\sqrt{d(z)}).
$$

Here $z\ne-1$. This gives a **quadratic** extension. In fact if $d(z)$ were a square in $F$, then $(1+z)/\sqrt{d(z)}$ would be a square root of $z$ in $\mathcal T$. Also $E\subset M(\sqrt z)$ by taking the sum of the root and its inverse. Any two choices of $z$ differ by a root of unity of order dividing 4, a square in $\mathcal T$. More generally replacing $z$ by $z^{-1}$ or $zv^2$, $v\in\mathcal T$, preserves the class of $d(z)$ modulo squares in $F$ whenever both values are nonzero. For the second operation the quotient is the square of $(1+zv^2)/(v(1+z))$, which is fixed by $\sigma$ inside the square. For every automorphism of $M/\mathbb Q$, $\gamma$ maps to itself or its inverse. Thus the squareclass is stable and $E/\mathbb Q$ is Galois. This also follows by extending each automorphism of $F$ to $M$ and applying the preceding calculation.

### Local splitting

Let $\mathfrak q$ be a prime of $F$ of norm at most $n$, away from $2R(R-1)$. The quadratic algebra of $M/F$ is split or unramified at $\mathfrak q$. All $\gamma_\pm$ and their roots in $M$ are units there. Both $x,y$ reduce to signs at the underlying rational prime. When the signs agree, $\gamma_+$ reduces to a sign. When they differ, $\gamma_-$ does. This works in the full quadratic residue algebra, including both components in the split case.

For a ratio outside $\mathcal T^8$ reducing to a sign, $z^{2^{a+1}}$ reduces to 1. In that residue algebra all such norm-one roots of unity of order dividing 8 are squares of norm-one roots of unity, since $\zeta_{16}$ remains primitive and has norm one. In the split case the two components are inverses, and in the field case there are at most eight roots of $Z^8-1$. Lift the chosen square root of $z$ by simple-root lifting, in both components if necessary. Its relative norm has square 1 and reduces to 1, so is 1. The sum of this local root and its inverse belongs to the base completion and squares to $d(z)$. Thus $\mathfrak q$ splits in $E/F$, even if the reduction of $d(z)$ is zero.

## 3. Excluding global eighth powers

Here we use the elementary factor identities from [the cross-factor argument](2026-12-12-cross-factors.md), with arbitrary $R$ in (1). Set $a=(x-1)/2$, $b_0=(y-1)/2$. Assign each full prime-power block of $n!/4$ to a cell according to which of $a,a+1$ and which of $b_0,b_0+1$ it divides. Use cells $A_0,B_0,C_0,D_0$ with

$$
a=A_0B_0,\quad a+1=C_0D_0,\qquad
 b_0=pA_0C_0,\quad b_0+1=qB_0D_0,\qquad pq=R.
$$

This works even at primes dividing $R$. For completeness, with $k=qD_0^2-pA_0^2$ and $\ell=pC_0^2-qB_0^2$, the two differences of 1 give

$$
k C_0=A_0+qD_0,\quad \ell D_0=pC_0-B_0,\quad
 (y+x)/2=kB_0C_0,\quad (y-x)/2=\ell A_0D_0.
$$

Multiplying the last two identities gives $k\ell=R-1$, with $k,\ell>0$. Put $N=n!$. Both $C_0$ and $D_0$ satisfy

$$
\log T\ge\tfrac14\log N-\tfrac12 B-\log 4,\qquad T=C_0,D_0 . \tag{4}
$$

Indeed $C_0^2=(A_0C_0)(B_0C_0)/(A_0B_0)$ and $D_0^2=(B_0D_0)(A_0D_0)/(A_0B_0)$. Each numerator factor is at least $\sqrt{RN}/(4R)$ by $p,q,k,\ell\le R$ and $y\ge2x$. The common denominator is less than $\sqrt N$.

Suppose $\gamma=w^8$ with $w\in\mathcal T$, taking $\gamma_+$ with $T=D_0$ or $\gamma_-$ with $T=C_0$. Multiplying $w$ by an eighth root of unity we may take the positive real root. Every automorphism of $M/K$ preserves reality by commutativity with complex conjugation. Thus each maps $w$ to $\pm w$, giving $w^2\in K$. The only real quadratic subextension of $M/K$ is $K(\sqrt2)$ by the group computation in §2. Hence $w\in K(\sqrt2)$, where $\sigma$ fixes $\sqrt2$ and conjugates $K$.

An odd prime $r\mid T$ gives $x\equiv-1\bmod r$, and $y\equiv-1$ for $D_0$ or $+1$ for $C_0$. Choose a prime above $r$ at which $u_\pm$ for the selected ratio is a unit. Such a choice exists even for $r\mid R-1$, since the two denominators differ by 2 and are negatives of each other's conjugates. Then $\gamma\equiv-1$ at that prime. Thus $w$ is a local unit of residue order exactly 16. The residue of $w^2$ has order 8. In $K$ this order divides $r-1$ at a split or ramified prime and $r+1$ at an inert prime by the norm-one relation. Hence $r\equiv\pm1\bmod8$ and $\sqrt2$ already belongs to $\mathbb Q_r$. Now $w$ itself reduces in $\mathbb F_r$ at a split or ramified prime of $K$. At an inert prime its Frobenius fixes $\sqrt2$ and conjugates $K$, so $w^r\equiv\sigma(w)=1/w$. We conclude that every such $r$ satisfies $r\equiv\pm1\bmod16$.

The cell $T$ cannot be even. Otherwise it receives the entire dyadic block of $N/4$, so the same signs hold modulo $2^{e_2-1}$, where $e_2=v_2(N)$. At a prime above 2 normalize $v(2)=1$. Since $v(u_\pm)\le B/\log2$, we would have

$$
v(w^8+1)\ge e_2-1-B/\log2>1 .
$$

But $w$ lies in a field of degree at most four, and reduces to 1 since the residue field has characteristic two. Thus $v(w-1)\ge1/4$. Squaring three times using $v(z^2-1)\ge\min(2v(z-1),1+v(z-1))$ gives $v(w^8-1)\ge2$, a contradiction.

We have put every prime factor of $T$ in the two indicated odd classes. As $T\mid N$, the [unconditional quarter estimate](2026-12-12-quarter.md) yields $\log T<\tfrac14\log N-.045n$, contrary to (4). This rules out the two global eighth powers without GRH.

## 4. Counting the two quadratic extensions

Let $E_+,E_-$ be the fields of §2. Put $P=E_+E_-$ and $b=[P:F]\in\lbrace2,4\rbrace$. In particular $P$ is Galois over $\mathbb Q$ of degree at most 32. For any field $H$ write $d_H=[H:\mathbb Q]$, $\rho_H=\log|\Delta_H|/d_H$ and

$$
S_H=\sum_{N\mathfrak p^k\le n,\ k\ge1}
    (\log N\mathfrak p)(1-N\mathfrak p^k/n).
$$

Here $N\mathfrak p$ denotes absolute ideal norm. The sum runs over prime ideals and their powers. All extensions in this count are unramified outside $2R(R-1)$, since away from those primes the roots $z$ are local units and the discriminants of the quadratic polynomials with roots $\sqrt z$ are units. The local argument in §2 gives the unconditional inequality

$$
S_F+\frac{S_P}{b}-\frac{S_{E_+}}2-\frac{S_{E_-}}2
 \le 16 L\frac{\log(2R(R-1))}{\log 2}. \tag{5}
$$

In detail, for a prime of $F$ outside the excluded set and each $k$, the normalized contribution upstairs is the contribution of the base prime power multiplied by the indicator that the $k$-th power of Frobenius is trivial in the relative Galois group. This follows by summing over the primes above it using their common residue degree. The indicator for $P$ is the product of those for $E_\pm$, including when they coincide. At least one of the two is one. Thus the four contributions cancel. For excluded primes retain the two positive terms. Every rational prime costs at most $d_H L$ in $S_H$ by summing all powers at each prime above it, giving (5).

### Small discriminants

The discriminant of $X^8+1$ and then of $X^2-R$ gives

$$
\rho_F\le\rho_M\le\log8+\tfrac12\log(4R).
$$

The inequality for a subfield follows by the discriminant tower formula. For a local integer-normalized valuation $v$ on $M$, adjoining $\sqrt z$ costs at most

$$
2v(2)+{\bf1} _ {2\nmid v(z)}
$$

in relative discriminant exponent. Use the integral lattice with basis $1,\sqrt z/\pi^{\lfloor v(z)/2\rfloor}$ and local uniformizer $\pi$, or zero cost when the extension is trivial. Negative valuations are allowed. The costs for two successive square roots add after normalization, since a valuation and the bound on it can be multiplied by the intervening ramification index. More explicitly the odd-valuation indicator upstairs is at most that index times the indicator downstairs.

Write $a_0=v(\alpha)$, $c_\pm=v(u_\pm)$, $s=v(R-1)$. Then $0\le a_0\le s$ and $c_++c_-=s$. The two odd-valuation indicators for the $z$'s in §2 sum to at most

$$
|v(\gamma_+)|+|v(\gamma_-)|=|a_0-c_+|+|a_0-c_-|\le s,
$$

the last inequality by convexity on $[0,s]$. Take ideal norms and use the inclusions $E_\pm\subseteq M(\sqrt{z_\pm})$ and $P\subseteq M(\sqrt{z_+},\sqrt{z_-})$. For the two single extensions together the increment above $2\rho_M$ is at most $2\log2+\tfrac12\log(R-1)$, and for the double extension the increment above $\rho_M$ has the same upper bound. Consequently

$$
\rho_F+\rho_P+\rho_{E_+}+\rho_{E_-}
 \le4\rho_M+4\log2+\log(R-1)<3B+14 .\tag{6}
$$

These estimates include all ramification at 2.

### Where GRH enters

We use GRH only for the four fields $F,E_+,E_-,P$ in (5). As in [the odd-prime argument, (6)](2026-12-12-two-radicals.md), the first estimate of Grenié and Molteni, Theorem 1.1, then implies

$$
|S_H-n/2|\le\sqrt n\thinspace(.538\thinspace d_H\rho_H+5.388)+d_H(L+9).\tag{7}
$$

The main term on the left of (5) is $n/(2b)\ge n/8$. Using (6) and $d_F=8$ gives

$$
\frac18\le
 \frac{8\cdot .538(3B+14)+2.5\cdot5.388}{\sqrt n}
 +\frac{32(L+9)}n +\frac{16L(2B+\log2)}{n\log2}
 <.124 .
$$

For the strict inequality put $B=\sqrt n/107$. The constant part $24\cdot .538/107$ is below $.12068$, and all the remaining terms decrease. At $10^9$ use $20.72<L<20.724$, $\sqrt n>31622$, $.69<\log2<.70$. This contradiction proves the result with the stated hypothesis.

**Unconditional alternative.** A pair in the indicated range produces the fields in (5)–(6) and forces (7) to fail for at least one of them. This is a restriction on a single pair. No assertion about a zero at a specified height follows here. The argument does not give a contradiction for an isolated Brown index.

## 5. Comparisons and sources

The earlier [odd-prime construction](2026-12-12-two-radicals.md) counts two splitting sets separately, at the cost of a growing exponent and degree. Two quadratic extensions would give no saving by addition alone. Subtracting their intersection in (5) and using the relative norm in §2 allow fixed degrees. The factor of $\log n$ in the denominator of (3) comes from changing a bound on $\log R$ to a bound on the number of terms in $R$.

- L. Grenié and G. Molteni (2016), [Explicit smoothed prime ideals theorems under GRH](https://doi.org/10.1090/mcom3039), *Mathematics of Computation* 85, 1875–1899, [Theorem 1.1](https://arxiv.org/pdf/1312.4465#page=3).
- B. C. Berndt and W. F. Galway (2000), [On the Brocard–Ramanujan Diophantine equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$, *Ramanujan Journal* 4, 41–42, p. 41 near (2).
- The unconditional [regulator](2026-12-12-regulator-gap.md), [factor allocation](2026-12-12-cross-factors.md) and [factorial weights](2026-12-12-quarter.md) have proofs and their own source pointers.
