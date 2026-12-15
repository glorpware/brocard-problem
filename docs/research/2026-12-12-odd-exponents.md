# Odd powers in the norm ratios

**PRO-11.** Section 1 alone excludes seventh powers for both ratios, without any zero hypothesis, under the hypotheses below. Sections 2–3 bound **every** odd exponent unconditionally. Section 4 adds Dirichlet GRH only for a further reduction.

Assume $n,R$ are integers with $n\ge10^9$, $N=n!$, $L=\log n$, $n+1\le R$ and $\log R\le\sqrt n/45$. Suppose $x,y>0$ are integers with $x^2=N+1$, $y^2=RN+1$. Then $R$ is nonsquare, since $R<N$ by $N\ge2^{n-1}$, and $R-1$ is smaller than the gap below $(x\sqrt R)^2$ if $R$ is square. In $K=\mathbb Q(\sqrt R)$ write

$$
\gamma_\pm=\frac{y+x\sqrt R}{\sqrt R\pm1}.
$$

Each has norm one and is greater than $\sqrt N$. For either $\gamma$, if $\gamma=w^m$ in $K$ with $m$ positive and odd, then

$$
m\in\lbrace1,3,5\rbrace. \tag{1}
$$

This is unconditional. Under Dirichlet GRH, $5$ is also impossible for $R\le n^A$ at all sufficiently large $n$, for each fixed $A$.

## 1. No seventh powers

This section is independent of all later sections. The exact identities from the [cross-factor note](2026-12-12-cross-factors.md) give

$$
\gamma_+-\gamma_+^{-1}=\frac{4AD\sqrt R}{k},\qquad
 \gamma_--\gamma_-^{-1}=\frac{4BC\sqrt R}{\ell},\qquad
 ABCD=N/4.
 \tag{2}
$$

Here $k,\ell$ are positive integers. Suppose $\gamma=w^7$. Then $w>1$ has norm one. Write $c/b=w+w^{-1}$ in lowest terms, $b>0$. The number

$$
M=b^6\frac{w^7-w^{-7}}{w-w^{-1}}
   = b^6 w^{-6} (1+w^2+\cdots+w^{12})
$$

is an integer prime to $b$. Indeed the symmetric Laurent polynomial $w^{-6}(1+w^2+\cdots+w^{12})$ is a monic integral polynomial of degree six in $w+w^{-1}$ by the trace recurrence. Hence $M\equiv c^6\pmod b$ and

$$
\log M\ge6\log w>\tfrac37\log N. \tag{3}
$$

For $r\mid M$, $w$ is a unit at every place above $r$ by the trace and norm. If $r\ne7$, $w^2$ has exact order 7 in the residue field, since $1+Z+\cdots+Z^6$ has value 7 at 1. The residue order divides $r-1$ for split or ramified primes, or $r+1$ for inert primes by norm one. Hence $r\equiv\pm1\pmod7$. If $r=7$, use a valuation normalized by $v(7)=1$. The residue of $w^2$ is 1, so $v(w^2-1)\ge1/2$. Expanding $(1+(w^2-1))^7$ shows that the valuation of the geometric sum is exactly one, by the unique least term after division by $w^2-1$.

At any $r\mid M$ with $r\ne7$, normalizing $v(r)=1$ gives $v(M)\le v(\gamma-\gamma^{-1})$ since $w-w^{-1}$ is locally integral. Thus by (2),

$$
\log M\le \log 7+\tfrac12\log R + W_7,\qquad
 W_d=\sum_{r\equiv\pm1\bmod d}v_r(N)\log r,
 \tag{4}
$$

where the sum is over rational primes. Indeed both $4AD$ and $4BC$ divide $N$.

**An explicit prime bound.** For $\theta_d(t)=\sum_{r\le t,\ r\equiv\pm1\bmod d}\log r$, Ramaré and Rumely, Theorems 1 and 2, give

$$
\theta_7(t)\le .335t+2\sqrt t.
$$

Use the two $\psi$ bounds with relative error $.004560$ for $t\ge10^{10}$, and the sharpened bound after Theorem 2 for $7\le d$ in their table below that threshold. Since $v_r(N)\le n/(r-1)$, partial summation for the primes above 40 gives

$$
\frac{W_7}{n}
 \le .36+\frac{41}{40}\bigl(.336+.335(L-3.68)+4/\sqrt{40}\bigr)
 < .35L.
 \tag{5}
$$

Indeed the only smaller primes are 13 and 29, costing at most $.7(4/12+5/28)<.36$. Use $\theta_7(n)/n<.336$, $\log40>3.68$, $L>20.72$. But $\log N\ge n(L-1)$ by integral comparison, so (4)–(5) contradict (3).

This already allows the fixed exponent seven in the two-radicals construction. Adjoining $\zeta_7$ cannot create a seventh root by the norm and Bézout argument there. The assertion so far concerns only global powers. The prime-ideal splitting estimate in that construction still requires its own hypothesis.

## 2. Other odd exponents

If (1) fails then some divisor $d$ of $m$ is a prime at least 7 or one of $9,15,25$. Use $w$ afresh for a positive norm-one element with $w^d=\gamma$ and put $c/b=w+w^{-1}$ as before. Write $h=\varphi(d)$ and

$$
M=b^h w^{-h}\Phi_d(w^2)
$$

with $\Phi_d$ the $d$-th cyclotomic polynomial. This is a positive integer prime to $b$ by the same trace recurrence, since $\Phi_d$ is reciprocal and monic. If $d$ is a prime power, all its coefficients are nonnegative, so $M\ge w^h$. For $d=15$ use

$$
\Phi_{15}(Z)=\frac{(Z^{15}-1)(Z-1)}{(Z^5-1)(Z^3-1)}
$$

and $w=\gamma^{1/15}>2$ to get $M>w^h/2$. Thus

$$
\log M\ge\frac{h}{2d}\log N-\log 2. \tag{6}
$$

For $r\mid M$ with $r\nmid d$, $w^2$ has exact residue order $d$, using separability of $Z^d-1$. As before $r\equiv\pm1\pmod d$ and $v_r(M)\le v(\gamma-\gamma^{-1})$ since $\Phi_d(Z)$ divides $Z^d-1$.

Each prime dividing $d$ occurs in $M$ with exponent at most one. For prime $d\ge7$ use §1 verbatim. For $d=a^2$ with $a=3,5$, the reduction of $\Phi_{a^2}(Z)=\Phi_a(Z^a)$ at $a$ has only the root 1, so if $a\mid M$ then $v(w^2-1)\ge1/2$. Thus $v(w^{2a}-1)\ge\min(1+1/2,a/2)>1/(a-1)$, and the same binomial argument applied to $\Phi_a(w^{2a})$ gives valuation one. For $d=15$, reduction modulo 3 gives $\Phi_5(Z)^2$, impossible as order 5 cannot divide 2 or 4. Reduction modulo 5 gives $\Phi_3(Z)^4$, so if $5\mid M$ then $w^2$ has order three there. Apply the binomial argument to $\Phi_5(w^6)$ and divide by the local unit $\Phi_5(w^2)$.

It follows that

$$
\log M\le\log d+\tfrac12\log R+W_d.
 \tag{7}
$$

Also $d<n^2$. If $b\ge2$, the reduced denominator of $w^d+w^{-d}$ is $b^d$ by the monic integral trace recurrence, so $2^d\le R-1$ by the formula for $\gamma$. If $b=1$ the integral trace is at least 3 and $w>2$, whereas $\gamma<4\sqrt N$ and $N\le n^n$. In either case

$$
(\log(2d)+\tfrac12\log R)/n<.001. \tag{8}
$$

**Primes $11\le d\le71$ and $d=25$.** Ramaré and Rumely now give $\theta_d(t)\le.21t+2\sqrt t$, since $\varphi(d)\ge10$ and the relative error is at most $.023269$ for $d\le72$. At most two primes $\le40$ are possible, both at least 21, since they must be of the form $2kd\pm1$ with $k\ge1$. Their cost is below $.37$. As in (5) we have $W_d/n<.25L$ using $.211,.21$ in place of $.336,.335$. This contradicts (6)–(8) since $h/(2d)\ge2/5$.

**Primes $d\ge73$.** Up to $\min(n,d^2)$ sum over all integers $kd\pm1$ for $1\le k\le d$. Their contribution to $W_d/n$ is at most

$$
\frac{2L(1+\log d)}{d-2}<.15L.
$$

Above $d^2$ the Brun–Titchmarsh inequality gives $\theta_d(t)\le8t/(d-1)$ by summing both classes and using $\log(t/d)\ge\tfrac12\log t$. Partial summation costs at most $(1+1/d^2)8(1+L)/(d-1)<.12L$ more. Again (6)–(8) contradict this bound.

**The modulus 15.** Here $\theta_{15}(t)\le.256t+2\sqrt t$ by Ramaré and Rumely. Up to 150 the primes are $29,31,59,61,89,149$, costing at most $.7(5/28+5/30+6/58+6/60+7/88+8/148)<.48$. Hence

$$
\frac{W_{15}}n\le.48+\frac{151}{150}(.257+.256(L-5)+4/\sqrt{150})
 < \tfrac4{15}(L-1)-.01.
$$

This contradicts (6)–(8).

## 3. The modulus 9

For $d=9$, (6) requires one third of the factorial, exactly the leading-order capacity of the two allowed classes. We prove

$$
W_9<\tfrac13\log N-.02 n.
 \tag{9}
$$

This contradicts (6)–(8), finishing (1). We give the constants for the convolution argument of the quarter note.

Use the even character $\chi$ modulo 9 with $\chi(2)=\exp(2\pi i/3)=u$. Its values over one period are $1,u,0,u^2,u^2,0,u,1,0$. With $T=\sum_{l\le n}\chi(l)\Lambda(l)\lfloor n/l\rfloor$, character orthogonality over the even characters gives

$$
3W_9\le\log N-v_3(N)\log3+2\Re T.
$$

The inequality retains possible contributions of higher powers from other classes. All character partial sums from 1 have modulus at most 1, and on intervals at most 2. Set

$$
B=\sum_{m\ge1}\frac{\chi(m)}m,\qquad
 C=\sum_{m\ge1}\frac{\chi(m)\log m}m.
$$

Truncating at 53 gives

$$
.589<\Re B_{53}<.590,\quad .099<\Im B_{53}/\sqrt3<.100,
 \quad -.374<\Re C_{53}<-.373,\quad
 -.018<\Im C_{53}/\sqrt3<-.017.
$$

These are finite rational bounds. For each logarithm sum the first ten terms of $2\sum_{j\ge0}t^{2j+1}/(2j+1)$ for $\log 2$ and $\log(m/2^{\lfloor\log_2m\rfloor})$, with $t=(v-1)/(v+1)$ for $\log v$. The error for each series is at most $2(1/3)^{21}/(21(1-1/9))$. By partial summation the tails of $B,C$ have moduli at most $2/53$ and $2\log(53)/53$. Thus $.55<\Re B<.63$, $|\Im B|<.22$, $\Re C<-.22$, $|\Im C|<.19$, giving

$$
\Re(C/B)\le\frac{-.55\cdot.22+.22\cdot.19}{.63^2+.22^2}<-.17.
$$

Put $S(t)=\sum_{l\le t}\chi(l)\Lambda(l)$, $H(y)=y\sum_{m\le y}\chi(m)/m-B\lfloor y\rfloor$. Then $|H|\le3$, its slope between integers has modulus at most one, and its jumps have modulus at most two. We have $|S(t)|\le .01 t$ and $\sum_{l\le t}\Lambda(l)\le2t$ for $t\ge10^7$, by Ramaré and Rumely as in §1 (for the first, $6/\sqrt{10^7}<.01$). Expanding $\log m$ over divisors gives

$$
n\sum_{m\le n}\frac{\chi(m)\log m}m-BT
  =\sum_{l\le n}\chi(l)\Lambda(l)H(n/l).
$$

The part $l\le n/100$ costs $.06 n$. On the rest use partial summation. The two endpoints cost at most $.01 n(2+3/100)$ since $|H(1)|<2$. The continuous variation costs at most $.01n\log100$ and jumps at most $.02n\sum_{j=2}^{100}1/j\le.02n\log100$, including the lower endpoint in this budget. Either one-sided partial sum at a discontinuity obeys the bound. The omitted tail of $C$ costs $2\log n$. In total $|nC-BT|<.22n$, giving $\Re T/n<-.17+.22/.55<.24$. Finally $v_3(N)\log3>.54 n$ follows by summing the floors in Legendre's formula. This proves (9).

## 4. The exponent five at polynomial multipliers

Assume Dirichlet GRH and $R\le n^A$ with $A$ fixed. For $d=5$ the proof of (6)–(7) still works. Here $h/(2d)=2/5$. The primes $r\mid M$, $r\ne5$, must split in an abelian field of degree four. Indeed $w^2$ has order five at them, so they are unramified in $K$ since conjugation is trivial on a ramified residue field. They satisfy $r\equiv1\pmod5$ at split primes, $r\equiv-1\pmod5$ at inert primes. If $K\subset\mathbb Q(\zeta_5)$ only the split case is possible, since complex conjugation fixes $K$. Use $F=\mathbb Q(\zeta_5)$ then. Otherwise use the fixed field $F$ of simultaneous quadratic conjugation and cyclotomic inversion in $K(\zeta_5)$.

The log root discriminant $\rho_F$ is $O_A(L)$ by the discriminant estimate in the two-radicals note. Under Dirichlet GRH the cyclotomic argument of the Dirichlet-gap note gives (7) of the bounded-fields note for this $F$. Put $Y=L^6$, $Z=nL$. For $Y$ sufficiently large, positivity in the smoothed prime sum gives

$$
(1-1/L)^2\sum_{\substack{Y<r\le n\cr r\text{ split completely in }F}}\frac{\log r}r
 \le \int_Y^Z \frac{2S_F(t)}{4 t^2}\thinspace dt
 \le \frac{\log(Z/Y)}{4}
    +O_A\left(\frac{L}{\sqrt Y}+\frac{\log Y}Y\right).
$$

For each $r$ on the left the first-power contribution integrates to $(\log r)/r\thinspace(1-r/Z)^2$. For the second inequality integrate the estimate with main term $t/2$ and error $O_A(L\sqrt t+\log t)$. The smaller primes contribute $O((\log Y)^2)=o(L)$ even summing over integers. Replacing $1/r$ by $1/(r-1)$ costs $O(1)$. Thus (7) restricted to these primes gives $\log M\le(1/4+o(1))\log N$, contrary to (6).

## Inputs

- O. Ramaré and R. Rumely (1996), [Primes in arithmetic progressions](https://doi.org/10.1090/S0025-5718-96-00669-2), *Mathematics of Computation* 65, 397–425, [Theorems 1 and 2](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2) and the following sharpening for $\psi$, p. 398. We use their published estimates including the finite checks behind them, without reproducing the tabulations.
- H. W. Lenstra Jr. and C. Pomerance (2019), [Primality testing with Gaussian periods](https://doi.org/10.4171/JEMS/861), *Journal of the European Mathematical Society* 21, 1229–1269, [§11, Lemma 11.1](https://math.dartmouth.edu/~carlp/aks240817.pdf#page=36), the Brun–Titchmarsh inequality in the form due to Montgomery and Vaughan.
- Section 4 reuses the bounded-fields estimate from L. Grenié and G. Molteni (2016), [Explicit smoothed prime ideals theorems under GRH](https://doi.org/10.1090/mcom3039), *Mathematics of Computation* 85, 1875–1899, [Theorem 1.1](https://arxiv.org/pdf/1312.4465#page=3).
