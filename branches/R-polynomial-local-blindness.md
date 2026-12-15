# R1 Polynomial square probes at factorial roots

This branch classifies a specific obstruction to a local approach to Brocard's
equation. Suppose that an integer candidate satisfies

$$
n!\mid m^2-1.
 \tag{1}
$$

For a fixed polynomial $F\in\mathbb Z[X]$, when does (1) already force
$F(m)$ to be a square at every prime at most $n$, including modulo every
power of those primes? The answer depends only on the first nonzero term of
$F$ at each of $1$ and $-1$. It includes a computable sufficient cutoff,
a constructive converse, and an exact cutoff for primitive affine probes.

**Evidence scope.** R1.13–R1.16 are written proofs that passed an independent
AI hostile-referee review; R1.17 records two-method finite computations.
The [review](../docs/reviews/R1-polynomial-local-blindness.md) and
[research record](../docs/research-R1-2026-12-09.md) give the verification scope.
The arguments use no form of abc. The complete statements are not Lean-verified, and
make no claim of novelty. Their local input is the standard square criterion
explained in Keith Conrad's *Hensel's Lemma*, Example 2.9 and Theorem 4.5
([primary source](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf),
literature entry L135). The criteria are restated below with all hypotheses.

The congruence (1) is substantially weaker than $m^2=n!+1$. The constructed
counterexamples in this branch satisfy (1); they are not additional Brown pairs.
Conversely, passing all the local tests below does not imply that $F(m)$ is an
integer square. A proposed square condition must have its necessity for the
original Diophantine problem established separately.

## Definitions and the local input

Throughout, $n$ is a nonnegative integer and $p$ denotes a prime.
Write $v_p(c)$ for the exponent of a prime $p$ in a nonzero integer $c$,
with $v_p(0)=\infty$. We say that an integer $c$ is a **local square at
$p$** if it is a square in $\mathbb Z_p$. Equivalently,

$$
\text{for every }k\ge1\text{ there is an integer }y_k
 \text{ with }y_k^2\equiv c\pmod{p^k}.
 \tag{2}
$$

Zero is a local square. For nonzero $c=p^h w$, where $p\nmid w$, the
criterion is:

- If $p$ is odd, $h$ must be even and $w\bmod p$ must be a nonzero
  square in $\mathbb F_p$.
- If $p=2$, $h$ must be even and $w\equiv1\pmod8$.

The unit assertions are Conrad's Example 2.9 and Theorem 4.5, respectively;
factoring out $p^{2j}$ gives the assertions for arbitrary nonzero integers.
They also prove the equivalence with (2): failure is visible modulo
$p^{h+1}$ for odd valuation or an odd-prime nonsquare unit, and modulo
$2^{h+3}$ for a nonsquare 2-adic unit. A square in $\mathbb Q_p$ whose
value is an integer has a root in $\mathbb Z_p$, by its nonnegative valuation.

For a polynomial $F$, define $\mathcal B_F(n)$ to be the assertion

$$
\forall m\in\mathbb Z,\quad
 m\ge2\ \land\ n!\mid m^2-1
 \quad\Longrightarrow\quad
 \forall\text{ primes }p\le n,\ F(m)\text{ is a local square at }p.
 \tag{3}
$$

The restriction $m\ge2$ removes the trivial integer roots $\pm1$.
The sufficient statements proved below also hold at those two roots.
Call $F$ **eventually locally blind** if $\mathcal B_F(n)$ holds for
every sufficiently large integer $n$. This is a definition of the property
being classified, not a probabilistic assertion.

For a nonzero $F$ and $s\in\lbrace1,-1\rbrace$, there are unique integers
$r_s\ge0$ and polynomials $G_s\in\mathbb Z[X]$ such that

$$
F(X)=(X-s)^{r_s}G_s(X),\qquad c_s:=G_s(s)\ne0.
 \tag{4}
$$

Here $r_s$ is the order of vanishing at $s$; in particular it is zero
when $F(s)\ne0$. Division by the monic polynomial $X-s$ preserves
integer coefficients. The integer $c_s$ is the first nonzero coefficient of
the expansion of $F(s+T)$ in powers of $T$, without factorial denominators.

### R1.13 Classification of eventually locally blind polynomial probes

**Plain statement:** A polynomial $F\in\mathbb Z[X]$ is eventually locally
blind exactly when either it is the zero polynomial, or for both
$s\in\lbrace1,-1\rbrace$, the integers in (4) satisfy

$$
r_s\text{ is even},\qquad c_s\text{ is a positive integer square}.
 \tag{5}
$$

For polynomials with $F(1)F(-1)\ne0$, this says simply that both
$F(1)$ and $F(-1)$ are positive integer squares. Endpoint zeros cannot
be ignored: their multiplicities and the first nonzero coefficients matter.

**Proof idea:** A root of (1) is close to one of $1,-1$ at every relevant
prime. An even vanishing order contributes a square factor; a positive square
leading coefficient remains in the same local square class in a sufficiently
small neighborhood. R1.14 supplies one cutoff uniformly for all primes
$p\le n$. If either condition fails, R1.15 supplies a fixed prime and
counterexamples for every $n$ at least that prime. Those two results prove
the equivalence. For $F=0$, every value is zero, so the assertion is immediate.

**The zero-order test alone is insufficient.** The polynomials
$(X-1)^2$ and $X-1$ both vanish at 1, but the first is an integer square
at every integer and the second fails (5). Thus a test that merely declares
zero to be a square at each endpoint would give a false classification.

**Equivalent constructive normal form.** The nonzero polynomials in this
class are exactly

$$
F(X)=(X-1)^{2r}(X+1)^{2t}
 \bigl(L(X)^2+(X^2-1)Q(X)\bigr),
 \tag{5a}
$$

where $r,t\ge0$, $Q\in\mathbb Z[X]$, and

$$
L(X)=\frac{u+v}{2}+\frac{u-v}{2}X
 \quad\text{for positive integers }u,v\text{ of the same parity}.
 \tag{5b}
$$

In particular $L(1)=u\ne0$ and $L(-1)=v\ne0$. These nonvanishing
conditions are part of the statement.

To prove the form, strip both even endpoint factors from $F$, obtaining
$H\in\mathbb Z[X]$ with $H(1)H(-1)\ne0$. The leading coefficients
in (4) are $2^{2t}H(1)$ and $2^{2r}H(-1)$. Condition (5) therefore
makes both $H(1)$ and $H(-1)$ positive integer squares, say
$u^2,v^2$. The roots have the same parity because
$H(1)\equiv H(-1)\pmod2$. Thus (5b) is an integer polynomial.
The polynomial $H-L^2$ vanishes at both endpoints, so division by the
monic factors $X-1$ and $X+1$ gives
$H-L^2=(X^2-1)Q$ for an integer polynomial $Q$. Conversely (5a)
has exactly the indicated even endpoint orders and positive-square leading
coefficients, so it satisfies (5).

This representation gives a distinction between tests modulo $n!$ and
tests modulo arbitrary powers of its prime divisors. Write
$E(X)=(X-1)^r(X+1)^t$. Then (5a) implies

$$
n!\mid m^2-1
 \quad\Longrightarrow\quad
 F(m)\equiv\bigl(E(m)L(m)\bigr)^2\pmod{n!}
 \tag{5c}
$$

for every $n$, without a cutoff. The eventual assertion adds all higher
powers of primes at most $n$, including powers that do not divide $n!$.
The converse to this finite-modulus observation alone would be false:
$F=X^2-1$ always gives zero modulo $n!$ under (1), but its odd
endpoint orders fail the all-powers classification.

### R1.14 An effective sufficient cutoff

**Plain statement:** Suppose that the nonzero polynomial $F$ satisfies (5),
and write $c_s=a_s^2$ with $a_s\ge1$. For each prime set

$$
t_p=\max\lbrace v_p(a_1),v_p(a_{-1})\rbrace.
 \tag{6}
$$

Let $n\ge2$ satisfy the following finite list of conditions:

$$
\begin{split}
 v_2(n!)&\ge 2t_2+4,\\
 v_p(n!)&\ge 2t_p+1
 \quad\text{for every odd prime }p\mid a_1a_{-1}.
 \end{split}
 \tag{7}
$$

Then $\mathcal B_F(n)$ holds. More strongly, the sufficient conclusion
holds for **every integer** $m$ satisfying $n!\mid m^2-1$, including
negative integers and the trivial roots $m=\pm1$. Consequently the smallest $n\ge2$
satisfying (7) is an effective eventual cutoff. It can be computed from

$$
v_p(n!)=\sum_{j\ge1}\left\lfloor\frac{n}{p^j}\right\rfloor.
 \tag{8}
$$

An explicit, less economical upper bound for a sufficient cutoff is

$$
\max\left(
 4t_2+8,\quad
 \max_{\substack{p\mid a_1a_{-1}\cr p\text{ odd}}}p(2t_p+1)
 \right),
 \tag{9}
$$

where an empty inner maximum contributes nothing. Only finitely many primes
occur in (7) or (9). Conditions at primes dividing $a_1a_{-1}$ that are
larger than the initially considered $n$ are included to make the cutoff
valid for the whole subsequent tail. These are sufficient bounds, not claims
of optimality for an arbitrary polynomial.

**Proof idea:** Polynomial evaluation preserves congruences. At an odd prime,
(1) places $m$ within $p^{v_p(n!)}$ of one endpoint. At 2 it places
$m$ within $2^{v_2(n!)-1}$ of one endpoint. The margins in (7) ensure
that the first nonzero coefficient stays a local square after evaluating
$G_s$ at $m$.

**Full proof.** First record two elementary facts.

1. For $G\in\mathbb Z[X]$ and integers $m,s$,
   $m-s\mid G(m)-G(s)$. This follows term by term from
   $m-s\mid m^j-s^j$.
2. If $A=a^2\ne0$, $t=v_p(a)$, and $B\in\mathbb Z$, then
   $B$ is a local square at an odd prime $p$ whenever
   $v_p(B-A)\ge2t+1$. Indeed, after dividing by $p^{2t}$, its unit
   is congruent modulo $p$ to the square unit $(a/p^t)^2$.
   At $p=2$, the corresponding sufficient condition is
   $v_2(B-A)\ge2t+3$, because the quotient is then congruent to an
   odd square modulo 8. The local criteria stated above apply.

Take any integer $m\notin\lbrace-1,1\rbrace$ satisfying (1), and an odd prime $p\le n$. Put
$e=v_p(n!)\ge1$. Since $p^e\mid(m-1)(m+1)$ and an odd prime
cannot divide both factors, there is an $s\in\lbrace1,-1\rbrace$ with

$$
v_p(m-s)\ge e.
 \tag{10}
$$

If $p\mid a_1a_{-1}$, (7) implies
$e\ge2t_p+1\ge2v_p(a_s)+1$. Otherwise $v_p(a_s)=0$, and
$e\ge1$ gives the same inequality. By fact 1,

$$
v_p(G_s(m)-a_s^2)\ge v_p(m-s)\ge2v_p(a_s)+1.
 \tag{11}
$$

Fact 2 shows that $G_s(m)$ is a local square. Since $r_s$ is even,
$(m-s)^{r_s}$ is an integer square, so (4) shows that $F(m)$ is a
local square too.

For $p=2$, put $e=v_2(n!)$. By (7), $e\ge4$, and (1)
forces $m$ to be odd. Of the two even numbers $m-1,m+1$, exactly one
has 2-adic valuation 1. Their valuations add to at least $e$. Therefore
one sign $s$ satisfies

$$
v_2(m-s)\ge e-1\ge2t_2+3\ge2v_2(a_s)+3.
 \tag{12}
$$

Facts 1 and 2 now show that $G_s(m)$, and hence $F(m)$, is a square
in $\mathbb Z_2$. This proves (3). If $m=s$ is one of the excluded
trivial roots, its value is either zero or the positive square $c_s$, so
the sufficient conclusion extends to those roots as asserted.

The valuations in (8) are nondecreasing and unbounded in $n$ for each
fixed prime. Thus (7) defines a computable finite cutoff. For (9), use only
$v_p(n!)\ge\lfloor n/p\rfloor$. This finishes the proof.

### R1.15 Constructive failure whenever an endpoint condition fails

**Plain statement:** Let $F\ne0$. If (5) fails at either endpoint, there
is a fixed prime $p$, depending only on that endpoint's data, such that
for every integer $n\ge p$ there are arbitrarily large positive integers
$m\ge2$ satisfying (1) for which $F(m)$ is not a local square at
$p$. The obstruction is detected by a finite power of $p$.

**Proof idea:** Approach the bad endpoint through the explicit integers
$m=s+n!p^{k-v_p(n!)}$. Their distance from the endpoint has valuation
exactly $k$. Once $k$ is large, the valuation and unit class of the
remaining polynomial factor are fixed. An odd vanishing order lets one
choose an odd total valuation. An even order preserves any nonsquare class
of the leading coefficient.

**Full proof.** Fix a bad endpoint $s$, and abbreviate the quantities in
(4) by $r,G,c$. For a prime $p$, an integer $n\ge p$, and
$k\ge e:=v_p(n!)$, put

$$
m_k=s+n!p^{k-e}.
 \tag{13}
$$

Then $m_k-s$ is divisible by $n!$, so
$n!\mid m_k^2-s^2=m_k^2-1$. Also

$$
v_p(m_k-s)=k,
 \qquad
 v_p(G(m_k)-c)\ge k.
 \tag{14}
$$

For all sufficiently large $k$, these integers are at least 2 and tend
to infinity. Let $h=v_p(c)$. Whenever $k>h$, (14) implies
$v_p(G(m_k))=h$, and hence

$$
v_p(F(m_k))=rk+h.
 \tag{15}
$$

If $r$ is odd, choose $p=2$. There are arbitrarily large
$k\ge\max(e,h+1,2)$ with $k+h$ odd. Equation (15) then gives an
odd valuation, so $F(m_k)$ is not a square in $\mathbb Q_2$, and
therefore not in $\mathbb Z_2$. Its nonzero residue modulo
$2^{rk+h+1}$ is already a nonsquare. This applies whether or not $c$
is a square.

It remains to consider even $r$ with $c$ not a positive integer
square. If any prime $p$ occurs to an odd exponent in $|c|$, fix
that prime. For every $k\ge\max(e,h+1,2)$, (15) is odd. The same
valuation obstruction works modulo $p^{rk+h+1}$.

Finally, if every prime exponent in $|c|$ is even, the assumed failure
means $c=-a^2$ for a positive integer $a$. Take $p=2$ and
$h=2v_2(a)$. For $k\ge\max(e,h+3,2)$, (14) gives

$$
\frac{G(m_k)}{2^h}
 \equiv -\left(\frac a{2^{h/2}}\right)^2
 \equiv7\pmod8.
 \tag{16}
$$

The even power $(m_k-s)^r$ multiplies this by a square, so the unit of
$F(m_k)$, after removing its even power of 2, is still 7 modulo 8.
This is a nonsquare modulo $2^{rk+h+3}$. These cases exhaust all ways
in which (5) can fail, and prove the assertion for every $n\ge p$.

This converse does not assert that actual solutions of Brocard's equation
exist at those indices. The integers (13) are congruence candidates with a
generally large cofactor $(m_k^2-1)/n!$.

### R1.16 Affine classification, exact thresholds, and families of probes

**Plain statement:** The following consequences hold.

1. A nonconstant affine polynomial $F(X)=AX+B$ is eventually locally
   blind if and only if there are distinct positive integers $u,v$ of
   the same parity such that

   $$A=\frac{u^2-v^2}{2},\qquad B=\frac{u^2+v^2}{2}. \tag{17}$$

   If $\gcd(A,B)=1$, these parameters are necessarily odd and coprime;
   conversely odd coprime parameters give $\gcd(A,B)=1$.
2. For the primitive case of (17), at every $n\ge2$,

   $$\mathcal B_F(n) \quad\Longleftrightarrow\quad v_p(n!)>2v_p(uv) \quad\text{for every odd }p\mid uv\text{ with }p\le n. \tag{18}$$

   In particular the exact least eventual cutoff is

   $$N_F=\max_{p\mid uv} \min\lbrace n\ge2:v_p(n!)\ge2v_p(uv)+1\rbrace. \tag{19}$$

   The primes in (19) are odd. For a constant square, an empty maximum can
   instead be taken to be 2.
3. For any fixed finite family of eventually locally blind polynomials,
   one cutoff makes all their values local squares simultaneously. They
   are then squares modulo every positive integer whose prime divisors
   are all at most $n$, with no bound on the exponents in that modulus.
4. For integer polynomials $A_0,B_0$ with $B_0\ne0$, the same
   eventual classification for the rational probe $A_0(m)/B_0(m)$, at
   the integers where it is defined, is obtained by applying R1.13 to
   $A_0B_0$. Here local square means square in $\mathbb Q_p$, since
   the rational value need not be integral.
5. If $H\in\mathbb Z[X]$ has odd-square values at both endpoints,
   then $H(m)\equiv1\pmod8$ for every odd integer $m$. In particular,
   every polynomial $H(X)=1+(X^2-1)Q(X)$, $Q\in\mathbb Z[X]$,
   passes all the local-square tests at primes $p\le n$ for every
   $n\ge2$ and every integer $m$ satisfying (1), without an initial
   exceptional range.

**Proof idea:** For an affine polynomial the endpoint conditions are exactly
$A+B=u^2$, $B-A=v^2$, with neither zero. Primitivity removes the
2-adic difficulty and makes the slope a unit at every odd prime dividing
an endpoint root, so the cutoff at each such prime is sharp. Finite
families use the maximum of their cutoffs and the Chinese remainder
theorem. A rational probe is a square precisely when its numerator times
its denominator is a square, because their ratio differs by the square
of the denominator.

**Proof of the affine parameterization.** A nonconstant affine polynomial
has only simple roots. A zero at either endpoint would violate (5).
Thus R1.13 says that $A+B=u^2>0$ and $B-A=v^2>0$; solving gives
(17). Integrality is equivalent to equal parity of $u,v$, and
nonconstancy to $u\ne v$. If both parameters were even, both $A$
and $B$ would be even. For odd parameters, any common prime divisor
of $A,B$ divides $u^2,v^2$; conversely a common divisor of $u,v$
contributes its square to both $A,B$. After removing that divisor,
the reduced $B$ is odd, so the possible remaining factor 2 cannot
occur. This proves the asserted characterization of primitivity.

**Proof of the exact criterion.** Assume now that $u,v$ are odd and
coprime. Then $A\equiv0\pmod4$. At $n\ge2$, (1) makes $m$
odd, and

$$
F(m)=u^2+A(m-1)\equiv1\pmod8.
 \tag{20}
$$

Thus the 2-adic condition always holds. Let $p\le n$ be odd. When
$p\nmid uv$, closeness to one endpoint modulo $p$ shows that
$F(m)$ reduces to a nonzero square, so the local criterion applies.
When $p\mid uv$, exactly one of $u,v$ is divisible by $p$.
Write its corresponding endpoint as $s$, its root as $w$, and
$t=v_p(w)=v_p(uv)>0$. Formula (17) and coprimality show that
$p\nmid A$. If $e=v_p(n!)\ge2t+1$, the argument of R1.14
works near $s$; near the other endpoint the value is a unit square.
This proves the forward sufficient part of (18).

For necessity suppose $1\le e\le2t$. Set $U=n!/p^e$, so that
$p\nmid AU$. Choose an integer $z$ satisfying

$$
AUz\equiv
 \frac{p^{2t+1}-w^2}{p^e}
 \pmod{p^{2t+2-e}}.
 \tag{21}
$$

The right side is an integer, and $AU$ is invertible modulo the
displayed prime power, so a solution exists. Take $z$ arbitrarily
large in that residue class and put $m=s+n!z$. Then $m\ge2$,
$n!\mid m^2-1$, and by linearity

$$
F(m)=w^2+An!z\equiv p^{2t+1}\pmod{p^{2t+2}}.
 \tag{22}
$$

Its valuation is exactly $2t+1$, which is odd. Hence the universal
property fails. This proves (18).

For (19), the individual valuation thresholds are nondecreasing in $n$.
After their maximum, every relevant prime satisfies (18). If $N_F$
is attained at $p$, then $N_F>p$, because the required valuation is
at least 3 whereas $v_p(p!)=1$. Therefore $p\le N_F-1$, and
(18) fails at $N_F-1$. This proves that no smaller eventual cutoff
works. Before all the exceptional primes have appeared, the property
can hold and later fail; (18) retains the condition $p\le n$ for
that reason.

**The original four-factor probe and a sharp boundary.** For
$F(X)=4X+5$, the endpoint roots are $u=3,v=1$. The only
exceptional odd prime is 3, and (18) requires $v_3(n!)\ge3$ once
3 is present. Since $v_3(8!)=2$ and $v_3(9!)=4$, its exact
eventual cutoff is

$$
N_{4X+5}=9.
 \tag{23}
$$

This supplies a written proof of the local statement underlying R1.9
and G20, including all powers of each prime. Sharpness has the small
explicit certificate

$$
n=8,\quad m=40321=8!+1,\quad
 F(m)=161289=9\cdot17921\equiv18\pmod{27}.
 \tag{24}
$$

Here $8!\mid m^2-1$, but $17921\equiv2\pmod3$, so
$F(m)$ is not a square modulo 27. The same $m$ is not a
solution of $m^2=8!+1$.

**A subclass with no initial exceptional range.** For any integer polynomial
$H$, division by the monic polynomial $X^2-1$ gives
$H(X)=aX+b+(X^2-1)Q(X)$, with $a,b\in\mathbb Z$. If both
$H(1)$ and $H(-1)$ are odd squares, then
$a+b\equiv b-a\equiv1\pmod8$. Hence $a\equiv0\pmod4$.
For every odd integer $m$,

$$
H(m)\equiv am+b=H(1)+a(m-1)\equiv1\pmod8,
 \tag{24a}
$$

because $m^2-1$ is divisible by 8 and $m-1$ is even. This proves
the 2-adic assertion without any factorial-valuation threshold. For the
particular family $H(X)=1+(X^2-1)Q(X)$, condition (1) also gives
$H(m)\equiv1\pmod p$ at every odd prime $p\le n$. When $n\ge2$,
(1) makes $m$ odd, so (24a) handles 2. The local square criteria then
give square roots modulo every power of each prime $p\le n$ immediately.

**Proof for finite families and arbitrary supported moduli.** For a fixed
family $F_1,\ldots,F_j$, use the maximum of their sufficient cutoffs
from R1.14, ignoring zero polynomials. For $n$ above that maximum,
each value has a square root modulo $p^k$ for every $p\le n$
and every $k\ge1$. If $q=\prod p^{k_p}$ has no prime factor
larger than $n$, the Chinese remainder theorem combines those roots
to a root modulo $q$, separately for each polynomial. Thus all the
individual square tests pass together. This statement does not impose
any additional relation between the selected roots of different probes.

**Proof for rational probes.** At every integer $m$ with $B_0(m)\ne0$,

$$
\frac{A_0(m)}{B_0(m)}
 =\frac{A_0(m)B_0(m)}{B_0(m)^2}.
 \tag{25}
$$

Multiplication by a nonzero square preserves the square class in each
$\mathbb Q_p$. Sufficiency follows from R1.13 for $A_0B_0$.
For necessity, the arbitrarily large counterexamples from R1.15 avoid
the finitely many integer zeros of the nonzero polynomial $B_0$,
and (25) transfers their nonsquare class. No claim that the rational
value is an integer is needed.

### R1.17 Independent finite checks of the classification and cutoffs

**Plain statement:** Two exact implementations agree on the following finite
domains. The polynomial grid consists of every
$F(X)=\sum_{i=0}^4 c_iX^i$ with each $c_i\in\lbrace-3,-2,\ldots,3\rbrace$;
leading zero coefficients are allowed. All counts include every grid
element exactly once.

| Domain or check | Result |
| --- | ---: |
| Polynomials in the grid | 16,807 |
| Nonzero polynomials satisfying the endpoint criterion | 505 |
| Zero polynomial | 1 |
| Rejected polynomials with verified integer counterexamples | 16,301 |
| Residue checks for the accepted nonzero polynomials | 236,462 |
| Primitive affine probes with odd coprime $1\le v<u\le21$ | 47 |
| Affine residue classes checked by each implementation | 5,836,520 |

For each accepted nonzero polynomial the programs compute the sufficient
cutoff in R1.14. These cutoffs are 6 for 252 polynomials, 8 for 152, and
9 for 101. At that cutoff they enumerate the classes satisfying
$m^2\equiv1\pmod{\gcd(n!,p^k)}$, test $F(m)$ modulo $p^k$,
and compare complete record hashes. The configured pairs $(p,k)$ are
$(2,8),(3,6),(5,4),(7,3),(11,2),(13,2)$; only pairs with $p\le n$
are used. Thus 11 and 13 contribute no checks in this particular grid,
whose largest cutoff is 9. These are truncated local congruences, not
a finite enumeration of all integers satisfying (1).

Each rejected polynomial receives an actual integer witness $m>1$,
at $n=\max(9,p)$, where the obstructing prime $p$ is chosen from
the bad endpoint's data. Both programs verify $n!\mid m^2-1$ and
the nonsquare valuation or unit at $p$. This verifies a finite set
of witnesses; R1.15 is the proof that infinitely many witnesses exist
at every required index.

For every affine probe the programs check every $2\le n\le N$,
where $N$ is its R1.14 sufficient cutoff, at every prime $p\le n$.
The precision is $2\max(v_p(u),v_p(v))+2$ for odd $p$, and
$2\max(v_2(u),v_2(v))+3$ at 2. All counted residue classes are
evaluated, including after a failure has been found. At some indices
the truncated dyadic root classes form a superset of the reductions
of full factorial-admissible roots; the primitive affine probes pass
on this larger set as well.

The computed last failure plus one agrees with (19) for all 47 probes.
The distinct sharp eventual cutoffs are
$9,12,15,21,33,39,51,57$. Some illustrative rows are:

| $u,v$ | Probe | Sharp eventual cutoff |
| --- | --- | ---: |
| $3,1$ | $4X+5$ | 9 |
| $5,1$ | $12X+13$ | 15 |
| $7,1$ | $24X+25$ | 21 |
| $9,1$ | $40X+41$ | 12 |
| $15,1$ | $112X+113$ | 15 |
| $19,1$ | $180X+181$ | 57 |

For $4X+5$, the single-index property holds at $n=2$, fails
at $n=3,\ldots,8$, and holds from $n=9$ onward by R1.16.
The certificate separately verifies (24).

**Proof idea:** This is a computation claim, not a substitute for the
universal proofs. The generating script uses synthetic division at the
endpoints, Legendre's formula, Horner evaluation and valuation/unit
square tests. The independent verifier imports none of its mathematical
code: it uses binomial Taylor coefficients, direct division of the
integer factorial, power-sum evaluation, and explicit square-residue
sets. Its affine replay enumerates local residue classes without using
the generator's affine-ball criterion. The converse witnesses are also
checked by separate arithmetic.

The [deterministic certificate](../docs/certificates/r1-polynomial-local-blindness.json)
contains parameters, record hashes, all 47 affine rows and their failure
indices. Its SHA-256 is
`7f19dda23c7f50064eb5b5729dbf5542c67e980a626dbf950275a52cf73e7cdb`.
The full record streams are reproducible from the two scripts; large
intermediate streams are not stored in the repository.

```sh
uv run --frozen python scripts/unit_shift/polynomial_probe_scan.py \
  --output docs/certificates/r1-polynomial-local-blindness.json
uv run --frozen python scripts/unit_shift/polynomial_probe_verify.py \
  docs/certificates/r1-polynomial-local-blindness.json
```

## Scope, limitations, and next questions

The classification gives a complete answer to the universal property (3).
It explains why a fixed polynomial family with the endpoint data (5)
cannot add exclusions by increasing the powers of primes already below
$n$. The limitation persists for arbitrary products of those prime
powers and for rational probes as in (25).

Several stronger statements would be incorrect:

- It does not prove that a candidate is a genuine Brocard solution. Exact
  equality fixes the cofactor in (1), which the local property does not do.
- It does not say that $F(m)$ is an integer square. Primes greater than
  $n$, the sign in the real numbers, and the exact integer value remain
  available obstructions.
- The cutoff is uniform for each fixed polynomial or fixed finite family.
  A family depending on $n$, with endpoint coefficients or multiplicities
  growing with $n$, requires new bounds; one cannot silently reuse a
  fixed-family cutoff.
- The family conclusion concerns separate square predicates. Systems
  constraining relations between their square roots are additional
  conditions and are not classified here.
- A probe outside (5) distinguishes some congruence candidates. R1.15
  does not imply that it distinguishes any actual solution of Brocard's
  equation, or that the probe's being square is a necessary condition
  for such a solution.

The endpoint test and exact primitive-affine cutoff are now implemented as
certificate-producing diagnostics; R1.17 records the two independent
computations and their finite ranges. A remaining question is to investigate
probes whose coefficients depend on $n$, with a proved bound on how their
required factorial valuations grow. Neither the implemented diagnostics nor
that proposed extension supplies an unrestricted exclusion of further Brown
pairs.

## Reproduction and verification record

The endpoint criterion, valuation inequalities, and affine cutoff use only
exact integer operations. R1.17 records the executed computational ranges,
two independent methods, outputs, and hashes.
The complete classification is supported by the written proof above;
finite computations can check implementations and boundary examples but
cannot replace its quantifiers over all $n,m,p,k$.

A separate auxiliary Lean source may verify elementary polynomial or
congruence identities. Unless the complete statements above are compiled
and their axioms audited, none of R1.13–R1.16 is to be marked `formalized`.

## Continuation

See [index-dependent probes](R-index-dependent-probes.md) for R1.18–R1.22: general affine thresholds, the sharp height boundary, finite precision for square-free probes, and coupled systems. New written deductions await independent review.
