# Can two factorials close together both be one below a square?

**PRO-11. Conditional separation via two radical extensions.** This result assumes the generalized Riemann hypothesis (GRH) for specified Dedekind zeta functions. The assumption is unproved. The argument does not invoke abc, an announced proof or a conjecture on the distribution of factorials. All logarithms are natural. This is AI research for the Brocard project.

## 1. Statement

Let $n\ge10^9$ be an integer. Write $L=\log n$ and $U=\sqrt n/(12L)$. Suppose $R$ is an integer satisfying

$$
n+1\le R,\qquad \log R\le 1.00001 U.
$$

**Theorem.** Under the GRH assumption below, the equations

$$
x^2=1+n!,\qquad y^2=1+R n!
 \tag{1}
$$

have no simultaneous positive integer solution. In particular any two Brown indices $n,n+h$ with $h>0$ satisfy

$$
\boxed{h>\frac{\sqrt n}{12(\log n)^2}}\qquad(n\ge10^9).
 \tag{2}
$$

Indeed if $h$ were at most this bound, then $R=(n+1)\cdots(n+h)$ would have $\log R\le h(L+h/n)\le 1.00001 U$. The right side in (2) increases for $L>4$ and exceeds 6 at $10^9$. With the published search [P2.1](../../ai/P2.1.md), this classifies all pairs at distances 1 through 6 under the stated hypothesis. They are $(4,5),(5,7),(4,7)$. A start below the search boundary is one of $4,5,7$, so its endpoint at these distances is at most 13. This use of the published search does not require the reported search to $10^{15}$. We have not repeated either search.

For a putative solution with nonsquare $R$, put $K=\mathbb Q(\sqrt R)$ and

$$
\alpha=y+x\sqrt R,\qquad
 u_+=\sqrt R+1,\quad u_-=\sqrt R-1,\qquad
 \gamma_\pm=\alpha/u_\pm .
$$

For odd primes $\ell\le 2L$ form $F=K(\zeta_\ell)$ with $\zeta_\ell$ a primitive $\ell$-th root of unity, and $E_\pm=F(\gamma_\pm^{1/\ell})$. We assume that every nontrivial zero of the Dedekind zeta functions of $F,E_+,E_-$ has real part $1/2$. Only the fields for one prime in §2 will be used. The assumption can be made uniformly for all these choices or simply for all number fields. Dirichlet GRH alone is not the stated hypothesis.

The idea is to count prime ideals that split completely in either of two extensions of $F$. The factorial forces all but a small exceptional set to do so up to norm $n$. An important point is to count in each extension separately. The compositum could cost degree $\ell^2$ over $F$. The large size of $x$ and $y$ does not enter the discriminant estimate.

## 2. Selecting one prime exponent

For $n\ge10^9$ we have $L>20.72$, $U>127$ and $n!\ge 2^{n-1}>R$. If $R=s^2$ then $(sx)^2-y^2=s^2-1$ lies strictly between 0 and $2sx-1$, impossible. Now take $R$ nonsquare.

The three elements $\alpha,u_+,u_-$ have the same norm $1-R$. Consequently the $\gamma_\pm$ have norm one and

$$
1<\gamma_\pm\le 3\sqrt{2n!},\qquad \log\gamma_\pm<0.501\thinspace nL .
$$

Indeed $y,x>1$, $\alpha\le2\sqrt{2Rn!}$ and $\sqrt R/(\sqrt R-1)<3/2$. At least one of $\gamma_+,\gamma_-$ has a nonzero finite valuation. Their quotient $u_+/u_-$ has nonintegral trace $2+4/(R-1)$.

For either $\gamma$ let $J_\gamma$ be the product of those odd primes $\ell\le2L$ for which $\gamma$ is an $\ell$-th power in $K^\times$. If some finite valuation is nonzero, a negative one exists by norm one. The denominator ideal divides $(u_\pm)$, and each prime exponent in it is a multiple of $J_\gamma$. Thus $J_\gamma\le\log(R-1)/\log 2$. Otherwise $\gamma$ and all its roots in $K$ are units. Write $\gamma$ as a positive power of the least unit $\xi>1$. Units positive in this embedding are cyclic by discreteness of their logarithms (bounded logarithm gives bounded integral trace and norm $\pm1$). The trace also gives $\xi\ge(1+\sqrt5)/2$, hence $\log\xi>0.48$. Every relevant $\ell$ divides the exponent, giving $J_\gamma<0.501\thinspace nL/0.48$. This looser bound holds in both cases. Hence

$$
J_{\gamma_+} J_{\gamma_-}
 < \frac{1.00001 U}{\log 2}\frac{0.501\thinspace nL}{0.48}<0.13\thinspace n^{3/2}.
 \tag{3}
$$

The product of all odd primes up to $2L$ is greater than $n^{3/2}/2$. In fact $\theta(v)=\sum_{p\le v}\log p>3v/4$ for $v\ge41$. From $101$ onward use Rosser and Schoenfeld, Theorem 10, with $c=0.84$. For $41\le v<101$ a short integer certificate, on each interval before the next prime $q$, is

$$
\left(\prod_{p<q}p\right)^4\thinspace1000^{3q}>2719^{3q},
 \quad q\in\lbrace43,47,53,59,61,67,71,73,79,83,89,97,101\rbrace.
$$

These inequalities are direct multiplications, and $e<2.719$ by its exponential series. Choose an odd prime $\ell\le 2L$ dividing neither factor on the left of (3). Neither $\gamma$ can become an $\ell$-th power in $F$, since $[F:K]$ divides $\ell-1$ and taking the relative norm followed by Bézout's identity would give such a power already in $K$. Thus both $E_\pm/F$ have degree $\ell$. Indeed they are splitting fields of $T^\ell-\gamma_\pm$ over $F$ and their nontrivial Galois groups inject into the $\ell$-th roots of unity. The two extensions are allowed to coincide.

## 3. The ramification cost of both extensions

Let $d_M=[M:\mathbb Q]$ and $r_M=\log|\Delta_M|/d_M$, the logarithm of the root discriminant of a number field $M$. Write $m=d_F\le2(\ell-1)$. The cyclotomic polynomial of prime index gives $r_{\mathbb Q(\zeta_\ell)}\le \log\ell$ (its discriminant has absolute value $\ell^{\ell-2}$ by differentiation). Adjoining $\sqrt R$ costs at most $\tfrac12\log(4R)$ by the discriminant of the quadratic polynomial, with no cost if it is already present. Thus

$$
r_F\le \tfrac12\log R+\log 2+\log\ell .
$$

Here is a local discriminant calculation to avoid using the size of the numerators. For a prime ideal $\mathfrak q$ of $F$, take the integer-normalized valuation $v$ and a local uniformizer $\varpi$. If $\beta^\ell=\gamma$ generates $E/F$ and $c=v(\gamma)$, the $\ell$ elements

$$
\beta^i/\varpi^{\lfloor ic/\ell\rfloor},\qquad 0\le i<\ell
$$

are integral over the local ring by taking $\ell$-th powers. They are a basis over the field. The discriminant of their lattice bounds the relative discriminant exponent from above, even if $c<0$. By the discriminant of $T^\ell-\gamma$ and the squared change of basis determinant the bound is

$$
\ell v(\ell)+(\ell-1)c-2\sum_{i=0}^{\ell-1}\lfloor ic/\ell\rfloor
 =\ell v(\ell)+(\ell-1)\mathbf 1_{\ell\nmid c}.
$$

For the two extensions together the number of nonzero indicators at $\mathfrak q$ is at most $v(R-1)$. Indeed $b_\pm=v(u_\pm)\ge0$ have sum $v(R-1)$, and $0\le a=v(\alpha)\le v(R-1)$ by $\alpha\bar\alpha=1-R$ where the bar denotes quadratic conjugation. Each indicator is bounded by $|a-b_\pm|$, and their absolute differences sum to at most $v(R-1)$ by convexity on that interval. Taking norms and using the discriminant tower formula gives

$$
r_{E_+}+r_{E_-}\le 2r_F+2\log\ell+\log(R-1).
$$

It follows that

$$
r_F+r_{E_+}+r_{E_-}\le \tfrac52\log R+3\log2+5\log(2L)
 <2.67\thinspace U .
 \tag{4}
$$

For the last inequality, $\log2/U<0.006$, $\log(2L)/U<0.030$ at $n=10^9$ and these ratios decrease, as is seen by differentiating in $L$.

## 4. The factorial forces too much splitting

For every prime ideal $\mathfrak q$ of $F$ of norm at most $n$, away from $\ell(R-1)$, the underlying rational prime is at most $n$. By (1), $x$ and $y$ reduce to signs. If the signs agree then $\gamma_+$ reduces to a sign. If they differ, $\gamma_-$ does. This also covers characteristic two by choosing equal signs. Both denominators are units at the primes under consideration. Since $\ell$ is odd, either sign is an $\ell$-th power. All $\ell$-th roots of unity are present and distinct modulo $\mathfrak q$. Simple-root lifting then gives complete splitting in at least one of the two extensions.

Use the weight

$$
S_M=\sum_{N\mathfrak p^a\le n,\ a\ge1}
 (\log N\mathfrak p)(1-N\mathfrak p^a/n)
 =\psi_M^{(1)}(n)/n,
$$

where $\mathfrak p$ runs over prime ideals of $M$. Every power of a completely splitting prime of $F$ contributes $\ell$ times as much upstairs. Each rational prime excluded from the argument costs at most $m L$ in $S_F$, by summing powers at each prime above it. Hence, unconditionally,

$$
S_F\le (S_{E_+}+S_{E_-})/\ell
       +m L\log(\ell(R-1))/\log2 .
 \tag{5}
$$

Now use Grenié and Molteni, Theorem 1.1, under the stated GRH. For each of these three fields their bound implies

$$
\left| S_M-\frac n2\right|/\sqrt n
 \le 0.538\thinspace d_M r_M +5.388+d_M (L+9)/\sqrt n .
 \tag{6}
$$

Indeed their coefficient of $\log|\Delta_M|$ after division by $n^{3/2}$ is $0.5375+1.0155/\sqrt n+1/n^{3/2}<0.538$. Dropping negative terms leaves $5.3879$ and at most $d_M(L+9)/\sqrt n$ in the remaining terms, since $8.3419+4/n<9$.

By (4)–(6),

$$
\frac{1-2/\ell}{2}\sqrt n
 \le m\left(0.538\cdot2.67 U+
       \frac{3(L+9)}{\sqrt n}+
       \frac{L\log(\ell(R-1))}{\sqrt n\log2}\right)
       +5.388(1+2/\ell)
 < 1.44\thinspace m U+9 .
$$

Here $3(L+9)/\sqrt n<0.003$, and the last term inside parentheses is $<(1.00001+0.030)/(12\log2)<0.125$. Divide by $2(\ell-1)U$ and use $U>127$, $m\le 2(\ell-1)$. The result requires

$$
\frac{3L(\ell-2)}{\ell(\ell-1)}
 < 1.44+\frac{9}{4\cdot127}<1.458 .
$$

But $(\ell-2)/(\ell(\ell-1))$ decreases for real $\ell\ge4$, taking the same value at 3 and 4. The left side is at least $\frac32(1-1/(2L-1))>1.462$. This contradiction proves the theorem.

## 5. What a counterexample would mean

Even without GRH the construction gives two explicit cyclic extensions satisfying (5), with the upper bound (4) on their total logarithmic root discriminants. A solution in this range would violate (6) for at least one field. An unconditional replacement of (6) for these specific triples would be sufficient. One need not assume any form of independence between splitting conditions.

This conclusion concerns **pairs**. It does not imply a bound on the number of isolated solutions strong enough to improve the project's unconditional cubic logarithm estimate, much less finiteness. For one index there is no second small factor $R$ in hand. Substituting a quadratic field of discriminant comparable to the squarefree part of $n!$ in this argument loses the required bound (4).

## References

- B. C. Berndt and W. F. Galway (2000), [On the Brocard–Ramanujan Diophantine equation](https://doi.org/10.1023/A:1009873805276) $n!+1=m^2$, *Ramanujan Journal* 4, 41–42, p. 41, paragraph containing (2). The bound through $10^9$ is their computation.
- J. B. Rosser and L. Schoenfeld (1962), [Approximate formulas for some functions of prime numbers](https://doi.org/10.1215/ijm/1255631807), *Illinois Journal of Mathematics* 6, 64–94, Theorem 10, p. 71.
- L. Grenié and G. Molteni (2016), [Explicit smoothed prime ideals theorems under GRH](https://doi.org/10.1090/mcom3039), *Mathematics of Computation* 85, 1875–1899, [Theorem 1.1, first estimate, and the definition of the weight](https://arxiv.org/pdf/1312.4465#page=3). Only the stated conditional inequality is used.
