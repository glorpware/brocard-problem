# A two-character obstruction for a pair of Brown roots

**PRO-11. Unconditional.** We specialize the pair to distance three. The two-character estimate also applies when the factorial quotient is polynomially bounded. Throughout, the roots and indices in the application are positive integers.

## A prime estimate

Write $F=n!$, $L=\log n$, $e_r=v_r(F)$, and $P^+(d)$ for the largest prime divisor. Fix $A>0$ and $0<\epsilon<2$. There are $c,\eta>0$ such that, for every sufficiently large $n$ and **every squarefree** $1<d\le n^A$ meeting either

$$
d\le n^{2-\epsilon}\qquad\text{or}\qquad P^+(d)\le n^{1/2+\eta},
$$

we have

$$
\sum_{\substack{r\le n,\ r\equiv1\pmod4\cr e_r\ \mathrm{odd},\ (d/r)=-1}}
 \frac{\log r}r\ge cL. \tag{1}
$$

Sums over $r$ in this note are over primes. The restriction to $1\bmod 4$ is essential for the application. We first establish the fixed-character parity input.

**Parity in the two odd classes.** In every fixed band $n^a<r\le n^b$ with $0<a<b<1$, the $\log r/r$ weight of either class modulo four and either parity of $e_r$ is $((b-a)/4+o(1))L$. The unconditioned weights of the two classes follow from Mertens' estimate and $\sum_{r\le x}\chi_{-4}(r)\log r/r=O(1)$. For the latter, expand $\log m$ as the sum of the von Mangoldt function over divisors in $\sum_{m\le x}\chi_{-4}(m)\log m/m=O(1)$. Use $\sum_{j\le y}\chi_{-4}(j)/j=\pi/4+O(1/y)$, $\sum_{j\le x}\Lambda(j)\ll x$ and absolute convergence of the prime-power tail. The same expansion of $\log(\lfloor x\rfloor!)$ gives the ordinary Mertens estimate. The Chebyshev bound follows by bounding primes in $(m,2m]$ by $\binom{2m}m\le4^m$ in product and summing dyadically.

For the parity refinement discard arbitrarily short fixed neighborhoods of reciprocal integers on the $\log r/L$ axis. Their total weight costs arbitrarily little by Mertens' estimate. On each remaining closed subband let $J=\lfloor L/\log r\rfloor$ be fixed. For any fixed nonzero integer tuple $(h_1,\ldots,h_J)$ the phase $f(z)=\sum_j h_j n/(2z^j)$ gives

$$
\sum_{r\in I}\omega(r)\log r\thinspace\exp(2\pi i f(r))=o(P)
$$

uniformly on intervals $I\subset(P,2P]$ in the subband, for $\omega=1,\chi_{-4}$. Here are details of this variant of the digit argument in the project.

If $j_0$ is the first nonzero index, put $T=n/P^{j_0}$. It lies between a positive fixed power of $n$ and $n$. On an interval $x\asymp U$, for $v\asymp P/U$ each positive order derivative $k$ of $f(vx)$ has constant sign and magnitude $\asymp_k T U^{-k}$ for all sufficiently large $n$. The leading term dominates by a factor $\gg_k P$. For $v\ne w$ in the same dyadic box the difference $f(vx)-f(wx)$ has the same bounds with $T$ replaced by $T|v-w|/v$, by the mean value theorem applied to $v^{-j}$. The bounds hold after restriction to one class modulo four by replacing $x$ with $4z+c$.

These derivative bounds give cancellation by a fixed power of $n$ on every subinterval whenever $U$ and the derivative parameter $T'$ are both between fixed positive powers of $n$ and $O(n)$. To see this, take fixed $\rho>0$ small and $k$ large so that $U^{2\rho}\le T'\le U^{(k-1)/2}$ and $\rho<1/2$. Apply the translation and Cauchy–Schwarz inequality (11) in the A5.10 dilation proof with periodic factor one, $k-1$ times with

$$
H=\lfloor U(U^\rho/T')^{1/(k-1)}\rfloor.
$$

Here $U^{1/2}\ll H\ll U$ and every shifted sum is restricted to the intersection where all the arguments stay in the original interval. Shifts below $HU^{-\rho/(2k)}$ cost a power saving by their proportion. Otherwise integration of the $k$-th derivative gives a monotone derivative of constant sign for the final phase, of magnitude between $\gg U^{-1+\rho/2}$ and $\ll U^{-1+\rho}$, using the next derivative for monotonicity. The first-derivative estimate proved just after (6) in the A5.9 argument gives $O(U^{1-\rho/2})$. The fixed number of square roots preserves a power saving.

Use the Vaughan identity in the A5.9 proof, with its cutoff $D=P^{1/4}$. In the two short convolutions $v\le P^{1/2}$, so the preceding estimate applies in $x$ by splitting modulo four. Partial summation removes $\log x$ and the outer harmonic sum costs powers of $L$. In a long dyadic box $UV\asymp P$, $U,V\gg P^{1/4}$, absorb $\omega$ into the coefficients and use Cauchy–Schwarz in $x$, exactly as there. Pairs $|v-w|\le V n^{-\tau}$ cost a power saving by their proportion for a fixed sufficiently small $\tau>0$. On all other pairs the difference estimate applies with $T'\gg Tn^{-\tau}$. Divisor bounds $n^{o(1)}$, the $O(L^2)$ boxes and removing prime powers leave the asserted $o(P)$. This proves the estimate for every fixed tuple. Approximate the product of the square waves $(-1)^{\lfloor2u_j\rfloor}$ on the torus, with $u_j=n/(2r^j)$, by continuous functions away from arbitrarily small neighborhoods of their jumps. The unsigned estimate bounds the weight of the neighborhoods by continuous majorants and trigonometric approximation, with $\sum_{r\le2P}\log r\ll P$ for the constant term. Since the product has integral zero, the twisted and untwisted parity sums are $o(P)$. Partial summation on the dyadic pieces gives the stated band weights.

**Two characters.** Let $\chi_1,\chi_2$ be the primitive quadratic characters of $d,-d$. Their conductors are at most $4d$ and for odd $r$ their sum is $2(d/r)$ on $r\equiv1\pmod4$ and zero otherwise. For fixed small $\kappa,\sigma>0$ both have partial sums $O(Yn^{-\sigma})$ for $n^{1/2-\kappa}\le Y\le4n$. For the first range of $d$ use Burgess exactly as in A5.9, with $\kappa<\epsilon/8$, so the length exceeds the fourth root of the conductor by a power. For the other range use A5.10 at $m=\lceil\max(\sqrt n,Y)\rceil$ with exponent $2A+5$. Choose $\eta$ less than half its smoothness increment and $\kappa$ less than half its length saving. Then $m^{1-\gamma}\le Y\le4m$, $4d\le m^{2A+5}$ and all conductor primes are $\le m^{1+\eta(2A+5)}$. Both characters are nonprincipal since $d>1$ is squarefree.

Consequently $a=\chi_1\ast\chi_2$ has $\sum_{j\le X}a(j)\ll X n^{-\sigma/2}$ for $n^{1-\kappa}\le X\le4n$. Indeed the hyperbola split at $\sqrt X$ has two harmonic sums with inner lengths at least $\sqrt X$ and a single overlap product of the partial sums at $\sqrt X$.

The support proof of A5.8 applies to this product with the following explicit changes. Use prime mass $(\chi_1(r)+\chi_2(r))\log r/(rL)$, whose subsequential limits have bounded densities by Mertens. Replace $L(s,\chi)$ by $L(s,\chi_1)L(s,\chi_2)$ throughout its §2. At $s_0=1+1/L$ this product is $\gg L^{-2}$ from the two Euler products. The prime-power terms still tend to zero by absolute domination, and the bound (4) there still holds with a doubled constant in the logarithm. The vanishing test before (5) follows from the preceding hyperbola estimate by partial summation for tests compactly supported inside $(1-\kappa,1)$. Formula (5) and its positivity proof are unchanged with the new limiting density $g$. They use only nonnegativity on $(0,1)$, bounded density (the expectation bound for jumps below $r$ becomes $2r$, so halve $r$), and positive mass on an interior subinterval of $(1-\kappa,1)$. Thus $g\ge0$ on $(0,1)$ forces $g=0$ on $(1-\kappa,1)$, almost everywhere.

If (1) fails along a sequence with mass $o(L)$, the parity result forces $g\ge0$ on every fixed band in $(0,1)$, since the odd half of the $1\bmod4$ class contributes twice its weight and the other half contributes at worst minus twice. The primes dividing $2d$ cost $o(L)$ on each such band. But A5.9 §3, (6)–(7) applies separately to $\chi_1,\chi_2$ in a sufficiently narrow fixed power band just below 1. Its partial-sum input is available from the bounds above (arbitrary subintervals of $[1,Y]$ follow from Burgess or A5.10 as well). Thus the signed mass is twice its odd-valuation part up to $o(L)$ there, forcing $g=1$ on that band. This contradiction proves (1).

## Application

Put $x^2=F+1$, $y^2=RF+1$ with $x,y>0$, $R=(n+1)(n+2)(n+3)$, $U=(y-x)/2$, $V=(y+x)/2$. For either $Z=U,V$ the squarefree part $d=\operatorname{sf}(Z)$ is 1 or obeys

$$
d>n^{2-\epsilon},\qquad d\le n^A\ \Longrightarrow\ P^+(d)>n^{1/2+\eta(A)}. \tag{2}
$$

Indeed $UV=(R-1)F/4$. For an odd prime $r\le n$ both $x,y$ are signs modulo $r$, so exactly one of $U,V$ is zero and the other is a sign. If $e_r$ is odd and $r\nmid 2d(R-1)$, $r$ cannot divide $Z$ as $v_r(UV)=e_r$. Thus $(d/r)=1$ on $r\equiv1\pmod4$. The primes dividing $2d(R-1)$ have negligible weight for polynomial $d$. Split at $\exp(\sqrt L)$, use Mertens below it and the logarithm of the product above it. This contradicts (1). Take $A\ge2$ in (1) for the first assertion.

Set $a=(x-1)/2$, $b=(y-1)/2$. Distribute the complete prime-power blocks of $F/4=a(a+1)$ by which member of each of $a,a+1$ and $b,b+1$ they divide. This gives

$$
a=AB,\quad a+1=CD,\quad b=pAC,\quad b+1=qBD,\quad pq=R.
$$

The positive integers $A,B,C,D$ are pairwise coprime. The four exact identities

$$
k=qD^2-pA^2,\quad \ell=pC^2-qB^2,\quad kC=A+qD,\quad \ell D=pC-B
$$

follow from $CD-AB=qBD-pAC=1$. They give $k\ell=R-1$, so $k,\ell>0$. Also $kB=pA+D$, $\ell A=qB-C$, $U=\ell AD$ and $V=kBC$. Thus the four cells each have logarithm $\frac14\log F+O(L)$, since $AB,CD,AC,BD,AD,BC$ all have logarithm $\frac12\log F+O(L)$.

**If $U$ is square, then $\operatorname{sf}(p\ell)$ obeys both bounds (2) and is never 1 for $n\ge6$.** In fact $B$ has only primes $1\bmod4$ since $U\equiv -1\bmod B$. This also rules out 2 because an even $B$ absorbs all of $2^{v_2(F)-2}$, divisible by four. Thus $B\equiv1\bmod4$. If $p\ell$ were square, so would be $p,\ell$ individually since they divide $R,R-1$. Then $A,D$ are squares by $U=\ell AD$. If $A$ were odd, $CD=1+AB\equiv2\bmod4$ violates divisibility of $ABCD$ by four. Thus $A$ is even, $p$ is even since $b$ is even and $q$ is odd, and $4\mid R$ since $p$ is square. But $kB=pA+D\equiv1\bmod4$ gives $k\equiv1\bmod4$ and then $k\ell\equiv1\bmod4$, contrary to $R-1\equiv3\bmod4$.

Except at primes dividing $2R(R-1)$, every odd $e_r$ prime goes to $B$ or $C$ because $U=\ell AD$ is square. On the $3\bmod4$ class it must go to $C$. Those primes already use $(1/4+o(1))\log F$ of its available log size by the parity result, first taking bands inside $(0,1)$ and then expanding them to the endpoints. Here $e_r=n/r+O(n/r^2+L/\log r)$, so total weight $e_r\log r$ differs from $n\log r/r$ by $O(n)$ summed over all primes, using Chebyshev. Hence apart from $o(L)$ weight of $\log r/r$, the odd $e_r$ primes $1\bmod4$ go to $B$. For $r\mid B$ we have $\ell=pC^2\pmod r$ and so $(p\ell/r)=1$ off the excluded primes. Apply (1).

**If $V$ is square, $\operatorname{sf}(pk)$ is 1 or obeys (2).** In this case $D$ has only primes $1\bmod4$ by $V\equiv-1\bmod D$. Off $2R(R-1)$ all odd $e_r$ primes go to $A$ or $D$. The $3\bmod4$ class fills $A$ to leading order, leaving almost all odd $e_r$ primes $1\bmod4$ in $D$. There $k\equiv-pA^2\pmod r$ implies $(pk/r)=1$ and (1) applies again. No exclusion of $pk$ square is claimed.

The obstruction leaves open large squarefree parts. It gives no numerical onset or complete classification. At the known pair $n=4$, one has $(A,B,C,D,p,q,k,\ell)=(1,2,1,3,35,6,19,11)$ and $(U,V)=(33,38)$.

Inputs include A5.8–10 with the proofs in docs/research/2026-12-11-positive-jumps.md and docs/research/2026-12-11-dilated-difference.md. See D. R. Heath-Brown, *Burgess’s Bounds for Character Sums*, Springer Proc. Math. Stat. 43 (2013), DOI 10.1007/978-1-4614-6642-0_10, https://arxiv.org/pdf/1203.5219v2 §1 (1), and Montgomery and Vaughan, *Multiplicative Number Theory I. Classical Theory* (2006), Cambridge UP, DOI 10.1017/CBO9780511618314, https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/13.0_pp_282_325_Primitive_characters_and_Gauss_sums.pdf#page=16 §9.3 Theorem 9.13. Both statements were opened.

**Extra restriction on the remaining square case.** If $V$ and $pk$ are both square, then $p,k,B,C$ are squares in view of the coprimalities. Every odd prime $r\mid q$ is $1\bmod4$ by $qD^2=pA^2+k$, since $r$ divides neither $p$ nor $k$. Consequently every odd prime $3\bmod4$ occurs to even exponent in $R$. Write $t=n+2$. Each odd prime divides at most one of $t-1,t,t+1$. Thus after removing the powers of two from each, each odd part is $1\bmod4$. If $t$ is even this is impossible at one of the odd neighbors. Otherwise $t\equiv1\pmod4$ and $(t+1)/2\equiv1\pmod4$, giving $t\equiv1\pmod8$. Now $16\mid R$. If $q$ is even then $16\mid q$ and $k=qD^2-pA^2$ cannot be an odd square modulo four. Thus $q$ is odd and $p$ contains the full power of two, necessarily with even exponent. Since $D$ is odd, $k\equiv q\pmod8$ gives $q\equiv1\pmod8$. In particular $n\equiv7\pmod8$, $n+2\equiv0,1,-1\pmod9$ and $R/2^{v_2(R)}\equiv1\pmod8$ with $v_2(R)$ even. This exceptional alternative requires a set of starts of natural density zero. In fact for each prime $r\equiv3\pmod4$, the three distinct roots of $t^3-t$ modulo $r$ each give $r-1$ forbidden residue classes of exact valuation one modulo $r^2$. Multiplying $1-3(r-1)/r^2$ over any finite set of such primes bounds the upper density by CRT. The product tends to zero by the harmonic divergence in that class, which follows from the same weighted Mertens estimate by partial summation.
