# N4 continuation — dyadic power-root reconstruction and signed-core syndromes

Continuation of N4.50–N4.57, starting at commit
e661c5d7a45f4f5f4861faaabddb59fe6e8ce44e. This chapter replaces the residual
cofactor CRT at a lifted core by a dyadic **root** reconstruction, then
isolates the character-only rank and dyadic-sign obstructions to noncanonical
cores. It also extends the complete finite signed-core scan from 3000 to
8000. All deductions are unconditional; abc, GRH and the candidate N4.51
density law are not needed for the dyadic growing-depth results. N4.62 alone
uses N4.51 for a separate, fixed-depth prefix-scale corollary.

Status: N4.58–N4.63 are complete written proof candidates, not independently
hostile-refereed; N4.64–N4.65 are exact dual finite evidence; N4.66 is
Lean-checked scalar lemma. No priority claim or resolution of Brocard's problem.

Throughout $H=n!/4$, $e=v_2(n!)-2$, $B_p=p^{v_p(H)}$, $n\ge4$. For a
level $k$ signed core of N4.32, write $H=ABV$ with $A,B,V$ pairwise
coprime, $A$ odd, $2^e\mid B$, and free product $V=V_k$. The exact gap
is $D-E=s$, $D=Au$, $E=Bv$, $uv=V$ unitary, $s\in\lbrace1,-1\rbrace$.
Since every free odd block has exponent divisible by $d=2^k$, its
positive integer $d$-th root is a full prime power. Thus
$V=W^d$ and unitary splits are in bijection with $u=x^d,v=y^d$,
$xy=W$, $\gcd(x,y)=1$. No squarefree replacement of a full block is made.

### N4.58 Two residue classes of dyadic power roots

Plain statement: Let $k\ge1,e\ge k+2,d=2^k,E=2^e,M=2^{e-k}$.
An odd unit $r$ modulo $E$ has a $d$-th root iff
$r\equiv1\pmod{2^{k+2}}$. In the soluble case its roots are exactly
the two residue classes $z,-z$ modulo $M$, where the unique class
$z\equiv1\pmod4$ is represented in $[1,M)$.
If $r_u r_v\equiv W^d\pmod E$ for odd $W$, one root exists iff
both exist, and a root of $r_v$ modulo $M$ is $Wz^{-1}\pmod M$
when $z$ is a root of $r_u$. All lifts in these classes satisfy
the original power congruence, not just the congruence mod $M$.

Proof idea: For $t\equiv1\pmod4$, $t\ne1$, the factorization
$t^{2^k}-1=(t-1)(t+1)\cdots(t^{2^{k-1}}+1)$ gives
$v_2(t^{2^k}-1)=v_2(t-1)+k$, since each other factor has valuation one.
The identity at $t=1$ is interpreted with infinite valuation. Normalize
the sign of every odd unit to make it 1 mod 4. For two normalized roots,
apply the identity to their quotient modulo $E$ (represented by an odd
integer 1 mod 4). They give equal $d$-th powers iff they agree mod $M$.
This also proves that the power map is well-defined on normalized
classes mod $M$. Its image is contained among the $E/2^{k+2}$ residues
1 mod $2^{k+2}$, by the same valuation identity. The domain has precisely
$M/4=E/2^{k+2}$ classes, so injectivity implies surjectivity. Restoring
the sign gives both classes; they are distinct since $M\ge4$.
The product claim follows by taking a power of $Wz^{-1}$ in the
unit group and from the just-proved characterization of all lifts.

Two independent constructive algorithms:
1. Successively extract $k$ normalized square roots. At current precision
$E'=2^{e-j}$, write the normalized square root as $1+4t$. The equation
becomes $t+2t^2\equiv(r-1)/8\pmod{2^{e-j-3}}$. The derivative
$1+4t$ is odd, so Newton correction lifts a solution modulo $2^b$
to one modulo $2^{2b}$ (cap the precision if necessary). The new
normalized root is modulo $2^{e-j-1}$, and it is 1 mod $2^{k+1-j}$
by the valuation identity. Iterate. At the final precision the unique
normalized class is recovered. If the reduced modulus is 1, take $t=0$.
2. Starting at $z=1$ modulo 4, append the bit $2^j$ for $j=2,\ldots,e-k-1$.
For odd $z$, $j\ge2$,
$(z+2^j)^d-z^d\equiv2^{j+k}\pmod{2^{j+k+1}}$ by the binomial theorem
(or the valuation identity for the ratio). Thus each bit is forced by
the target residue. At $k=1$ one may maintain the exact square using
$(z+2^j)^2=z^2+2^{j+1}z+2^{2j}$.
Both use polynomially many bit operations in $e,k$ and verify the
root by modular exponentiation. No discrete-log oracle is needed.

### N4.59 Four-candidate exact dyadic reconstruction; sharpness and boundary controls

Plain statement: In the setup above, assume $e\ge k+2$ and

$$
M^2>W,\qquad M=2^{e-k}. \tag{59.1}
$$

Equivalently $V<2^{2d(e-k)}$. There are at most four complete
unitary assignments satisfying the signed gap **modulo $2^e$**.
They are recovered exactly by root classes alone, without any odd-prime
CRT modulus or residual subset enumeration. This applies to every
signed core, including the noncanonical ones.

Proof idea: Reduction of $D-E=s$ gives the necessary and sufficient
dyadic congruence $A u\equiv s\pmod E$, i.e.

$$
r_u=sA^{-1}\pmod E,\qquad r_v=sAV\pmod E.
$$

The second follows from $uv=V$ and the product identity, and conversely
either suffices for a unitary split. By N4.58, if no root exists, reject
the whole core. Otherwise compute the two root classes for each orientation.
At least one actual root is at most $\sqrt W<M$ because $xy=W$.
For each of the two representatives $z,M-z$ in the $x$ orientation,
and the two in the $y$ orientation, keep $r$ iff
$r>0,\ r^2\le W,\ r\mid W,\ \gcd(r,W/r)=1$.
Complete the other root by $W/r$, take $d$-th powers and deduplicate
the resulting unitary assignments. Every actual split occurs, and
every returned split satisfies the dyadic congruence by the root/product
identity. The exact gap $Ax^d-By^d=s$ is still a separate test.

Sharpness: for every allowed $e,k$, take abstract
$A=1,B=E,W=M^2-1=(M-1)(M+1)$ and $V=W^d$, $s=+1$.
The two odd factors $M-1,M+1$ are coprime. The four choices
$x=1,M-1,M+1,W$ are unitary and all are $\pm1\bmod M$,
so all four satisfy the dyadic congruence. Condition (59.1) holds
strictly. Thus the bound four cannot generally be lowered.
These are not claimed to be factorials or exact gap-one solutions.

Comparison with N4.38: ordinary dyadic two-way cofactor CRT requires
$E^2>V$, i.e. $W<E^{2/d}$. The root threshold allows $W<(E/d)^2$.
For $d=2,e=4,A=1,B=16,W=35,V=1225$ the root criterion holds and
finds the assignment $(u,v)=(49,25)$; both cofactors exceed 16,
and the ordinary residues $1,9$ miss it. This is an actual failure
of cofactor reconstruction outside its hypothesis, not a contradiction
to N4.38. The root threshold cannot be omitted: with $W=153=9\cdot17$,
$e=4,k=1,A=1,B=16,s=+1$, both actual roots 9 and 17 exceed $M=8$,
satisfy the congruence, and are not represented by the tested small
classes. A strict equality $W=M^2$ cannot occur here (odd versus even).
For $e<k+2$ use another exact method; do not silently apply the lemma.

### N4.60 Uniform closure after a logarithmic-logarithmic lifting depth

Plain statement: For every integer $n\ge256$, at

$$
k=\lfloor\log_2\log_2 n\rfloor,\quad d=2^k,
$$

the hypothesis of N4.59 holds for **every** level $k$ core, regardless
of rank, sign or character distribution. For all $n\ge16$ the alternative
$k=\lceil\log_2\log_2 n\rceil$ suffices. These are uniform growing-depth
results, not extrapolations of the fixed $k$ mass asymptotic.
Hence one may stop N4.32 at that depth and reconstruct all residual
dyadic-congruent assignments with at most four tests per surviving core.
No bound on the number of cores is supplied.

Proof idea: $V\le H=n!/4$ and $e=n-s_2(n)-2$ by Legendre.
Put $m=\lfloor\log_2 n\rfloor$. For $m\ge8$,
$k=\lfloor\log_2 m\rfloor$, $k\le m/2-1$, $2d>\log_2 n$ and
$e-k\ge n-(m+3+k)>0$. The elementary inequality

$$
2^{m-1}\ge(m+1)(3m/2+2)\ge(m+1)(m+3+k)
$$

holds at $m=8$ (128 versus 126) and inducts because the polynomial
on the right grows by a factor less than 2. Thus
$(m+3+k)\log_2 n\le\lfloor n/2\rfloor$. At least $\lfloor n/2\rfloor$
factors of $n!$ are at most $n/2$, so

$$
\log_2 H\le n\log_2 n-\lfloor n/2\rfloor-2
 <2d(e-k).
$$

Here $e-k\ge2$ as well. This implies (59.1) at the floor depth.
For the ceiling depth, $d\ge\log_2 n$; for $n\ge32$, $m\ge5$,
$k\le m-1$ and $2^{m-1}\ge2m+2$ imply $e-k\ge n/2$.
For $16\le n<32$, $k=2$ at 16 and 3 otherwise;
$s_2(n)\le5$ and the explicit $16\le n<20$ binary counts give
$e-k\ge n/2$ there as well (for $20\le n<32$ use $n-10\ge n/2$).
Then $2d(e-k)\ge n\log_2 n>\log_2 H$. This completes both
uniform bounds. The finite code checks their exact integer inequalities
at every applicable index through 8000.

The time bound for a complete lifted decision procedure is
$O^\ast(2^{\sum_{j\le k}q_j})$ with N4.32's nullities (or actual reached
core count), plus polynomial root arithmetic. No uniform small-nullity
result follows. N4.39 already gives polynomial cofactor reconstruction
per first-level core using a different CRT modulus; the new advantage
is dyadic-only reconstruction and an elementary growing-depth guarantee,
not a blanket improvement in runtime. Direct integer square root of
$n!+1$ remains the simpler decision procedure for an individual index.

### N4.61 Half-log-log lifting depth suffices in natural density

Plain statement: Uniformly for integers $d=2^k\ge2$ and $X\ge3$,

$$
\frac1X\sum_{X\le n<2X}\frac{\log V_k(n)}n
       \le\frac{\log X}{d}+O(1). \tag{61.1}
$$

The constant is absolute and $k$ is fixed within this interval but
can grow with $X$. For each fixed $\epsilon>0$, set
$k(n)=\lceil(1/2+\epsilon)\log_2\log_2 n\rceil$.
The number of $n\le X$ for which N4.59 fails at $k(n)$ is

$$
O_\epsilon\big(X((\log X)^{-2\epsilon}
                  +(\log X)^{-1/2-\epsilon})\big). \tag{61.2}
$$

In particular the sufficient depth is roughly half the uniform
log-log depth on a density-one set. This uses only the divisibility
envelope of the valuations, not N4.51, B8.23, any uniform-in-depth
prime distribution, or independence of the characters.

Proof idea: For $p\le X$, split the index interval $[X,2X)$ into
complete length $p$ blocks $n=tp+r$, $0\le r<p$, and at most
two incomplete end blocks. On a complete block,
$v_p(n!)=t+v_p(t!)$. Among an interval of $T$ consecutive $t$,
split into aligned length $p$ blocks of $t$ and at most two partial
blocks. The value $v_p(t!)$ is constant on each aligned block,
because no new multiple of $p$ occurs inside it. Thus the number of
$t$ for which $d\mid t+v_p(t!)$ is at most
$T/d+O(T/p+1)$, by the elementary count of a single residue class
of $t\bmod d$ on each subinterval. This error is independent of $d$.
Returning to $n$, at most $X/d+O(X/p+p)$ indices in $[X,2X)$ satisfy
the divisibility condition at $p$. For $X<p<2X$, the positive
valuation is 1, so that prime is never free. Valuation zero does
not constitute an actual block.

Legendre bounds $v_p(n!)/n\le1/(p-1)$. Therefore averaging the
envelope of the free product yields

$$
\frac1X\sum_{X\le n<2X}\frac{\log V_k(n)}n
\le
\sum_{p\le X}\frac{\log p}{p-1}
 \left(\frac1d+O(1/p+p/X)\right).
$$

The sum of main weights is $\log X+O(1)$, by Mertens'
$\sum_{p\le X}\log p/p=\log X+O(1)$ and a convergent correction.
The first error sum converges absolutely and the second is $O(1)$
by $\theta(X)=O(X)$. For the analytic input see Christian Axler,
*Effective Estimates for Some Functions Defined over Primes*,
Integers 24 (2024), A34, equations (18),(19), printed p.5,
[PDF](https://math.colgate.edu/~integers/y34/y34.pdf#page=5)
(page text and rendered page inspected in this continuation);
the elementary correction is also discussed in R4.7. No explicit
numerical Mertens constant is required. This proves (61.1).

Fix $k=k(X)$ on a dyadic interval; for sufficiently large $X$,
$e-k\ge n/2$. Failure of (59.1) then entails
$\log V_k(n)/n\ge d\log2$. Markov's inequality and (61.1)
give failure fraction $O(\log X/d^2+1/d)$.
For varying $n\in[X,2X)$, $k(n)\ge k(X)$, $V_{k(n)}\le V_{k(X)}$,
and the exponent $2^{k+1}(e-k)$ strictly increases with $k$ as
long as $e-k>2$, so failure at the larger depth is contained in the
fixed-depth exceptional set. All depths here satisfy that range for
large $n$. With the stated $d$ this gives
$O_\epsilon((\log X)^{-2\epsilon}+(\log X)^{-1/2-\epsilon})$.
Sum dyadic intervals above $\sqrt X$ and absorb the $O(\sqrt X)$
small indices to get (61.2). More generally $d/\sqrt{\log X}\to\infty$
with $k=O(\log\log X)$ suffices in density. No concentration at a
constant multiple of $\sqrt{\log X}$ or uniform effective cutoff is
established.

### N4.62 Root CRT prefix tradeoff at a fixed depth

Plain statement: For a fixed $k$, let $m$ be a product of fixed blocks
including $2^e$ ($e\ge k+2$), and put $m'=m/d$. If $(m')^{2d}>V$,
enumeration of root residue classes and two-way reconstruction returns
all unitary splits satisfying $D-E=s\bmod m$. There are at most
$4\prod_{p\mid m,\ p>2}\gcd(d,p-1)$ classes to test across both
orientations. If the N4.51 density law holds, the least prefix cutoff
satisfying this root threshold has logarithmic exponent

$$
\frac{c_k}{2d(1-c_k)}
$$

in natural density, a factor $d$ smaller than N4.52's two-way
cofactor prefix exponent. This is a modulus-size versus branch-count
tradeoff, not a runtime improvement over cofactor CRT.

Proof idea: At an odd prime power $p^a$ in $m$, the $d$-th power
equation on units has either zero roots or exactly $\gcd(d,p-1)$:
the cyclic group mod $p$ gives that count and each root lifts uniquely
since its derivative $d z^{d-1}$ is a unit mod $p$. At the dyadic
block use N4.58's two classes mod $2^{e-k}$. Combining the root
classes by CRT gives the stated count at the effective modulus $m'$.
N4.38 supplies the cofactor target residues at each prime power.
Because $W<(m')^2$, at least one root is its canonical representative,
and a unitary root divisor determines both cofactors; test and
deduplicate as in N4.59. Root enumeration may cost exponentially
many choices in the number of odd prefix primes. For the limiting
exponent use N4.51/N4.52's candidate fixed-block prefix mass
$\alpha(1-c_k)\log H$ and $\log V\sim c_k\log H$ in density.
At fixed $k$, $\log d=o(\log H)$; compare the signs of
$2d\alpha(1-c_k)-c_k$ above and below its zero and use monotonicity.
The formula applies with fixed parameters and inherits the unreviewed
status of N4.51. At depth 1 it gives $1/12$ instead of $1/6$,
but the additional root-class branching need not be advantageous.

### N4.63 Exact character-only kernel and dyadic syndrome of noncanonical cores

Plain statement: Use the N4.25 projected matrix $P$ **before**
the mod-4/mod-8 dyadic rows. Let $O$ be the odd-prime odd-exponent
columns, $c$ the vector of $(-1/p)$ bits on retained rows, $\ell$
the vector of $(2/p)$ bits on the same rows, and
$K=\ker P$, $q_\chi=\dim K$. Restrict the two symbol bits to
columns in $O$ to define $J:\mathbb F_2^O\to\mathbb F_2^2$,

$$
J(x)=(c_O^Tx,\ell_O^Tx),\qquad T=J(K).
$$

For $e\ge3$, the signed nullity is $q=q_\chi-\dim T$.
There are exactly $2^q$ positive cores, of which $2^q-1$ are
noncanonical (not the empty core). For the negative sign:
- if $e$ is even, feasibility is exactly $(1,0)+J(\mathbf1)\in T$;
- if $e$ is odd, first require $\ell\in\operatorname{im}P$;
  choose any $z$ with $Pz=\ell$. Feasibility is then exactly
  $(1,0)+J(\mathbf1+z)\in T$.
Whenever feasible there are exactly $2^q$ negative cores.
These statements count fixed assignments, not subsets of free blocks.
For $e<3$ use only the actually imposed dyadic rows (omit the
second bit at $e=2$, both at $e=1$).

Proof idea: The character-only positive solutions are $K$.
N4.25's row-sum identity is $P\mathbf1=c+(e\bmod2)\ell$.
The negative equation $Px=c$ therefore has solution space
$\mathbf1+K$ for even $e$; for odd $e$ it is inconsistent unless
$Pz=\ell$ is consistent, in which case the space is
$\mathbf1+z+K$. The choice of $z$ only changes the base by a
kernel vector, so the feasibility criterion is independent of it.
All even-exponent blocks are 1 mod 8, including both free and
forced ones. The dyadic sign equation $D\equiv s\pmod8$ is
therefore exactly $J(x)=0$ for the positive sign and $J(x)=(1,0)$
for the negative sign. Each nonempty fiber of $J| _ K$ is a
translate of $K\cap\ker J$, of dimension $q_\chi-\dim T$.
Forced even coordinates are uniquely reconstructed as in N4.25.
The positive zero vector gives the empty fixed assignment.
This establishes all counts without solving two separate signed
affine systems. In particular $q_\chi>2$ would force a nontrivial
positive core after dyadic rows, while $q=0$ alone need not imply
$q_\chi=0$.

For even $e$, the all-ones projected vector reconstructs the
canonical negative fixed assignment (all nonfree odd blocks in $A$,
$B=2^e$): on each forced even row, the full off-diagonal sum is
$T_i$ because the 2-exponent is even, so the negative forced bit is
$T_i+c_i=1$. The canonical negative core passes the available dyadic rows
exactly when $H/2^e\equiv-1\pmod{2^{\min(e,3)}}$. For $e\ge3$ this
is $J(\mathbf1)=(1,0)$, equivalently $H/2^e\equiv7\pmod8$.
For odd $e$, if any retained row has $\ell_i=1$, the all-ones
vector cannot solve $Px=c$; e.g. an odd-exponent prime $5\bmod8$
in $(n/2,n]$ supplies such a row. The PNT in that fixed progression
ensures one for all sufficiently large $n$, so an odd $e$ canonical
negative core is eventually impossible. This does not exclude
noncanonical negative cores when $e$ is odd.

A sufficient structural target, stronger than observed signed nullity
zero, is therefore: $P$ has full column rank and (when $e$ is odd)
$\ell\notin\operatorname{im}P$. At every index satisfying it,
the only possible fixed assignments are the positive empty core and
the canonical negative complement. The latter occurs for even $e$ when
the odd part is $-1$ modulo $2^{\min(e,3)}$. The proof does not assume this rank target holds
eventually or even in density; it makes the two missing linear-algebraic
conditions explicit. A bound on $q$ alone is insufficient.

### N4.64 Full signed-core scan through 8000 and quartic rescue

Plain statement: All 7997 indices $4\le n\le8000$ are audited by two
complete first-level signed-core constructions; all 9022 cores agree.
Only 22 are noncanonical (20 above 7); the last is $n=474$.
Of all 7993 indices $8\le n\le8000$, 7950 admit the first-depth
dyadic root threshold; the other 43 admit it at depth 2. At every
one of those 43 indices the full second-level affine children of
every parent are independently reconstructed; their dyadic root
tests leave only the trivial $D=1$ assignment. Thus the entire
range $8\le n\le8000$ is rejected by signed character lifting plus
dyadic root reconstruction alone, without needing any odd-prime CRT
congruence for the exclusion. Conventional odd-prefix CRT and
integer square-root checks are retained as independent controls.
This is a finite complete all-core scan, unlike N4.56's canonical-only
extension; it does not extend the best known direct numerical search.

Methods: A accumulates factorial exponents by smallest-prime-factor
factorization, updates the projected off-diagonal parity by XOR of
quadratic-residue columns, determines diagonals from this parity and
solves projected equations with forced-coordinate back substitution.
B constructs symbols by Euler powers, independently checks valuations
and diagonals by base $p$ stripped factorial units, uses the full
system with free columns removed and reversed coordinate order.
Both enumerate the exact core sets; compare all masks and ranks.
The original 2997 N4.40 rows agree on nullity, free count, prefix,
core count, candidate count and solutions; all 7997 N4.56 rows agree
on free count and minimal ordinary CRT prefix.
For every first-depth eligible core the dyadic roots are computed by
Newton-Hensel and by independent bit lifting (for empty positive cores
the known roots 1 and W are reduced directly as the independent
method). Conventional dyadic cofactor CRT is additionally checked
where its own threshold holds. Every ordinary-prefix CRT candidate
is checked to be a dyadic survivor when eligible. At early indices
through 50, direct subset enumeration checks the ordinary and applicable
dyadic congruences (252 free assignments). Exact gaps agree with ordinary
prefix reconstruction and independent integer square root of $n!+1$
at every index.

At the 43 ineligible indices above 7, Method A lifts the original
quartic logarithm row and the log-5 mod-16 row, subtracting the first-level
fixed assignment and dividing by 2. Method B computes the actual
complementary-factor quartic characters on the base assignment and
on its one-coordinate flips. Since all active blocks are squares,
off-diagonal multipliers have quartic character $\pm1$; the own
coordinate's flip changes which complement is tested. This constructs
the same binary residual equation independently of quartic logarithms.
The mod-16 row is checked directly by square multipliers 1 or 9.
High columns divisible by 4 and with zero diagonal remain free;
all others are fixed, including low-exponent zero columns as required
by N4.32. Both reversed-order eliminations agree on all child sets
and ranks. All 51 parent cores at these indices yield 44 children
(43 positive, one negative in total); the exact root test leaves 43
trivial assignments and no nontrivial or exact gap assignment. The
first-level root threshold fails at 4–7 too; these small controls
use the ordinary CRT fallback.

| Quantity | Exact result |
| --- | ---: |
| Signed cores, 4–8000 | 9022 |
| Positive / negative | 8007 / 1015 |
| Noncanonical / canonical negative | 22 / 1003 |
| Noncanonical passing simple capacity | 8 (6 above 7) |
| First-level eligible cores | 8964 |
| Eligible despite old dyadic cofactor threshold failing | 5385 |
| Eligible cores with zero size-passing roots | 1014 |
| Eligible cores with unitary survivors | 7950 |
| Nonpower failures / size-passing but no unitary survivor | 0 / 0 |
| First-level ineligible indices above 7 | 43 |
| Second-level rescue parents / children | 51 / 44 |
| Rescue nontrivial survivors | 0 |
| Ordinary-prefix CRT candidates, all indices | 8003 |
| Exact solutions | (4,5), (5,11), (7,71) |

For the 20 eligible noncanonical cores, the rejection mechanism is
always root size, not ordinary divisibility or capacity. In particular
this also resolves the prior exceptional negative core at 1440,
which is canonical negative (not noncanonical under the stricter
definition used here). The previous forbidden-prime witnesses remain
valid; root compression gives a different certificate.

Synthetic checks: 10,436 signed cases (varied odd $A$, $W$,
$3\le e\le10$, $1\le k\le4$ within the required range).
8,340 satisfy the new threshold and agree exactly with direct unitary
root enumeration; 2,096 are outside it and skipped. Among eligible
cases 7,096 are nonpower failures. Survivor counts 0,1,2,3,4 occur
7701,408,187,7,37 times respectively. 4,916 eligible cases lie outside
the old cofactor threshold and 137 are actually missed by its
unguarded use. The sharp four family is checked at 26 parameter pairs,
and the two explicit old-threshold/root-threshold counterexamples
are retained. The synthetic and finite results do not prove the
growing-depth inequalities or asymptotic statements.

Script: scripts/side/n4_dyadic_root_audit.mjs.
[Rebuild the dyadic-root report](../docs/computations/README.md) with `--only dyadic-root`.
The report stores every index row, all rescue parents and the
noncanonical indices, along with summary and synthetic controls.
The initial full scan was executed in V8 in six batches
4–3000, 3001–5000, 5001–6500, 6501–7000, 7001–7500, 7501–8000.
An attempted 6501–8000 batch timed out and is not included.
The final script adds the quartic rescue; all 43 indices were
rerun with it and every common per-index field was reproduced.
Use Node.js 22+ (no npm dependencies); e.g.
~~~sh
node scripts/side/n4_dyadic_root_audit.mjs 4 3000
node scripts/side/n4_dyadic_root_audit.mjs 6501 7000
~~~
The optional third argument is a comma-separated selection of indices.
The Node wrapper was not executed in this session; the same audit
functions were executed in V8. The stored report is an aggregate of
the six batches and the rescue rerun, not a raw single CLI output.

### N4.65 Character-only syndrome audit through 8000

Plain statement: A third construction, using the character-only
kernel and affine right-hand side $\ell$, independently reconstructs
the signed counts at all 7997 indices, agreeing with N4.64 on
signed nullity, positive/negative counts and noncanonical counts.
The maximum character-only nullity is 2. There are exactly 24 indices
of nonzero character-only nullity, the last at 474; 15 have a nonzero
dyadic image $T$. On odd $e$ indices the $\ell$ equation is consistent
at exactly 13 indices, the last at 186. Only 7 of those pass the
dyadic signature, last 148. Hence on **every** index 475–8000,
the two sufficient structural conditions in N4.63 hold, and the
negative core appears exactly in the even $e$, odd-part-7 state,
944 times. Across $4\le n\le8000$, the odd part is $7\pmod8$ at
1,002 even $e$ indices. At $n=7$ one has $e=2$ and $H/2^e=315$,
which is $3\pmod4$. This gives the 1,003rd canonical negative core.

The new script solves $Pz=\ell$ before imposing either dyadic row;
computes the kernel $K$, image $T$ and fibers explicitly; and checks
the row-sum identity on every retained row. It compares with the
two complete signed constructions in N4.64, rather than assuming
that zero signed nullity implies full character-only rank. All
character-only rank-deficiency indices, all nonzero image indices
and all odd $e$ consistent indices are listed in the JSON report.
For early $e<3$, the signature map omits unavailable rows.
The same complete finite results are reproduced for each checked
batch 4–3000, 3001–5500, 5501–7000, 7001–8000.

Script: scripts/side/n4_core_syndrome_audit.mjs.
[Rebuild the core-syndrome report](../docs/computations/README.md) with `--only core-syndrome`.
Finite evidence only: neither full character rank nor affine
inconsistency is proved for any unbounded range of factorial indices.

### N4.66 Auxiliary root-size Lean source

Plain statement: For natural numbers $x,y,W,M$, if $xy=W<M^2$,
then $x<M$ or $y<M$. This is the scalar completeness step for
N4.59, not the modular-root classification or the factorial depth theorem.

Proof idea: Otherwise $M\le x$ and $M\le y$, so $M^2\le xy=W$,
contradicting strictness.

Lean: Brocard.DyadicRoot.small_root_of_product, in
[DyadicRoot.lean](../lean/Brocard/Side/DyadicRoot.lean). The integration build and axiom audit verified N4.66.

## Research frontier

The dyadic root problem is now closed at a uniform shallow depth,
but the number and nature of signed affine cores remain the obstacle.
The exact rank/syndrome reduction gives two targets: full column rank
of $P_n$ before the dyadic rows, and independence of the column
$\ell_n$ on odd $e$ indices. Proving either eventually is beyond
the finite evidence. In particular, treating the matrix entries as
independent random bits would not justify an eventual theorem.
The terminal rows and conductor separation in N4.37/N4.42–43
could be used to attack rank defects, but their small-conductor
ranges do not cover arbitrary kernel words. No uniform rank or
exceptional-index classification is asserted.
