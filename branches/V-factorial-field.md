# Squares in the factorial field and in group rings

**Precise tests.** [The main proofs](../docs/research/2026-12-12-field-squares.md)
use the [PRO-09 notation](V-regular-and-moment.md).
For $n\ne4$ choose a root $\alpha$ of $G_n$ and write $K=\mathbb Q(\alpha)$,
$\mathcal O$ for its integers, $R=\mathbb Z[\alpha]$. At a Brown index
put $I=(m,\alpha)$ and $S=(I:I)$ in the rational algebra. When using
V5.61 take $Q=(-1)^nG_n(-X)$ and $x=-\alpha$. Write $u_j=\alpha-j$.
The [supplement](../docs/research/2026-12-12-field-supplement.md)
sharpens the numerical thresholds and distinguishes all dyadic cases.
Having square norm does not assert that a principal ideal is a square.

### V5.65 A nonsquare element at every irreducible index

**Plain statement:** For all $n\ge1$ except four, $F_n(Y)$ is irreducible over $\mathbb Q$. In particular $\alpha$ cannot be a square in $K$, even when its norm $n!+1$ is square.

**Proof idea:** A reducible composition would split into the two degree $n$ factors obtained by opposite square-root choices. Each would have absolute value one at both signs of one. For $n\ge9$ put the roots of $G_n$ within a half of their integer nodes. Evaluating a factor opposite its first chosen sign gives absolute value greater than one by the product bound in §1. Norms and V5.64 settle the smaller cases.

### V5.66 Repairing the ideal by changing orders

**Plain statement:** For the general polynomial in V5.61, $I$ becomes invertible over $S=(I:I)$. The conductor $\mathfrak f=(R:S)=(d,x)$ satisfies $I^2=x\mathfrak f$. Thus $[I]^2=[\mathfrak f]$ in the group of invertible ideal classes of $S$.

**Proof idea:** Test which multiples of $g(x)/d$ lie back in $R$ to identify the conductor. In $S$ multiply $I$ by the two elements $g(x)/(dm)$ and $(g(x)-g(0))/(dx)$ to obtain the unit ideal. Factoring $I^2$ then gives the stated equality. Candidates for an integral square root of the conductor can be tested in the finite quotients modulo $\mathfrak f$ and $\mathfrak f^2$. No reducedness assumption is used.

### V5.67 The two odd solutions have different ideal classes

**Plain statement:** At five the ideal $I$ is principal in $R$ and remains principal in $\mathcal O$. At seven its class has exact order two in both orders.

**Proof idea:** Here the derivative gcd is one. At five the identity $\alpha=(\alpha-1)(\alpha^2-7\alpha+11)^2$ gives the generator, leaving a nonsquare unit. At seven real signs and four residue tests prove independence of $-1,u_1,\ldots,u_6,\alpha$ modulo field squares. The unit rank bound shows the units displayed exhaust their possible image. Principality in the maximal order would put $\alpha$ in this image and principality in the smaller order would imply it there too.

### V5.68 The exceptional odd prime at an even index

**Plain statement:** For even $n\ge6$ and odd prime $p$, $G_n$ reduces to a square polynomial only at $p=n+1$, when it does. At that boundary some prime over $p$ has valuation one on $\alpha$, residue degree one and ramification index above $n/2$. Both $G_n,F_n$ are reducible over $\mathbb Q_p$ exactly when this boundary prime is Wilson.

**Proof idea:** Differentiate the relation between the two shifted factorial products and compare leading coefficients. Handle three and divisors of $n$ separately. At $p=n+1$ a finite difference argument forces some coefficient below degree $n/2$ to survive modulo $p^2$. The resulting root valuation forces the claimed prime. It accounts for one factor of $p$ in the norm. A Wilson prime requires another local factor, while otherwise both polynomials are Eisenstein.

### V5.69 Local reducibility at odd primes

**Plain statement:** At every Brown index $F_n$ is reducible over $\mathbb Q_p$ for every odd prime $p$, including ramified primes.

**Proof idea:** A reduction with two distinct irreducible factors lifts by coprimality. Outside V5.68's boundary the only other case for $G_n$ is an odd power of a single irreducible factor with nonzero constant term. Its root has square norm in the finite field, so the two square roots give disjoint Frobenius orbits that lift separately. At the boundary the square norm forces the Wilson case. At four one already has a square polynomial.

### V5.70 The single sign as a group-ring question

**Plain statement:** For $n\ge2$ and integral $t\ge0$, the integral core condition in V5.57 is equivalent to $1+t r_H$ being a virtual character square for some abelian group of order $n$, or a Burnside square for every group of that order.

**Proof idea:** For an abelian group the multiplicities are integers summing to the degree $m$. Orthogonality gives $n\sum a_i^2-m^2=n-1$. The minimum at fixed sum forces remainder one or minus one. Conversely a signed trivial object plus an integral multiple of the regular object suffices. Here the group order is $n$, distinct from the $n!$ in V5.53.

### V5.71 All multiplicities of the symmetric regular object

**Plain statement:** For $n\ge7$, let $P$ be the product of primes $n-3<p\le n$. For integers $t\ge0$, $1+t r_{S_n}$ is a square in either ring exactly if $1+tn!=m^2$ with $m\equiv\pm1\bmod (n!/P)$.

**Proof idea:** Apply the abelian test to disjoint cycles and the subgroup on four letters of order four. A common residue at three fixes the sign away from the last dyadic bit. Restrict to smaller symmetric groups, normalize by the sign character and count permutations of prime-power order to recover that bit. Conversely induce the virtual affine-line differences in §8 for the primes of $P$. The mark calculation verifies their corrections simultaneously.

### V5.72 Counting positive roots of the regular object

**Plain statement:** For any finite group $H$ and integer $t\ge0$, the positive-degree virtual character roots of $1+t r_H$ are genuine. If one exists, all are its distinct twists by $\operatorname{Hom}(H,\lbrace\pm1\rbrace)$. An actual set root exists exactly when $1+t|H|=m^2$ with $m>0$ and $m\equiv1\bmod |H|$.

**Proof idea:** Subtract the multiple of the regular character that removes the identity value. The squared norm is below one, so no integral multiplicity was negative. For two roots their product minus $t r_H$ is a degree-one linear character squaring to one. No value vanishes, so twisting acts freely. For sets the nontrivial marks force a singleton and free orbits, with the trivial group immediate.

### V5.73 A lower bound for primes three modulo four with the opposite sign

**Plain statement:** Set $D=2^{v_2(n!)-1}\prod_{p\le n,\thinspace p\equiv3\bmod4}p^{v_p(n!)}$. Then $\log(D^2/n!)>n/12$ for $n\ge400$ and $>0.202n$ from 10,000. At a Brown index let $B$ contain exactly the full odd powers in $D$ with $m\bmod p$ opposite to the sign of $m\bmod4$. Then $\log B>n/26$ and $>n/10$ in the respective ranges.

**Proof idea:** Use a multinomial with parts near one half, one third and one sixth to prove $\log\operatorname{lcm}(1,\ldots,n)<1.22n$. Transfer this to the signed valuation sum by the weighted estimates in §2. The residual factor $D/B$ divides the neighbor with the larger two-part. Comparing with $2\sqrt{n!}$ gives the two lower bounds.

### V5.74 Every internal sign persists to arbitrary finite precision

**Plain statement:** For $n\ge400$ all choices of signs at odd prime powers in $n$ and its two-part if $4\mid n$ occur for arbitrarily large positive $m$ with $m^2-1=U n!$, $U\equiv1\bmod(n!)^k$, and $\log B>n/4$, for each fixed integer $k\ge1$.

**Proof idea:** Prescribe the opposite sign at every eligible odd prime outside $n$ and bound the mass lost to divisors of $n$. Lift the signs at odd primes by the unit derivative. At two change the square by one further bit at a time. Combine by the Chinese remainder theorem. The multiplier can vary, leaving V5.59 open.

### V5.75 A unit basis in two orders

**Plain statement:** The units $-1,u_1,\ldots,u_{n-1}$ form a basis modulo unit squares in $R$ for $n\ge240$ and in $S$ for Brown $n\ge32000$. In either indicated order $\alpha$ is never a unit times the square of an element of that order.

**Proof idea:** Using $\prod_j u_j=\pm1$ reduce to at most half the factors. Interpolation at separated real roots near the integer nodes bounds the denominator required for any square relation. Section 3 compares this bound with the order index. For $S$ use the derivative gcd bounded by the harmonic numerator and the least-common-multiple estimate. The argument does not assume an index bound for $\mathcal O$.

### V5.76 A direct factor in the ordinary class group

**Plain statement:** For $n\ge240$ let $\rho$ be the ordinary class group two-rank and $\delta$ the dimension lost on mapping unit square classes from $R$ to $\mathcal O$. Then $\rho+\delta\ge\lfloor(n-1)/2\rfloor-2$. If $n\ge400$ and $(\alpha)=J^2$ in $\mathcal O$, then $[J]$ generates a direct factor of order two and the bound increases by one.

**Proof idea:** Products of pairs of shifted units give totally positive classes square modulo four, hence unramified characters. At an ideal square root their values are rational Jacobi symbols. If all relevant signs were positive, multiplicativity would force every small symbol to be one. Quadratic reciprocity would then give $B=1$ against V5.73. A detecting character splits off $[J]$, and one more independent unramified class comes from $\alpha$ times a unit.

### V5.77 The Jacobi test with a derivative defect

**Plain statement:** At a Brown index $n\ge21$, if $[I]$ is a square in $\operatorname{Pic}(S)$ then the Jacobi symbols $(k/d)$ and $(k/m)$ agree for $1\le k\le n$. For $n=7$ or $n\ge10000$, if $\alpha\mathcal O$ is a square ideal, the ordinary class group has two-rank at least two.

**Proof idea:** Invertibility over $S$ preserves norm $dm$ on extending $I$. Artin characters from totally positive unit pairs must vanish on a square class. The small-prime recursion through 21 then forces the equality. For the second assertion one character detects the square root class, directly via $(252/71)$ at seven and by factorial imbalance in the large range. Another unramified class uses $\alpha$ and has no unit representative.

### V5.78 All local factors at two

**Plain statement:** For $n\ge5$ the tables in §§4–5 give every irreducible factor degree, residue degree and ramification index of $G_n,F_n$ over $\mathbb Q_2$. For even $n$ each polynomial is irreducible there exactly at powers of two. For $n\equiv7\bmod8$ each factor of $G_n$ splits into two after substituting $Y^2$.

**Proof idea:** Lift coprime blocks first. Most even-index blocks are Eisenstein over their unramified fields. The cubic residue factor $X^3+X+1$ gives one unramified sextic for $F_n$ at 42 modulo 112 and two unramified cubics at 98 modulo 112. For $n=4s$ with $s$ odd center the product and compute the quadratic discriminant. The odd-index test uses Frobenius modulo four and a trace test modulo eight.

### V5.79 The dyadic part of each polynomial order index

**Plain statement:** For $n\ge5$ the dyadic index of the $G_n$ order is one unless $n=4s$ with $s$ odd, and is always at most $8n+32$. The full table gives both polynomial indices. The bounds in V5.75 still hold after adjoining all integral elements taken into the indicated order by a power of two.

**Proof idea:** Separate the lift into coprime blocks and compare each lattice with its integral closure. In the exceptional case write $d=v_2(s^2-1)$. The index exponent is one of $d+1,d+2,d+4$, and $2^d\le2(s+1)$. The new index cost fits the interpolation bound, checking 244, 252 and 260 separately at the lower end.

### V5.80 Prime certificates for the first 126 powers of two from eight

**Plain statement:** None of the 126 indices $n=2^a$ with $3\le a\le128$ is Brown.

**Computation:** For the supplied offsets $r$ prove $p=2^a+r+1$ prime and $(2^a)!+1$ a nonresidue. Compare a full-order certificate and reflected Wilson tail against bounds on every prime divisor with a literal tail and Jacobi reciprocity. The offsets sum to 54,638 and the largest is 3,538. No higher exponent is included.
