# Independent AI referee review: Wilson transport, sparsity and midpoint

On 2026-12-10 the ChatGPT subagent assigned to branch overlap and literature
reviewed proofs by other contributors. This review covers the
[general theory, §§1–7](U-wilson-tails.md), [the self-reflecting prime](U-midpoint.md),
the bounded-radius certificate and the [paired characters](U-paired-characters.md).
It does not certify a
Lean build, the general search programs, or priority in the literature.
The reviewer wrote the separate joint residue spacing argument and
does not review that argument here.

## Exact transport and local decisions

**Verdict: pass on the written proof.**

* The complement of the first $n$ factors of $(p-1)!$ really is the
  displayed product of $k=p-1-n$ factors, including the empty product.
  Each lies in $[1,p-1]$. Thus $D=TF_n$ and $TD=T^2F_n$. The first
  equality preserves valuation; the second preserves squarehood, since
  $T$ is invertible modulo every $p^r$. In a commutative ring the inverse
  map on roots multiplies by the inverse unit. A squarehood test on $D$
  alone would be unwarranted.
* If $v<r$, a congruent square must have exactly valuation $v$ and hence
  $v$ even. After stripping $p^v$ the required character is that of
  $Tu$, because $T^{-1}$ and $T$ differ by a square. Nonzero roots lift
  by the indicated linear correction. If $v\ge r$, zero is a root. Thus
  $v+1$ is exactly the first rejecting exponent in each rejecting case,
  including $v=0$. The case $p\mid F$, $p^2\nmid F$ rules out a
  square $F$ by valuation parity.
* At primes dividing $n!$, the odd-prime lift starts with the root one.
  At two, $n\ge4$ guarantees divisibility of $n!$ by eight. In the stated
  bit correction the quadratic error vanishes since $2s-2\ge s+1$ for
  $s\ge3$; oddness of the root toggles the next bit. CRT concerns existence,
  without imposing a root height. Completeness for the positive integer
  $F_n$ follows from unique factorization and the odd-valuation obstruction.
* The localized expansion is finite; every denominator is invertible.
  The convention $E_j=0$ beyond degree $k$ covers $k=0,1$. At a singular
  row $T\equiv A_k\equiv1\pmod p$. The carry $(A_k-1)/p$ uses the
  integer $A_k$ before reduction. For odd $k$ it has the negative sign
  of $-(k!+1)/p$; for even $k$ the test instead involves $k!-1$.
  The reflected example at $71$ checks the distinction between single
  and double divisibility.

## Offset barriers and counting

**Verdict: pass on the written proof, with the stated quantifiers.**

* For $k>0$ the integer $A_k-1$ is nonzero, even at $k=1,2$ where its
  absolute values are two and one. Comparing its magnitude to
  $p=n+k+1$ gives both parity bounds. Stirling's estimate at
  $k\sim c\log n/\log\log n$ gives $\log(k!)\sim c\log n$ for
  fixed $c>0$, so comparison on either side of $c=1$ establishes the
  threshold asymptotic. The simpler bound for $n\ge16$ uses natural logs.
* Equation (9) bounds even the number of singular incidences $(n,k)$
  with positive offset, since for each $k$ the product of distinct primes
  in those incidences divides $|A_k-1|$ and each prime fixes $n$.
  Counting only indices cannot increase the bound. Substitution gives
  the asserted $O(\log X\log\log X)$ off-axis bound for logarithmic
  windows and $o(X)$ for $H=o(\sqrt X)$. The Wilson axis has to be
  added separately. These are sufficient scales, not converse thresholds.
* For fixed $H$, the indicated size condition on $X$ removes all positive
  singular offsets. The prime $p=n+1$ then accounts for every gain and
  is necessarily the earliest possible witness prime. The integer
  interval endpoints give exactly $\pi(2X+1)-\pi(X)$. At depth two
  the exceptions are precisely Wilson primes; at all depths they require
  odd $v_p(W_p)$ and a square leading unit.
* For a whole-window change, a different prime $p+d$ may already reject.
  Bounding the correction by all prime pairs is valid regardless of
  character correlations. For each fixed $d$ and finite $Y$, CRT removes
  one of the $q-1$ reduced classes at each odd $q\le Y$ not dividing $d$.
  The progression theorem applies with fixed modulus as $X$ tends to
  infinity. Only then is $Y$ sent to infinity. Divergence of the prime
  reciprocal sum forces the product to zero. The resulting estimate is
  additive and for fixed $H$. The stronger asymptotic for the gains uses
  the separately stated hypothesis on Wilson-prime scarcity. Neither
  abc nor the announced hypotheses enter these arguments.

## Midpoint criterion

**Verdict: pass on the written proof.**

* For $p\equiv1\pmod4$, Euler's criterion using $(1+i)^2=2i$ yields
  the printed character, including its dependence on the sign when
  $p\equiv5\pmod8$. For $p\equiv3\pmod4$ the two possible signs lead
  to a unit congruent to two or a singular row. A positive sign excludes
  at depth one precisely in the class $3\pmod8$.
* The complementary odd numerators in $E$ give the exact factor
  $P=2^{p-1}E$. The first-order expansion yields $H_n=-2q_p(2)$ modulo
  $p$. The inverse-square sum over the half interval vanishes because
  doubling it gives the full sum of squares modulo $p$, and $p\ge5$.
  Consequently $E^2\equiv P\pmod{p^3}$ and cancellation of the unit
  $E$ gives the stated Morley congruence.
* For odd $n$, $(p-1)!=-x^2P$ gives $P(1-x)F\equiv pB_p\pmod{p^3}$.
  The coefficient is congruent to two only at sign $-1$. The proof
  divides only there; the positive sign at $31$ shows why this matters.
  At negative sign the cases give valuation one, valuation two with
  leading residue $(B_p/p)/2$, or divisibility by $p^3$ without a
  conclusion on the next digit. This establishes the stated equivalence
  **through depth two** for the class $3\pmod8$ and the extra necessary
  character test at depth three.
* The congruence $W_p+2q_p(2)\equiv0\pmod p$ for the unsigned
  half-factorial condition has [prior documentation by Dobson](https://math.stackexchange.com/a/2359369).
  This does not itself settle the sign or the squareclass of $F$.

## Arithmetic controls

The reviewer independently evaluated exact integer factorials and quotients,
harmonic sums by modular inverses, valuations by repeated division and unit
characters by Euler's criterion. The rows in §6 at $5,11,23,71,719$ agree;
the reflected first digits at $23,71,719$ are respectively $5,2,200$.
For the Wilson rows at $5,13,563$, all valuations are two and the units
are $1,4,290$. In particular $290\cdot563^2=91921010$ and
$290^{281}\equiv-1\pmod{563}$. The strict square bounds at $12!+1$
also check. The five midpoint examples at $11,19,31,47,59$ give
$B_p\bmod p^2=22,179,837,1786,2580$, respectively. At $47$ the leading
unit is $19$, a nonsquare.

The finite-check paragraph matches the
[recorded midpoint data](../data/u-midpoint-1000000.json) for the stated
range, the counts $19652$ and $19668$, and the three quotient rows.
This comparison is a consistency check, not another exhaustive run.
The proofs do not bound the location of a rejecting prime for every index
or resolve the Brocard–Ramanujan conjecture.

## U1.17. All primes at radii one through 26

**The proof and the finite certificate pass.** I inspected and ran the
[default checker](../../scripts/modular/reflected_radius.py) on the
[recorded certificate](../data/u-reflected-radius.json). I also verified
the same certificate independently by the steps below.

For distinct odd indices $a=h-r$, $b=h+r$ with $h=(p-1)/2$, oddness of
$a$ gives $(-1)^{h+1}=(-1)^r$. If both successors vanish modulo $p^2$,
then $a!$ and $b!$ are each $-1$ modulo $p^2$. Hence $b!/a!$ is one
modulo $p^2$. Pairing its factors around $p/2$ as in
[the central product](U-central-reflection.md) gives

$$
p^2\mid L_r^2-(-4)^r,\qquad L_r=(2r-1)!!.
$$

The integer on the right is odd and nonzero. Its complete prime
factorization therefore bounds the candidates for every prime at this
radius. The checker proves primality recursively starting with two.
At each claimed prime $m$, the displayed factorization of $m-1$ consists
of previously proved primes. The power tests on the witness $g$ imply that
its multiplicative order modulo $m$ is exactly $m-1$. This forces
$\varphi(m)\ge m-1$ and hence primality.

For the independent check I started with the prime factors used by the
26 rows and recursively verified their order certificates down to two.
I checked $g^{m-1}\equiv1\pmod m$ and
$\gcd(g^{(m-1)/q}-1,m)=1$ for every prime divisor $q$ of $m-1$.
All 309 odd-prime certificates passed. I recomputed
$L_r=\binom{2r}{r}r!/2^r$ and divided out the listed prime factors one
at a time, checking exact divisibility and final quotient one in every
row. Direct factorial evaluation gave the following complete list of
repeated prime factors and endpoint residues.

| $r$ | $p$ | Multiplicity | $a$ | $b$ | $(a!+1)\bmod p$ | $(b!+1)\bmod p$ |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 17 | 2 | 5 | 11 | 2 | 2 |
| 4 | 11 | 2 | 1 | 9 | 2 | 2 |

Neither candidate even supplies an initial divisibility by $p$. This
excludes simultaneous double divisibility for every prime and
$1\le r\le26$. It also excludes simultaneous integer squares in this
range **if the pair is singular**, since a square divisible by $p$ is
divisible by $p^2$ and the two odd indices share singularity. It leaves
nonsingular pairs, the midpoint and larger radii outside the conclusion.

## U1.18. Quadratic characters of reflected pairs

**The arguments for both parities pass.** For $p>2r+1$ the indices are
positive and every factor of $L$ is a unit. For odd $a$ the product of
$x=a!$ and $y=b!$ is one modulo $p$. Hence $1+x=x(1+y)$. If neither
successor vanishes, the product of the two characters is $\chi(x)$.

For odd $r$ and $p\equiv1\pmod4$, the central product gives
$(xL/2^r)^2=-1$ in the field. Either square root of $-1$ has character
$(-1)^{(p-1)/4}=\chi(2)$. Thus $\chi(x)=\chi(L)$. If either successor
vanishes, then $x=y=-1$ and $\chi(L)=1$. This separately handles the case
in which dividing the two successor residues would be invalid. Therefore
$\chi(L)=-1$ forces exactly one nonsquare residue. For $r\ge3$ Bertrand's
postulate supplies a prime in $(r,2r)$ with exponent one in $L$. This
makes the squarefree part nontrivial. Varying the residue at that prime
while keeping all other components fixed splits the reduced classes into
two equal parts by reciprocity and CRT. The fixed-modulus prime number
theorem gives relative density $1/2$ within $p\equiv1\pmod4$. At $r=1$
there is no split.

I recomputed the four rejecting classes at $r=3$ as $13,29,37,41$ modulo
60. At $p=29$ the successor residues are $12,9$ with characters $-1,1$.
At $p=17$ they are $2,2$, both squares. The strict integer square bounds
at $11!+1$ also check.

For even $r$ and $p\equiv3\pmod4$, removing the finitely many prime
divisors of $L^2-4^r$ rules out singularity by the central product.
The possible values $x=\pm2^r/L$ now have opposite characters.
For simultaneous square residues, $\chi(x)=1$ selects
$x=\chi(L)2^r/L$. With $r\ge4$ the difference $A=L-2^r$ is positive
and congruent to two modulo three. Hence the pattern
$(\chi(L),\chi(A))=(-1,1)$ makes $1+x=A/L$ a nonsquare. With $r=2$
the sum $A=L+4=7$ and the pattern $(1,-1)$ give the same exclusion.
In both arguments $L,A$ are positive odd coprime nonsquares. Each
squarefree part therefore supplies an independent nontrivial character
on a distinct set of odd prime factors. Reciprocity at $p\equiv3\pmod4$
only changes fixed signs. CRT and the prime number theorem in fixed
progressions give relative density $1/4$ for each stated pattern within
that class. Removing a fixed finite set of primes does not affect the
limits.

These are densities for specified tests at fixed radius. They give no
uniform estimate as the radius grows, no count of actual simultaneous
solutions and no exclusion of a prescribed single index.
