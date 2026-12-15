# N4 factor-assignment obstruction: the actual rejection and restricted uniform results

This continuation starts from `origin/main` at
`fbbc55d9492c906d889f8704c818c675826cd9e4`, on the research branch
`research/n4-factor-assignment-obstruction`. The source of truth for statuses and
dependencies is `claims.sql`. The relevant starting claims are N4.25,
N4.38–N4.40 and R4.6.

The audit corrects an interpretation of the earlier finite evidence: most
nontrivial cores fail the **size** test, before a divisibility test is reached.
Only one nontrivial core in the range 8 through 3000 reaches and fails ordinary
divisibility. The uniform results below exclude specified refinements of the
homogeneous positive core. They do not exclude every original core, or prove
that the displayed infinite family of indices contains no Brocard solution.

N4.45 is finite two-method evidence. N4.46–N4.48 have written proofs that passed
an independent hostile review by an AI agent, not a person. N4.49 is a Lean-checked
auxiliary lemma. The review also checks the elementary reconstruction in
N4.38. None of these deductions uses ordinary abc, the project's announced
research hypotheses, or a numerical constant from those hypotheses. No claim
of mathematical novelty is made.

See the [independent review](../docs/reviews/N4-factor-assignment-referee.md) and
the [verification and handoff record](../docs/research/N4-factor-assignment-verification.md).

## Setup and the distinction between an original core and a refinement

For $n\ge4$, write

$$
H=\frac{n!}{4},\qquad e=v_2(n!)-2,\qquad
B_p=p^{v_p(H)}.
$$

An actual solution gives $H=DE$, with $D$ odd, $E$ even, and
$D-E=s\in\lbrace1,-1\rbrace$. Coprimality puts every complete prime-power block on
exactly one side.

An original signed N4.25 core fixes some blocks on each side and leaves an
independently free set $F$ of odd prime blocks with even exponents. Thus

$$
H=ABV,\qquad V=\prod_{p\in F}B_p,\qquad
D=Au,\quad E=Bv,\quad uv=V,\quad\gcd(u,v)=1,
$$

where $A,B,V$ are pairwise coprime. In particular, $V$, $u$ and $v$ are odd
squares: a unitary divisor of a square takes each even prime exponent either
in full or not at all.

The homogeneous positive core has $A=1,s=1$. Fixing additional free blocks on
the even side replaces $B$ by their product times $B$ and removes them from
$V$. This is a **refinement**, hence a subset of the assignments in that
original core. It does not imply anything about the omitted assignments. The
uniform theorems below always specify which free blocks are fixed in this way.

## Audit of N4.38

For $m\mid AB$, put $m_A=\gcd(A,m)$ and $m_B=m/m_A$. Because $A$ and $B$
are coprime, $m_A\mid A$, $m_B\mid B$, and $\gcd(m_A,m_B)=1$.
The two canonical residues of a prospective factorization satisfy

$$
\begin{array}{c|cc}
 &\pmod {m_A}&\pmod {m_B}\cr \hline
u&-sBV&sA^{-1}\\
v&-sB^{-1}&sAV.
\end{array}
$$

The signs follow respectively from $-Bv=s$ and $Au=s$ at divisors of the
fixed sides. Every inverse is of a unit; a modulus-one component imposes no
condition. The CRT residues satisfy $r_ur_v\equiv V\pmod m$.

Under the **strict** condition $m^2>V$, every positive factorization $uv=V$
has one side at most $\sqrt V<m$. That side must equal its own canonical
residue. Testing both residues for positivity, size, divisibility and
unitarity, and converting the second orientation by $u=V/r_v$, is therefore
complete. Conversely a retained residue determines the other cofactor and
both CRT congruences, since that residue is invertible modulo $m$. Deduplication
is needed when the two orientations give the same assignment. The signed
integer gap must still be checked afterwards.

Three boundaries are material.

- The strict inequality excludes $m=V=1$. At this boundary the canonical
  residues are both zero, although the positive factor pair is $(1,1)$, so
  the stated residue filter misses it. Under $\gcd(m,V)=1$, equality
  $m^2=V$ can occur only at this boundary. It can be treated separately, but
  cannot silently be included in the stated argument.
- Both completions really occur with factorial blocks. At $n=6$,
  $(A,B,V,m,s)=(1,20,9,4,1)$ gives $(r_u,r_v)=(1,1)$ and the distinct
  assignments $u=1$ and $u=9$. They give $(D,E)=(1,180)$ and $(9,20)$.
  Both pass the congruence, and neither has signed gap $1$.
- Without modulus dominance, even square unresolved blocks can give more
  than two completions. For $(A,B,V,m,s)=(1,4,225,4,1)$, all four unitary
  divisors $u=1,9,25,225$ satisfy the congruence. The canonical residues
  are $(1,1)$, which reconstruct only $u=1,225$.

This is an audit of the elementary CRT statement. It does not promote the
analytic mass argument of N4.39 or the other structural character claims by
association. The [original chapter](N4-structural-character-crt.md) contains
their separate statements and evidence.

### N4.45 Ordered rejection audit through 3000 — computed

Plain statement: Repeating the original N4.40 reconstruction at every integer
$4\le n\le3000$ and independently implementing its ordered terminal predicates
gives the following exact accounting of all 6756 oriented canonical residues.

| First failed predicate, or pass | Number of residues |
| --- | ---: |
| Positivity: $r>0$ | 0 |
| Size: $r^2\le V$ | 3732 |
| Divisibility: $r\mid V$ | 8 |
| Unitarity: $\gcd(r,V/r)=1$ | 0 |
| All four predicates pass | 3016 |

There are 3378 signed cores. The 3016 passing orientations give 3003 distinct
unitary assignments after removing 13 duplicate reconstructions. Thus the
3024 size-passing residues reported in N4.40 comprise eight nondivisors and
3016 passes; subtracting 3003 from 3024 does **not** count divisibility failures.

Among the 378 nontrivial signed cores at $8\le n\le3000$, 377 fail the size
test in both orientations. The remaining core is the negative core at
$n=1440$; both residues pass size and fail ordinary divisibility. The other
six nondivisor residues are the secondary, $v$-oriented reconstruction in
the homogeneous positive core, at

$$
n=55,79,159,509,578,1985.
$$

All six use the pure dyadic prefix. All eight nondivisor residues are
nonsquares. This last fact supplies a necessary-unitarity obstruction, not
on its own a proof of failure of ordinary divisibility: a nonsquare can
divide a square nonunitarily, as N4.46 demonstrates.

For every $8\le n\le3000$, the sole retained assignment is still the trivial
$(D,E)=(1,H)$ in the positive core, and it fails the exact gap. The exact
controls retained by the audit are:

| $n$ | $D$ | $E$ | $s=D-E$ | $m=D+E$ in $n!+1=m^2$ |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 3 | 2 | 1 | 5 |
| 5 | 5 | 6 | -1 | 11 |
| 7 | 35 | 36 | -1 | 71 |

The symbol $m$ in the last table denotes the Brown root only; elsewhere in
this chapter it denotes the reconstruction modulus. The non-solution at
$n=6$ is retained as a control with two congruence survivors.

Proof idea: Method A applies the original integer comparisons, remainder and
Euclidean gcd in their original order. Method B uses an integer square root
for the cutoff and extracts each allowed free-prime valuation from the
residue. An excess valuation or a remaining prime factor detects a
nondivisor; an exponent strictly between zero and the full block exponent
detects a nonunitary divisor. Thus the second terminal implementation does
not use remainder by $V$ or a gcd. Both paths reuse the mathematical
character-core reduction, whose two original constructions and two CRT
calculations are compared throughout. This shared reduction limits the
independence claim to the explicitly stated algorithms.

The audit also compares complete free-subset enumeration through $n=50$
(252 assignments), exercises all five terminal outcomes in 520 synthetic
predicate controls, checks the exact signed gap against
$(D+E)^2=n!+1$ with its orientation, and compares the solution count at each
index against an integer square-root test of $n!+1$.

The script and instructions for reproducing the data are
[n4_factor_assignment_audit.py](../scripts/side/n4_factor_assignment_audit.py) and the
[report guide](../docs/computations/README.md).
The data contain every index, all nontrivial-core rejection stages, and the
exact integers for each of the eight small failures. Commands, checksums and
the execution environment are recorded in the
[verification record](../docs/research/N4-factor-assignment-verification.md).
These are finite results, not a theorem about larger indices and not an
extension of the existing Brocard search range.

### N4.46 Square free blocks and the sharp dyadic proper-split obstruction — derived

Plain statement: Let $e\ge3$, $m=2^e$, and let $V$ be a positive odd square
with $V<m^2$. Among positive unitary factorizations $uv=V$, the solutions to

$$
u\equiv1\pmod m
$$

are precisely $u=1$, together with $u=V$ if $V\equiv1\pmod m$; coincident
endpoints when $V=1$ are counted once. In particular no proper split with
$u>1$ and $v>1$ survives. This applies to a homogeneous positive factorial
core or refinement when the chosen modulus is its complete dyadic block and
the stated size hypothesis holds.

Proof idea: Unitarity and the even prime exponents of $V$ make $u$ and $v$
odd squares. If $u=t^2>1$ and $u\equiv1\pmod{2^e}$, then

$$
2^e\mid(t-1)(t+1),\qquad\gcd(t-1,t+1)=2.
$$

For odd $t$, one of the two consecutive even factors has exactly one factor
of $2$. Hence the other is divisible by $2^{e-1}$, so

$$
t\equiv\pm1\pmod{2^{e-1}},\qquad
t\ge2^{e-1}-1=m/2-1.
$$

If also $v>1$, its being an odd square implies $v\ge9$. Therefore

$$
V=uv\ge9(m/2-1)^2>m^2,
$$

where the last strict inequality follows from $m\ge8$. This contradicts
the hypothesis. The endpoint $u=1$ always works, and $u=V$ works exactly
under the displayed congruence for $V$.

For this core the CRT residues are $r_u=1$ and $r_v=V\bmod m$. If the
secondary residue is larger than one and passes the size cutoff, it cannot
be a unitary divisor. The conclusion does not determine whether ordinary
divisibility or the gcd test fails. The endpoint condition is sharp:
$V=49,m=16$ gives residues $(1,1)$ and the two distinct surviving
assignments $u=1,49$, despite $m^2>V$ and the square-block structure. For
example, choosing $A=1,B=16$ supplies valid pairwise coprime fixed factors;
this is an abstract reconstruction example, not a claimed factorial value.

The stronger proposed statement that every secondary residue larger than
one must fail **ordinary divisibility** is false. Take

$$
V=29241=3^4\thinspace19^2,\qquad m=256,\qquad A=1,\quad B=256.
$$

Then $V<m^2$, and the secondary residue is $r_v=57$. It satisfies

$$
57^2\le29241,\qquad57\mid29241,\qquad
29241/57=513,\qquad\gcd(57,513)=57.
$$

The gcd test rejects it. This abstract example uses genuine complete square
prime-power blocks and the correct dyadic modulus, but not the complete
factorization of a factorial. A theorem asserting ordinary nondivisibility
would need an additional hypothesis beyond the ones in this lemma.

The proof is stated for $e\ge3$; the small factorial controls are checked
directly. At $m=4$, $V=9$ gives a surviving nontrivial endpoint, as occurs
at $n=6$, so no claim of rejecting every nontrivial endpoint is intended.
The proof uses the smallest nontrivial odd square and the exact size of
the dyadic block; a count or rank estimate supplies neither bound. This
statement explains six of the finite secondary unitary rejections when
combined with their recorded arithmetic, without asserting infinitely many
indices at which the original free product is dyadically dominated.

### N4.47 A recognized infinite family with a genuinely free 3-block — derived

Plain statement: For every integer $k\ge1$, let

$$
n=9^k+2,\qquad a=v_3(n!)=\frac{9^k-1}{2}=\frac{n-3}{2}.
$$

The $3$-block is independently free in the homogeneous positive N4.25
core. Refine that core by assigning every other free block to $E$. In this
refinement the two-way CRT with the complete dyadic modulus rejects every
nontrivial assignment by its size test. The family is defined by the
arithmetic property $n-2=9^k$, before applying any character or CRT test.
Its indices are distinct and unbounded.

Proof idea: First prove the free-block assertion. Let

$$
U(t)=t!/3^{v_3(t!)}.
$$

Removing multiples of $3$ gives the recurrence

$$
U(t)\equiv(-1)^{\lfloor t/3\rfloor}(t\bmod3)!
             U(\lfloor t/3\rfloor)\pmod3.
$$

Iterating it yields

$$
U(t)\equiv(-1)^{v_3(t!)}\prod_j d_j!\pmod3,
$$

where $d_j$ are the base-three digits of $t$. For $n=3^{2k}+2$, those
digits are $1$, then zeros, then $2$. Legendre's formula gives the displayed
value of $a$, which is even. Thus $U(n)\equiv-1\pmod3$. Division by $4$
does not change this residue, so

$$
-H/3^a\equiv1\pmod3.
$$

The even-exponent $3$-column therefore has zero diagonal in N4.25: its
diagonal is the binary quadratic character of $-H/3^a$ modulo $3$.
Consequently this is a genuinely free block, not a formal variable that
was already forced away.

After the specified refinement,

$$
A=1,\qquad V=3^a,\qquad B=H/V,\qquad m=2^e.
$$

The only unitary choices are $u=1,V$. For $k\ge2$, $n\ge83$, and

$$
\begin{aligned}
e&\ge\lfloor n/2\rfloor+\lfloor n/4\rfloor+\lfloor n/8\rfloor-2\\
 &\ge 7n/8-5>4(n-3)/5=8a/5.
\end{aligned}
$$

The last strict inequality follows from $(3n-104)/40>0$. Since
$3^5<2^8$, these actual block bounds imply

$$
V=3^a<2^{8a/5}<2^e=m.
$$

Thus $m^2>V$ and the canonical residues are exactly $(r_u,r_v)=(1,V)$.
The second residue fails $r_v^2\le V$ because $V>1$, leaving only $u=1$.

For $k=1$, the exact values are $n=11$, $e=6$, $V=81$, $m=64$, and
$(r_u,r_v)=(1,17)$. Here $17^2>81$, so the same rejection holds. This
small case is checked directly rather than incorrectly using $V<m$.

This theorem is about the specified one-block refinement only. The other
original free blocks and every nontrivial original core remain outside
its conclusion. In particular it does not prove that $n=9^k+2$ is never
a Brocard index.

### N4.48 Three-prime refinements are excluded uniformly from 256 — derived

Plain statement: For every $n\ge256$, start with the homogeneous positive
core and assign every free block outside $S=\lbrace3,5,7\rbrace$ to $E$. Leave
exactly the free blocks in $S$ unresolved. The only completion satisfying
the complete dyadic congruence is $u=1$, so every nontrivial completion of
this refinement is rejected by the N4.38 filters. This statement allows a
prime of $S$ to be absent from the free set.

Proof idea: Let $V$ be the resulting unresolved product. It is an odd
square. The actual factorial exponents satisfy
$v_3(n!)\le n/2$, $v_5(n!)\le n/4$, and $v_7(n!)\le n/6$.
Accordingly,

$$
V^{24}\le(3^{12}5^6 7^4)^n<2^{45n},
\qquad V<2^{15n/8},
$$

using the exact integer inequality

$$
3^{12}5^6 7^4=19\thinspace937\thinspace341\thinspace265\thinspace625
<35\thinspace184\thinspace372\thinspace088\thinspace832=2^{45}.
$$

Write $2^j\le n<2^{j+1}$, so $j\ge8$. The inequality
$2^{j-4}\ge j+5$ holds at $j=8$ and follows for larger $j$ by induction.
For the binary digit sum $s_2(n)$ this gives

$$
s_2(n)\le j+1\le2^{j-4}-4\le n/16-4.
$$

Legendre's binary formula now shows

$$
e-1=n-s_2(n)-3\ge15n/16+1,
\qquad
V<2^{15n/8}<(2^{e-1}-1)^2.
$$

If a nontrivial unitary divisor $u\mid V$ satisfied
$u\equiv1\pmod{2^e}$, write $u=t^2>1$. The argument in N4.46 gives
$t\ge2^{e-1}-1$, contradicting $u\le V$. Thus only $u=1$ is possible.
The bound also ensures $m^2>V$ for $m=2^e$, so N4.38 applies completely.

For this larger refinement the theorem does not assert which individual
predicate rejects a secondary canonical residue. The size test or a
unitary-divisor test may do so. The conclusion is the absence of a retained
nontrivial completion.

This is uniform in all $n\ge256$, but restricted in assignment space. At
each index $n=9^k+2$ with $k\ge3$, N4.47 proves that prime $3$ is genuinely
free, so the class contains an unresolved block at infinitely many
arithmetically specified indices. It is not being made nonempty by selecting
indices according to a successful or failed reconstruction.

### N4.49 Small congruent cofactor

Plain statement: For natural numbers $u,V,m$, if $u\le V<m$ and
$u\bmod m=1$, then $u=1$.

Proof idea: The inequalities imply $u<m$, so the remainder of $u$ modulo
$m$ equals $u$. Substitute this identity into the congruence. This is the
small-cofactor step used in N4.47, not a formalization of its factorial
valuation or character argument.

Lean: `Brocard.FactorAssignmentObstruction.small_congruent_one`, in
[FactorAssignmentObstruction.lean](../lean/Brocard/Side/FactorAssignmentObstruction.lean).
The integration build and axiom audit verified N4.49.

## Finite controls for the uniform proofs

The separate
[lemma verification program](../scripts/side/n4_factor_assignment_lemmas.py)
and its [retained output](../docs/computations/n4-factor-assignment-lemmas.json)
check 32,156 CRT cases, including 1,260 with two completions; 16,352 dyadic
unitary-square factor cases; the explicit family for $k=1,\ldots,6$; and
all 5,523 restricted subsets across the 2,745 indices $256\le n\le3000$.
They also check the exact R4.6 capacity inequality at those 2,745 indices
and the binary exponent inequality through $n=100000$.
These are finite controls for the displayed written proofs. They neither
replace their uniform arguments nor extend their conclusions to omitted
assignments. The [verification record](../docs/research/N4-factor-assignment-verification.md)
states the executed commands and environment.

## Interpretation, relation to R4.6, and remaining gap

R4.6 compares the actual products of allowed complete blocks with the
height of a possible consecutive factor. The uniform refinements here
make a related exact comparison earlier in the algorithm: their square
free-block product is too small to contain a nontrivial square congruent
to one modulo the complete dyadic block. In N4.47 it is smaller than the
modulus itself; in N4.48 it is smaller than the least possible nontrivial
square with the required residue. Neither argument uses a rank estimate
as a substitute for arithmetic size.

The sharp dyadic lemma isolates what modulus dominance alone leaves:
even for the homogeneous core, the endpoint $u=V$ survives when
$V\equiv1\pmod{2^e}$. It also distinguishes a failure of ordinary
divisibility from a failure to take complete prime-power blocks. The two
abstract counterexamples retain these obstructions explicitly.

For the unrestricted problem the missing steps remain substantial:

- The original free product can include primes outside $\lbrace3,5,7\rbrace$.
  Neither its dyadic dominance nor the stronger root-size bound used here
  has been proved for all sufficiently large indices, or for the whole
  infinite family $9^k+2$.
- A nonempty signed core has $A\ne1$ or $s=-1$. Its dyadic condition is
  $Au\equiv s\pmod{2^e}$, so the square-root-of-one argument above cannot
  simply be transferred to it.
- N4.38 can use a composite fixed-block prefix when the dyadic block alone
  is insufficient. The special root-size estimates proved here do not
  cover every such modulus and every fixed assignment.
- A congruence survivor still needs the exact equality $Au-BV/u=s$.
  The trivial assignment in every finite row illustrates that this final
  condition is independent of merely surviving a reconstruction.

Thus N4.45 identifies the finite rejection mechanism exactly, and
N4.46–N4.48 prove restricted uniform obstructions with explicit assumptions
and a nonvacuous infinite arithmetic family. A proof that every original
nontrivial signed core fails for all sufficiently large indices, or even
for every index in that family, is not supplied.

## Continuation

The next research stage extends the restricted free-block results to a density-one candidate for entire canonical cores, sharp prefix thresholds and an expanded finite audit through 8000. See [N4.50–N4.57](N4-free-block-mass.md). New analytic statements remain unreviewed; the expanded scan is not an all-core scan beyond 3000.
