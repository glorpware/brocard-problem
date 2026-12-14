# Mixed factorial prefixes: exact fibers and an arithmetic rejection test

**AI mathematical work pending review.** Author/model: gpt-6-pro-web.
Date: 13 December 2026. Research manuscript and final handoff.
The Brocard--Ramanujan conjecture remains open.

## Reservation, question, method and scope

- Primary claim: **R3.83**, currently heuristic on main.
- Branch: research/web-R3.83.
- Sole edited manuscript: docs/research/web-R3.83.md.
- Base: live main at 5cd33a380926705e083a3addbebe7515b05ac389.
- Question: which parts of the proposed mixed-factorial-prefix multiplicity
  theorem R3.83 admit a complete proof, and can its necessary rejection test
  be made exact while retaining the small-root height?
- Model: integers k >= 5, t >= 1, j=k+t+1 >= 9 with k > (8/3)t!.
  A short root satisfies 1 <= r < (j-1)! and j! divides r^2-1.
  Group these roots by their residue up to sign modulo k!.
- Method: audit the signed Wilson-fraction lemma, including the dyadic
  precision and boundary cases; derive the precise arithmetic of each fiber;
  identify the rational numerator conditions omitted by an interval-only
  test; prove an explicit concentration bound if it adds useful information.
- Comparison: R3.67--75 describe carry/lifting and global signs. The main
  manuscript docs/research/2026-12-12-zero-runs.md, sections 3--4, proposes
  R3.82--83. Existing correct statements will be attributed, not renamed
  as new theorems. The objective is a rigorous completion and an exact
  strengthening at mixed prefixes.
- Scope: pure written mathematics. No Lean, research code, experiments,
  numerical enumeration or counterexample searches. No edits to shared
  indexes, claims, instructions, code or other manuscripts.
- Ordinary abc and the project's announced standing hypotheses are not
  planned inputs; any additional hypothesis will be explicit.

## Coordination

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main,
the PRO integration report, the proof tree, and the relevant R3 manuscripts.
The referenced local ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md were unavailable at the inspected paths;
their contents were not inferred. The user's pure-mathematics and
single-manuscript instructions govern this work.

All live research branches and their topic notes were inspected, partly by
read-only parallel audit. The eight PRO branches are ancestors of main.
The active scopes are continued-fraction returns, odd power-free heights,
prime-character template distances, real quadratic-order exponents,
odd factorial-polynomial Kummer relations, distance-three cubic collisions,
and Wilson row ranks. A reservation recheck also found the newly created
higher-intersection-determinants branch. Its Catalan determinant scope was
therefore discarded before creating any branch for this conversation.
None of these reservations claims mixed factorial-prefix fibers or R3.83.

Immediately before creation the proposed branch and path were absent and
main had the stated tip. The open issue/PR list was empty. The immediate post-push recheck confirmed the reservation. Further live
checks are recorded in the final coordination paragraph.

## Results and evidence status

The original R3.83 multiplicity statement is supported by the independent
AI proof audit in Sections 5--6. It is attributed to the existing manuscript,
not claimed as a new result. The main addition is an exact reconstruction
theorem for a specified earlier factorial prefix:

1. A sufficiently short interval determines at most one integer carry.
2. The carry modulo a small factorial denominator fixes every new-prime
   sign at offsets at least three. Powers of two determine offsets at least
   four; a power of three determines the possible offset three.
3. Only primes at offsets zero, one and two remain free. They give at most
   four explicit candidates before the interval test, and at most two
   afterwards in the original short interval.
4. The allowed carry residues form an explicit subset of the denominator
   ring, of exactly known cardinality. No uniform distribution of actual
   factorial carries is assumed.

All deductions remain **AI results pending external review**. Parallel AI
proof review found no flaw in the stated reconstruction, multiplicity or
concentration arguments; this is not human review or formal verification.
The theorem labels below are local to this manuscript. No registry entry
has been created or promoted.

The reconstruction and multiplicity results are unconditional and
elementary. Only the asymptotic concentration corollary uses the classical
prime number theorem. No abc, GRH or announcement hypothesis is used.
No new individual Brown index or finite interval is excluded.

## 1. The common model

For integers
\[
 j\ge k+2,\qquad k\ge5,\qquad j\le2k                         \tag{1.1}
\]
put
\[
 M=\frac{j!}{4},\qquad F=(j-1)!,\qquad
 {\cal P}=\{p:k<p\le j,\ p\text{ prime}\},
 \qquad Q=\prod_{p\in{\cal P}}p,\qquad U=M/Q.                 \tag{1.2}
\]
An empty product is one. Every prime in \({\cal P}\) is odd and exceeds
\(j/2\), so its factorial exponent is exactly one. These are the new primes.
Every prime factor of U is at most k, and U contains its complete block
from M. Define
\[
 b_p=j-p,\qquad
 d=\max_{p\in{\cal P}}b_p\quad({\cal P}\ne\varnothing),
 \qquad d=0\quad({\cal P}=\varnothing),
\]
\[
 D=\frac{d!}{\gcd(4,d!)},\qquad
 c_p=\frac{4D}{b_p!}\frac Qp,\qquad
 A(S)=\sum_{p\in S}c_p,\qquad
 E(S)=\sum_{p\in S}\frac4{p\,b_p!},\quad E_*=E({\cal P}).
                                                               \tag{1.3}
\]
Thus \(A(S)=DQE(S)\). All c_p are positive integers. Since every new
prime is odd, all the offsets have the same parity.

For an odd integer r set \(x=(r-1)/2\). Then
\[
 j!\mid r^2-1\quad\Longleftrightarrow\quad M\mid x(x+1).
                                                               \tag{1.4}
\]
Coprimality of x and x+1 makes each full block of M belong entirely to
one of them. Its pronic residue is respectively 0 or -1.

An oriented prefix is a residue \(a\bmod k!\) satisfying
\[
 a^2\equiv1\pmod{k!},\qquad
 a\equiv1\text{ or }-1\pmod{2^{v_2(k!)}}.                   \tag{1.5}
\]
The second condition excludes the two exceptional dyadic roots. Exactly
these prefixes can extend to roots modulo j! in the range (1.1).

For such a prefix let z be the unique residue modulo U whose residue on
each old block is 0 if the corresponding sign of a is positive and -1 if
it is negative. At an odd prime use \(a\bmod p\); at two use \(a\bmod4\).
Let
\[
 0\le v<U,\qquad vQ\equiv z\pmod U,\qquad \beta=v/U.        \tag{1.6}
\]
These quantities depend only on the prefix and the two factorial levels.

### Lemma 1.1: normalization and dyadic precision

In this model, \(\gcd(D,Q)=1\), \(D\mid U\), and (1.5) is the exact
liftability condition. Among integers r satisfying \(j!\mid r^2-1\),
the prescribed old-block pronic assignments are equivalent to the
oriented prefix condition \(r\equiv a\bmod k!\).

**Proof.** Every prime factor of D is at most \(d<k\), whereas new
primes exceed k. Hence \(\gcd(D,Q)=1\). The product of the consecutive
integers \(d+1,\ldots,j\) has length at least \(k+1\ge6\), so it is
divisible by four. Consequently \(4D\mid j!\), whence \(D\mid M\)
and \(D\mid U\).

For odd p, the two factors r-1,r+1 have gcd dividing two. Thus
\(p^e\mid r^2-1\) implies \(r\equiv1\) or \(-1\bmod p^e\).
A sign fixes the complete old odd-prime precision at either level.

Put \(B_2=v_2(j!)\), \(e=v_2(k!)\). Since at least two successive factors
were added, \(B_2\ge e+1\). An odd root modulo \(2^{B_2}\) has one of
r-1,r+1 of valuation exactly one and the other of valuation at least
\(B_2-1\). Its sign modulo four therefore fixes its residue modulo
\(2^{B_2-1}\), hence modulo \(2^e\). In pronic coordinates it fixes
the full block \(2^{B_2-2}\) of M. This proves the necessary dyadic
condition and the full prefix implication.

Conversely prescribe 0 or -1 on every old block according to a, and
choose either value at every new prime. The Chinese remainder theorem
gives x modulo M. Equation (1.4) gives a root r, and the preceding
precision argument gives \(r\equiv a\bmod k!\). The inverse of Q in
(1.6) exists because \(\gcd(Q,U)=1\). \(\square\)

This proof uses the dyadic block of \(j!/4\). It does not retain a
full block from j! after dividing a signed difference by two.

## 2. An exact reconstruction theorem

Let c be real and let \(\delta>0\). We seek roots in the interval
\[
             c\le\frac{r-1}{2M}<c+\delta.                \tag{2.1}
\]
The short positive roots in R3.83 correspond exactly to \(c=0\) and
\(\delta=2/j\): because F is even and x is integral,
\[
 0\le x/M<2/j
 \quad\Longleftrightarrow\quad 1\le r=2x+1<F.             \tag{2.2}
\]

### Theorem 2.1: one carry, one bulk assignment, at most four candidates

Assume (1.1), fix a liftable prefix a, and suppose
\[
                         D(E_*+\delta)<1.              \tag{2.3}
\]
There is at most one integer u in
\[
 D\beta-D(c+\delta)<u\le D\beta-Dc+DE_* .                 \tag{2.4}
\]
If there is none, the prefix has no root in (2.1).

If u exists, the roots in (2.1) with prefix a are exactly
\[
 \boxed{\quad r=2X(S,u)+1,\qquad
 X(S,u)=vQ+\frac UD\bigl(A(S)-uQ\bigr),\qquad
 S\subseteq{\cal P},\quad}                               \tag{2.5}
\]
subject to the two exact conditions
\[
 A(S)\equiv uQ\pmod D,\qquad
 c\le\beta-\frac uD+E(S)<c+\delta.                       \tag{2.6}
\]
The subset \(S\cap\{p:b_p\ge3\}\) is uniquely determined if it exists.
It is recoverable from \(uQ\bmod D\) by the powers of two and three
in Section 3, followed by a full compatibility check modulo D.

The remaining primes have offsets 0, 1 and 2. There are at most two
of them. Thus (2.5) leaves at most four candidates before the interval
test, without enumerating the other sign choices.

The congruence in (2.6) is an **old-residue compatibility condition**.
Every X in (2.5) is already an integer, since \(D\mid U\).

**Proof.** Pairing inverse nonzero residues modulo p proves Wilson's
theorem. Since \(j=p+b_p\), it gives
\[
 \frac{j!}{p}=(p-1)!(p+1)\cdots(p+b_p)\equiv-b_p!\pmod p,
 \qquad
                    \frac{4M}{p\,b_p!}\equiv-1\pmod p. \tag{2.7}
\]
The last expression is an integer: \(p>b_p\), and the factorial
after removal of p remains divisible by \(b_p!\).

Suppose x comes from a root with the specified prefix. Let S be the
new primes where \(x\equiv-1\bmod p\), and put
\[
               W(S)=ME(S)=\sum_{p\in S}\frac{4M}{p\,b_p!}.
\]
At a new prime W has the same residue as x by (2.7).
Also \(U\mid x-vQ\) and \(DW=UA(S)\). Consequently
\(D(x-vQ-W)\) is divisible by U and Q, hence by M. For the integer
\(u=-D(x-vQ-W)/M\) we obtain
\[
                     x/M=\beta-u/D+E(S).               \tag{2.8}
\]
The interval condition and \(0\le E(S)\le E_*\) give (2.4).
Its length is less than one, so u is unique. Multiplying (2.8)
by M gives (2.5). The old residue \(U\mid x-vQ\) is equivalent
to \(D\mid A(S)-uQ\).

Conversely, choose S satisfying (2.6). The first condition makes
\(X\equiv z\bmod U\). At a new prime p both vQ and \(uM/D\) vanish.
Equation (2.7) makes X equal to -1 if p is selected and 0 otherwise.
Thus \(M\mid X(X+1)\). Lemma 1.1 gives the full oriented prefix,
and the second condition gives the exact interval.
Bulk-sign uniqueness is proved in Section 3. \(\square\)

The possible carry is
\(\lfloor D\beta-Dc+DE_*\rfloor\); it remains to check the strict
lower endpoint in (2.4). This is an exact rational-interval test when
c and delta are rational.

## 3. Why the bulk signs are recoverable

Let
\[
 {\cal H}=\{p\in{\cal P}:b_p\ge3\},\qquad
 {\cal L}={\cal P}\setminus{\cal H},\qquad h=|{\cal H}|.
\]

### Theorem 3.1: injective factorial subset residues

The map
\[
       S\subseteq{\cal H}\longmapsto A(S)\bmod D           \tag{3.1}
\]
is injective. Every coefficient with offset at most two is divisible
by D. Consequently the exact set of compatible carry residues is
\[
 {\cal C}=\{Q^{-1}A(S)\bmod D:S\subseteq{\cal H}\},
 \qquad                         \boxed{|{\cal C}|=2^h}. \tag{3.2}
\]
The inverse is in \(\mathbb Z/D\mathbb Z\); for \(D=1\) use the
one-element residue ring.

**Proof.** Put \(e=v_2(D)\). If \(b_p\ge4\), then
\[
          v_2(c_p)=e+2-v_2(b_p!),\qquad 0\le v_2(c_p)<e.
                                                               \tag{3.3}
\]
Here Q/p is odd. The offsets have the same parity, and \(v_2(b!)\)
strictly increases when b increases by at least two. The valuations
in (3.3) are therefore distinct. Coefficients at offsets at most
three all have 2-adic valuation at least e.

If two subsets differ at an offset at least four, their differing
coefficient of least 2-adic valuation is unique. After division by
that power of two its signed contribution is odd and every other
contribution is even. The subsets cannot give the same residue
modulo \(2^e\). Thus all choices at offsets at least four are fixed.

Only offset three can remain in \({\cal H}\). If it occurs, then
\(f=v_3(D)\ge1\) and
\[
                         v_3(c_{j-3})=f-1.             \tag{3.4}
\]
Adding or removing it changes the residue modulo \(3^f\).
This proves injectivity. At offsets zero, one and two the
coefficients are \(4D(Q/p),4D(Q/p),2D(Q/p)\), respectively,
so they vanish modulo D. Multiplication by the unit Q preserves
distinct residues, proving (3.2). \(\square\)

For reconstruction, process the offsets at least four in decreasing
order, so the coefficient valuations increase. The bit at the next
valuation forces the current choice. Before reading it, the residual
must be divisible by that power of two; otherwise reject it.
After the last choice the residual must vanish modulo \(2^{v_2(D)}\).
The residue modulo \(3^{v_3(D)}\) then fixes offset three if present;
insufficient divisibility or the third possible residue gives rejection.
Finally check the entire residual modulo D. The odd factors other
than three can still reject; binary and ternary recovery alone do not
guarantee acceptance.

### Corollary 3.2: an exact sparse set without a probability model

For \(d\ge4\),
\[
       \frac{|{\cal C}|}{D}
       =\frac{2^h}{D}
       \le\frac{4\,2^{\lfloor(d-1)/2\rfloor}}{d!}.        \tag{3.5}
\]
At most \(\lfloor(d-1)/2\rfloor\) same-parity offsets from 3 through d
are available, and \(D=d!/4\).

This counts possible residues of the small carry modulo D. It does
not count actual factorial prefixes: their carries have not been
proved uniformly distributed.

### Corollary 3.3: the largest selected offset is visible in a valuation

If a compatible subset has a largest offset \(b\ge4\), then
\[
                   v_2(u)=v_2(D)+2-v_2(b!).             \tag{3.6}
\]
If \(2^{v_2(D)}\mid u\), no offset at least four can be selected.

**Proof.** The largest selected offset contributes the unique least
2-adic valuation. Congruence modulo \(2^{v_2(D)}\) preserves this
smaller valuation, and Q is odd. \(\square\)

The second assertion includes u=0. The first is only asserted when
the largest selected offset exists, so it does not assign a valuation
to zero.

### Corollary 3.4: exact compatibility counts and carry periodicity

For a fixed integer u, the full subset congruence
\[
                         A(S)\equiv uQ\pmod D
\]
has exactly \(2^{|\mathcal L|}\) solutions if \(u\bmod D\in\mathcal C\),
and no solutions otherwise. These are counts before imposing the
height interval.

For every subset S and integer u,
\[
                  X(S,u+D)=X(S,u)-M.                    \tag{3.7}
\]
In particular, the high-offset assignment determined by a compatible
carry depends only on its residue modulo D. The interval selects the
absolute integer carry; an oriented prefix alone need not determine
the high-offset assignment across different height intervals.

**Proof.** Theorem 3.1 makes the map from high-offset subsets to residues
injective. The definition of \(\mathcal C\) therefore supplies exactly one
such subset in the compatible case. Every coefficient at an offset
zero, one or two is divisible by D, so the low-offset choices are
independent and unrestricted by this congruence. There are
\(2^{|\mathcal L|}\) of them. Subtracting the two expressions in (2.5)
gives \(-(U/D)DQ=-M\), proving (3.7). \(\square\)

## 4. The original factorial lag guarantees a unique carry

Impose the hypotheses of R3.83:
\[
 k\ge5,\quad t\ge1,\quad j=k+t+1\ge9,\quad
                         k>\frac83t!.                  \tag{4.1}
\]
They imply \(j\le2k\) and \(d\le t\).

### Lemma 4.1: a strict width bound

Under (4.1),
\[
                         D(E_*+2/j)<1.                 \tag{4.2}
\]

**Proof.** A set of nonnegative offsets of one parity has reciprocal
factorial sum less than \(8/5\). For even offsets the first two terms
sum to \(3/2\), and
\[
 \sum_{\ell\ge4}\frac1{\ell!}
 \le\frac1{24}\sum_{r\ge0}5^{-r}=\frac5{96}.
\]
For odd offsets the initial sum is \(1+1/6\), and the same tail suffices.

If \(d\ge4\), then \(D=d!/4\), every new prime exceeds k, and
\[
 D(E_*+2/j)
 <\frac{d!}{k+1}\left(\frac85+\frac12\right)
 <\frac{63}{80}<1.
\]
Here \(d!\le t!<3k/8\).

If \(d=3\), then \(D=3\), t is at least three, and j is even and at
least 22. Only offsets one and three are possible. Thus
\[
 D(E_*+2/j)
 \le\frac{12}{j-1}+\frac2{j-3}+\frac6j
 \le\frac47+\frac2{19}+\frac3{11}
 =\frac{1389}{1463}<1.
\]
If \(d=2\), then D=1 and
\[
 E_*+2/j\le6/j+2/(j-2)\le6/9+2/7=20/21<1.
\]
If \(d=1\), use \(2/j+4/(j-1)<1\) for \(j\ge9\).
If \(d=0\), use \(E_*\le4/j\), or \(E_*=0\) if there are no new primes.
All cases are covered. \(\square\)

This width proof uses no finite prime enumeration.

### Corollary 4.2: a necessary and sufficient mixed-prefix test

Under (4.1), every oriented prefix is treated exactly as follows:

- Reject a nonliftable prefix by (1.5).
- Form its beta and (2.4) with \(c=0,\delta=2/j\). Reject if there is
  no integer in that interval.
- Check whether the unique carry belongs to the set (3.2). Section 3
  gives the unique bulk assignment if it does.
- Insert the at most two endpoint-prime choices, retaining exactly the
  candidates with \(0\le X/M<2/j\).

The earlier interval-only necessary test in [R, Section 4, equation (5)]
does not retain the compatibility condition (3.2). Equations (2.5)--(2.6)
retain it and give both implications.

## 5. Endpoint rigidity

### Theorem 5.1: oriented fibers in any translated short interval

Assume (1.1) and \(D(E_*+2/j)<1\). In any interval
\[
             c\le(r-1)/(2M)<c+2/j,                     \tag{5.1}
\]
an oriented prefix has at most two roots. If two occur, j and j-2 are
both new primes. Every other prime assignment agrees, and the two
roots have difference
\[
                       B=F\frac{j-4}{j-2}.             \tag{5.2}
\]
If either endpoint prime is absent, the fiber has size at most one.

**Proof.** Theorem 2.1 fixes u and every bulk sign. When j is even,
only offset one is possible among the remaining offsets, and its phase
increment \(4/(j-1)\) exceeds \(2/j\).

When j is odd, the two possible increments are
\[
                         a_0=4/j,\qquad a_2=2/(j-2).
\]
Since \(j\ge7\),
\[
 0<a_2<a_0<a_0+a_2,\qquad
 a_2>2/j,\qquad 0<a_0-a_2<2/j.
\]
Only the middle two of \(0,a_2,a_0,a_0+a_2\) can lie in one half-open
interval of length \(2/j\). Both endpoint primes must exist. Their
exchange changes r by \(2M(a_0-a_2)=B\). \(\square\)

More generally, under the hypotheses of Theorem 2.1 the oriented fiber
is injective if
\[
                      \delta\le
                      \frac{2(j-4)}{j(j-2)}.           \tag{5.3}
\]
This is the least possible spacing between distinct remaining phases.
The half-open interval makes equality safe.

### Theorem 5.2: R3.83, including identification with the negative prefix

Under (4.1), there are at most two short roots \(1\le r<F\) reducing
to a fixed residue up to sign modulo k!. For a pair \(s<r\), put
\[
                             P=F\frac j{j-2}.
\]
The complete list of possible collisions is:

| Prefix relation | Root relation | Required new primes | Residues of \((s,r)\) |
| --- | --- | --- | --- |
| \(r\equiv s\) | \(r-s=B\) | j and j-2 | \((1,-1)\) at j; \((-1,1)\) at j-2 |
| \(r\equiv-s\) | \(r+s=P\) | j-2 | \((-1,-1)\) at j-2 |
| \(r\equiv-s\) | \(r+s=B\) | j and j-2 | \((-1,-1)\) at j; \((1,1)\) at j-2 |

The prefix congruences are modulo k!. Every unlisted block has equal
signs in the first row and opposite signs in the other two rows.
“New prime” includes \(p>k\), not merely primality.

This is the prior R3.83 statement with its precise collision data,
reproved in Section 6. In particular the map to prefixes up to sign
is injective if j-2 is not a new prime, or if roots are restricted below
B/2.

The finite j=31 example in [R] is unnecessary for these proofs. It has
not been recomputed, and no new finite sharpness check is claimed.

### Proposition 5.3: all three collision moves are sufficient

Suppose r is already a short root.

1. If j and j-2 are new primes,
   \(r\equiv1\bmod j\), \(r\equiv-1\bmod(j-2)\), and \(r+B<F\),
   then \(r+B\) is a short root with the same prefix.
   The inverse move has the reversed signs and a positive result.
2. If j-2 is a new prime, \(r\equiv-1\bmod(j-2)\), and
   \(0<P-r<F\), then \(P-r\) is a short root with the opposite prefix.
   This move does not require j to be prime.
3. If j and j-2 are new primes,
   \(r\equiv-1\bmod j\), \(r\equiv1\bmod(j-2)\), and
   \(0<B-r<F\), then \(B-r\) is a short root with the opposite prefix.

**Proof.** When j and j-2 are new primes, B retains every full old
prime-power block of j!, including the dyadic block, and every
unlisted new prime. Wilson's congruence gives
\[
                     B\equiv-2\pmod j,\qquad
                     B\equiv2\pmod{j-2}.
\]
For \(p=j-2\), one also has
\[
             P=j!/p\equiv-2\pmod p,
\]
and every other full prime-power block of j! divides P.
These congruences change precisely the signs described in the three
moves and preserve all full prime-power square-root conditions.
They give the same or opposite prefix as stated. The interval
conditions give positive short roots.

The assertions about B retaining old blocks use the requirement that
j itself is a new prime: then the old valuations of F and j! agree.
For P this requirement is unnecessary. Both B/2 and P/2 are even,
while roots are odd, so the two sum moves have no fixed root. \(\square\)

For clarity, writing \(C=2F/(j-2)\) gives
\[
                              B=F-C,\qquad P=F+C.
\]
The height windows for \(r\mapsto r+B\) and \(r\mapsto P-r\) are
respectively \(r<C\) and \(r>C\); they are disjoint.

## 6. Complete proof audit of the signed transfer

This section reproves the source's signed lemma and unsigned-prefix
multiplicity. The new reconstruction theorem does not assume them.

### Lemma 6.1: a small signed fraction has only terminal offsets

Assume (4.1). Let \(w\ne0\) be divisible by all old blocks of M and
have residue \(0,1\) or -1 at each new prime. Set
\[
 \xi=w/M,\qquad S=\{p\in{\cal P}:p\nmid w\},\qquad
 w\equiv-\sigma_p\pmod p\quad(p\in S),\quad\sigma_p\in\{-1,1\}.
\]
If \(|\xi|\le4/j\), then S is nonempty and
\[
 \boxed{\quad \xi=4\sum_{p\in S}\frac{\sigma_p}{p\,b_p!},
       \qquad \max_{p\in S}b_p\le2.\quad}                \tag{6.1}
\]

**Proof.** Since \(0<|\xi|<1\), S cannot be empty. For this proof only,
write \(Q_S=\prod_{p\in S}p\), \(d_S=\max_{p\in S}b_p\), and
\(D_S=d_S!/\gcd(4,d_S!)\). The integer \(M/Q_S\) divides w, so
\(Q_S\xi\) is integral. Wilson's congruence gives
\[
 Q_S\xi\equiv
 4\sigma_p(Q_S/p)(b_p!)^{-1}\pmod p.
\]
With \(E_\sigma=4\sum_{p\in S}\sigma_p/(p\,b_p!)\), clearing
denominators and then dividing by \(Q_S\) yields
\[
                          D_S(\xi-E_\sigma)\in\mathbb Z. \tag{6.2}
\]

We show \(D_S(|\xi|+|E_\sigma|)<1\).

If \(d_S\ge4\), the parity sum from Lemma 4.1 gives
\[
 D_S(|\xi|+|E_\sigma|)
 <\frac{13d_S!}{5(k+1)}<\frac{39}{40}.
\]
If \(d_S=3\), then \(D_S=3\), j is even and \(j\ge22\).
For \(j\ge28\),
\[
 |\xi|+|E_\sigma|
 \le4/28+4/27+2/75<1/3.
\]
For the smaller boundary, the compositeness identities
\(21=3\cdot7\) and \(25=5^2\) show that the possible offsets one
and three cannot both occur at even \(22\le j<28\).
Since offset three occurs, it is alone, and
\[
 |\xi|+|E_\sigma|\le4/22+2/57<1/3.
\]
These are boundary identities, not a numerical search.

If \(d_S=2\), then D_S=1 and j is odd. For \(j\ge11\),
\[
 |\xi|+|E_\sigma|\le8/j+2/(j-2)\le94/99<1.
\]
At the remaining boundary \(j=9=3^2\), offset zero is absent,
giving \(4/9+2/7<1\). Finally, if \(d_S\le1\), only one term occurs,
and \(4/j+4/(j-1)\le17/18<1\).

Equation (6.2) is therefore an integer of absolute value less than
one, so \(\xi=E_\sigma\). But \(Q_SE_\sigma\) must be integral.
It equals
\[
 \frac4{d_S!}\sum_{p\in S}
       \sigma_p\frac{Q_S}{p}\frac{d_S!}{b_p!}.           \tag{6.3}
\]
If \(d_S\ge4\), the summand with maximal offset is odd and every
other summand is even, since its offset is at most \(d_S-2\).
As \(8\mid d_S!\), (6.3) is not an integer. If \(d_S=3\), the
maximal-offset summand is a unit modulo three and the only other
possible summand is divisible by three; again (6.3) is not integral.
Thus \(d_S\le2\). \(\square\)

### Proof of Theorem 5.2

For \(s<r\) with the same earlier prefix, take \(w=(r-s)/2\);
for opposite prefixes, take \(w=(r+s)/2\). Lemma 1.1 shows that
every full old block of M divides w. At a new prime its residue
is \(0,1\) or -1. The normalized size is respectively
\[
                     0<w/M<2/j,\qquad 0<w/M<4/j.
\]
Lemma 6.1 applies.

Offset one alone gives a positive value \(4/(j-1)>4/j\), impossible.
Offset zero alone gives \(4/j\), also excluded by the strict bounds.
Offset two alone gives \(2/(j-2)>2/j\); it is possible only for a
sum, yielding \(r+s=P\).

With offsets zero and two both present, the only positive signed
sum below \(4/j\) is
\[
                           4/j-2/(j-2).
\]
This yields \(r-s=B\) or \(r+s=B\). Reading the residues of the
halved difference or sum gives exactly the table in Theorem 5.2.

It remains to exclude three roots. A represented prefix a is a unit
modulo k!, so \(a\not\equiv-a\bmod k!\), because \(k!>2\).
Three roots cannot lie in one orientation: all three positive
pairwise differences would equal B. If \(u<v\) lie in one orientation
and z in the other, then \(v-u=B\), while both \(z+u,z+v\) lie in
\(\{B,P\}\). Their positive difference would be P-B. But for \(j\ge9\),
\[
                         0<P-B=\frac{4F}{j-2}<B.
\]
This is impossible. There are at most two roots. The stated
injectivity corollaries follow from the same collision list.
\(\square\)

## 7. A finite concentration bound, with its quantifiers visible

The existing Fourier argument in [R, Section 4] is valid. The following
general form gives a finite bound and an explicit constant refinement.
It does not assume randomness of small factorial representatives.

### Theorem 7.1: concentration of exact binary residue sums

Write \(e(z)=\exp(2\pi iz)\) and \(\operatorname{sinc}(z)=\sin(z)/z\),
with value one at zero. Suppose
\[
 Y=c_0+\sum_{i=1}^{m}\varepsilon_i u_i/q_i\pmod1,
 \quad m\ge1,\quad q_i\ge2,\quad \gcd(u_i,q_i)=1,
\]
where the bits \(\varepsilon_i\) are independent and uniform on
\(\{0,1\}\). Put \(\overline q=m^{-1}\sum_iq_i\).
For a circular interval I of length \(0<\delta\le1\), choose an integer
T at least one such that
\[
                  2T-1\le\min_iq_i,\qquad T\delta\le1.
\]
Then
\[
 \boxed{\quad
 \Pr(Y\in I)\le
 \min\left\{1,\,
 \frac{1+\overline q\sqrt{2/(\pi m)}}
      {T\,\operatorname{sinc}^2(\pi T\delta/2)}
       \right\}.\quad}                                  \tag{7.1}
\]
The moduli need not be pairwise coprime in this abstract statement.
Additional independent bits may be conditioned on first.

**Proof.** Use the nonnegative Fejer polynomial
\[
 K_T(z)=\frac1T\left|\sum_{\ell=0}^{T-1}e(\ell z)\right|^2
       =\sum_{|a|<T}(1-|a|/T)e(az).
\]
If \(c_I\) is the center of I, membership gives a representative
\(|z|=|Y-c_I|\le\delta/2\). Concavity of sine on
\([0,\pi T\delta/2]\), together with \(|\sin(\pi z)|\le\pi|z|\),
gives
\[
 K_T(z)=\frac{\sin^2(\pi Tz)}{T\sin^2(\pi z)}
       \ge T\operatorname{sinc}^2(\pi T\delta/2).
\]
The value at zero follows by continuity.

Independence is exact here:
\[
 \left|\mathbb E e(aY)\right|
 =\prod_{i=1}^m|\cos(\pi a u_i/q_i)|
 \le\frac1m\sum_{i=1}^m|\cos(\pi a u_i/q_i)|^m.
\]
For each i the residues \(au_i\bmod q_i\), \(|a|<T\), are distinct.
For \(0\le y<\pi/2\), differentiation gives
\(\log\cos y\le-y^2/2\), since \(\tan y\ge y\).
Pairing residues according to their distance from zero and comparing
a decreasing Gaussian sum with its integral yields
\[
 \begin{aligned}
 \sum_{|a|<T}|\cos(\pi a u_i/q_i)|^m
 &\le\sum_{b\bmod q_i}|\cos(\pi b/q_i)|^m\\
 &\le1+2\sum_{h\ge1}
             \exp\left(-\frac{\pi^2m h^2}{2q_i^2}\right)\\
 &\le1+q_i\sqrt{\frac2{\pi m}}.
 \end{aligned}
\]
Expanding the expectation of K_T, taking absolute values of its
Fourier terms, and using its coefficients at most one proves
\(\mathbb E K_T(Y-c_I)\le1+\overline q\sqrt{2/(\pi m)}\).
Combine this with the lower bound on I. \(\square\)

### Corollary 7.2: a finite bound for short roots and represented prefixes

For \(j\ge9\), put
\[
 m_j=\pi(j)-\pi(j/2),\qquad
 \overline p_j=\frac1{m_j}\sum_{j/2<p\le j}p,\qquad
 T_j=\lfloor j/4\rfloor,
\]
assuming \(m_j\ge1\). Define
\[
 {\cal B}_j=
 \min\left\{1,\frac{\pi^2}{8T_j}
              \left(1+\overline p_j
                         \sqrt{\frac2{\pi m_j}}\right)\right\}.
                                                               \tag{7.2}
\]
The number of short roots is at most \(2^{\pi(j)}{\cal B}_j\).
Under (4.1), the proportion of the \(2^{\pi(k)}\) liftable
oriented prefixes that have a short root is at most
\[
                   \min\{1,\,2^{\pi(j)-\pi(k)}{\cal B}_j\}.
                                                               \tag{7.3}
\]

**Proof.** Give every solution of \(M\mid x(x+1)\) modulo M equal
weight. There are exactly \(2^{\pi(j)}\), independently choosing
0 or -1 at every prime-power block. At a selected prime \(j/2<p\le j\),
changing the choice changes \(x/M\bmod1\) by a unit fraction \(u_p/p\).
Condition on all other blocks and apply Theorem 7.1 with
\(\delta=2/j\), \(T=T_j\). Its residue condition holds because
\(2T_j-1<j/2<p\). Also \(\pi T_j/j\le\pi/4\), and concavity of sine
gives \(\operatorname{sinc}^2(\pi T_j/j)\ge8/\pi^2\).
This proves (7.2) for any interval of length \(2/j\).
Short roots give distinct representatives in \([0,2/j)\).
Each represented oriented prefix has at least one such root;
dividing by \(2^{\pi(k)}\) proves (7.3). \(\square\)

No numerical prime count or asymptotic estimate enters this finite
bound. The hypothesis \(m_j\ge1\) is explicit.

For the asymptotic comparison only, the prime number theorem gives
\[
                   m_j\sim\frac{j}{2\log j}.
\]
The precise source used is [A, pp. 1 and 3, equations (1), (7), (8)].
Thus \({\cal B}_j=O(\sqrt{\log j/j})\).
The bound \(t!=O(j)\), together with
\(\log(t!)\ge t\log t-t+1\), gives
\(t=O(\log j/\log\log j)=o(\log j)\). Since
\(\pi(j)-\pi(k)\le t+1\), (7.3) recovers
\[
 \text{represented oriented-prefix proportion}
 \le j^{-1/2+o(1)}.                                     \tag{7.4}
\]
The order of this asymptotic bound was already in R3.83; the finite
inequality and bandwidth choice above are a constant refinement.

### Why concentration does not settle a designated prefix

The independent choices in this proof are uniformly sampled CRT bits.
Once a prefix is fixed, its old-block bits are fixed too. They cannot
remain independent factors in the characteristic function. Only the
genuinely free new-prime choices remain random.

More abstractly, for any prescribed choices in
\(c_0+\sum\varepsilon_i u_i/q_i\), a translation c_0 can put that
particular assignment inside the interval. A uniform concentration
bound depending only on the moduli therefore cannot force every
specified translate to be empty. In the factorial model the all-positive
assignment already gives the short root r=1.

Consequently (7.3) cannot be combined with the sparse carry set (3.2)
by silently assuming independence between beta and u. The relevant
missing information is the particular old-block phase.

## 8. Consequence for Brocard and the first unresolved step

For \(n\ge9\), take \(j=n\) and any k satisfying (4.1).
Such a choice always exists, for example \(t=1,k=n-2\).
The short-root hypothesis holds for a Brown root because
\(\sqrt{n!+1}<(n-1)!\).

A hypothetical Brown solution gives
\[
 x=\frac{m-1}{2}>0,\qquad x(x+1)=M=\frac{n!}{4},\qquad
 \boxed{\frac xM=\frac2{\sqrt{4M+1}+1}<M^{-1/2}.}        \tag{8.1}
\]
The exact decoder therefore supplies, for its old prefix, a unique carry
in (2.4), a uniquely determined bulk assignment in (3.2), and at most
four terminal completions. One of their exact phases must equal (8.1).

The restriction is stronger and more explicit than keeping just the
interval containing beta. It still leaves exponentially many possible
old prefixes. The choice \(t=1\) is valid but can have no bulk offsets;
the substantive recovery occurs when offsets at least three exist.
No conclusion is inferred from an empty or degenerate recovery stage.

### The first gap

We have no pointwise theorem forcing the carry from an actual old-block
prefix outside the allowed set, or forcing its positive decoded phase
away from the much smaller Brown height (8.1). The short interval
\(0\le x/M<2/n\) alone is vastly larger.

The exact fraction \(2^h/D\) in (3.5) is not a probability of survival.
The averaged prefix estimate (7.4) permits exceptional prefixes.
The two descriptions cannot be multiplied without a proved joint law.

### A precise next lemma, not a result

A sufficient unconditional next target is:

> There exist constants \(\eta>0\) and \(N_0\) such that for every
> \(n\ge N_0\), every nonzero positive phase produced by the exact decoder
> in the short-root interval is at least \(M^{-1/2+\eta}\), where
> \(M=n!/4\).

This is a positive-power improvement over the elementary lower bound
for a nontrivial root of \(M\mid x(x+1)\). A Brown phase is smaller
than \(M^{-1/2}\), so the target would imply unconditional finiteness.
No eta, onset or proof is supplied.

The target is stronger than necessary. Its role is to isolate the
quantitative arithmetic correlation still missing. The value zero must
be excluded because it corresponds to r=1. Even an ineffective proof
of this target would not classify all indices: an explicit onset and
coverage of smaller indices would still be required.

Ordinary abc already gives eventual least-root bounds of this type
with an unspecified threshold, as recorded in the existing R3 work.
The target here is an unconditional, pointwise deduction from the
factorial-prefix structure. No conditional result is being presented
as unconditional.

## 9. Adversarial checks and review record

The proof development explicitly checked the following possible failures.

| Issue | Resolution |
| --- | --- |
| Losing a power of two after halving a root | Lemma 1.1 retains exactly the dyadic block of \(j!/4\); it uses the full earlier liftability condition. |
| Treating a cleared rational congruence as an equality | Theorem 2.1 retains an integer carry. The signed lemma eliminates it only after a strict less-than-one bound. |
| Mistaking integral candidate coordinates for a valid old prefix | \(D\mid A(S)-uQ\) is separately necessary and sufficient for the old residue. |
| Claiming uniqueness gives existence | Binary and ternary recovery can reject, and the full residual modulo D must still vanish. |
| Forgetting low-offset contributions in the denominator test | Their coefficients are multiples of D. Only their sizes affect the final interval. |
| Combining the two prefix orientations without checking sums | Theorem 5.2 uses a separate signed-sum proof. The translated theorem concerns one orientation. |
| Incorrect strict endpoints | Root intervals are half-open in pronic coordinates; (2.2) uses integrality and even F. |
| Requiring j prime for the P-sum move | Only j-2 must be a new prime there. Both must be new for either B-move. |
| Treating finite counts or density as a pointwise exclusion | Sections 7--8 state the remaining exceptional-prefix gap explicitly. |

Three parallel AI proof reviews separately examined: the signed transfer
and collision theorem; the exact decoder and its translated generalization;
and the finite Fourier concentration proof. No unresolved substantive proof error was identified after revision.
The decoder review required the explicit full-root hypothesis in the
statement of Lemma 1.1; its proof and applications already used that
hypothesis. It also verified Corollary 3.4 and supplied the simpler d=3 width bound
in Lemma 4.1 and stressed the full residual compatibility test. The
collision review supplied the sufficiency of the three moves.
The concentration review supplied the wider Fejer bandwidth and warned
against conditioning on a prefix while retaining the old bits as random.

These are proof reviews by AI within this conversation. All results remain
pending external review; no formal or human verification is asserted.

## 10. Sources and attribution

- **[R]** Repository manuscript, *Factorial zero runs, mixed prefixes and
  the signs of short roots*, 12 December 2026, Sections 3--4,
  [at main commit 5cd33a380926705e083a3addbebe7515b05ac389](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-zero-runs.md).
  The at-most-two theorem, necessary collision table and asymptotic
  concentration order are attributed to that manuscript. R3.83 was
  heuristic at the inspected base. Its finite sharpness example is
  not reverified here.
- **[C]** *Finite and infinite continuation of factorial roots*, R3.67--75,
  [at the same base](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/R-factorial-root-carries.md).
  Lemma 1.1 reproves the local precision used here. The related
  [root-transport manuscript](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/R-factorial-root-transport.md)
  records the earlier abc least-root bounds.
- **[A]** Christian Axler, *Effective estimates for some functions defined
  over primes*, Integers 24 (2024), A34,
  [journal PDF](https://math.colgate.edu/~integers/y34/y34.pdf),
  DOI 10.5281/zenodo.10943995. The journal PDF was opened and read at
  pp. 1 and 3, equations (1), (7), (8), for the classical prime number
  theorem used only after Corollary 7.2. No explicit computational
  threshold from that paper is used.

The new results are claimed relative to the inspected repository
manuscripts, not as a claim of literature priority. Shared indexes and
the claims database are left for the integrator. The sole repository
change in this conversation is this manuscript.

## 11. Final handoff and coordination

The completed contribution is the exact carry-and-residue reconstruction
of Section 2, the injectivity and exact compatibility counts of Section 3,
and the translated-interval refinement and sufficient collision moves of
Section 5. The manuscript also supplies a self-contained proof of the
previously provisional R3.83 multiplicity statement and an explicit finite
concentration estimate. It claims neither a new excluded Brown index nor
an unconditional finiteness theorem.

The first open gap and the precise sufficient next lemma are stated in
Section 8. An integrator can review this manuscript before updating R3.83
or creating claim entries for the reconstruction refinements. No status
promotion is requested on the strength of the internal AI reviews alone.

The final live reservation check found main still at the recorded base.
The latest distance-three collision and higher-intersection manuscripts
remain distinct from this work. The newly visible branch
research/web-even-reflection-norm-descent studies the degree-halving
reflection quotient of even factorial polynomials and relative norm
obstructions; its reservation was read and does not overlap this fixed-level
root-prefix reconstruction. Open pull requests were empty at the preceding
final audit. Only this manuscript is changed on research/web-R3.83.


---

## 12. Continuation: odd signed carries, longer lags, and Euclidean duality

**AI-authored mathematical deductions, pending independent review.**
13 December 2026. Continuation on the same branch from
8fdb0463cb186eb8a0a81f2259871e37d0d0be53; model tag gpt-6.2-sol-web.
The earlier manuscript and its review status are preserved. All new
arguments below are unconditional. No research program, Lean,
experiment, numerical enumeration, or counterexample search is used.

### 12.1 Main additions

Write
\[
 C=\sum_{h\ge0}\frac1{(2h)!}=\cosh 1,\qquad
 S_1=\sum_{h\ge0}\frac1{(2h+1)!}=\sinh 1,
\]
and define
\[
 \kappa_o=(C+1/2)/3,\qquad
 \kappa_3=(C+1)/3,\qquad
 \kappa_2=C-1/2 .
\tag{12.1}
\]
These are approximately 0.681, 0.848, and 1.043, respectively.
The exact definitions, not these approximations, enter the proofs.

As before take integers k>=5, t>=1, j=k+t+1>=9,
M=j!/4 and F=(j-1)!. A root means an odd integer r with
j! dividing r^2-1. An oriented prefix fixes r modulo k!;
an unoriented prefix identifies a residue with its negative.

The new results are:

- **MP.1 (odd carry rigidity).** With k>=kappa_o t!, every
  nonterminal collision of roots in one oriented prefix in an interval
  of length F, with largest active offset d>=4, has d=t and signed
  carry +1 or -1. With k>=kappa_3 t! the same holds for sums of two
  positive short roots with opposite prefixes. The terminal cases
  d<=3 are classified separately, including two small boundary levels.
- **MP.2 (extended multiplicity).** For k>=kappa_o t!, every oriented
  prefix has at most two roots in any half-open interval of length F.
  For k>=kappa_3 t!, every unoriented prefix has at most three positive
  roots below F. A triple has one explicitly described terminal-prime
  pattern and requires k+1<kappa_2 t!. In particular for
  k>=kappa_2 t!, the previous at-most-two R3.83 result holds with
  a substantially smaller sufficient lag constant than 8/3.
  No optimality or existence of a triple is claimed.
- **MP.3 (extended exact decoder).** The old reconstruction formula
  remains exact when its carry interval contains several integers.
  At k>=kappa_o t!, there are at most three carries and at most twelve
  candidate completions; at k>=kappa_2 t!, at most two carries and
  eight completions. The actual multiplicity bounds are stronger.
- **MP.4 (separation).** At k>=5t!/4, any distinct positive short
  roots sharing a prefix up to sign have the relevant difference or
  sum strictly exceeding F/8. In particular below F/16 the unoriented
  prefix map is injective.
- **MP.5 (exact overlap law).** Nested cutoff carries are rescaled
  reductions of one CRT quantity. This identifies which overlapping
  constraints are redundant, without a probabilistic model.
- **MP.6 (Euclidean duality).** The largest last partial quotient
  of the continued fractions of complementary unitary divisors of
  a modulus is exactly a floor transform of its least positive
  pronic root. A hypothetical Brown root specifies the penultimate
  convergent product and last partial quotient at every sufficiently
  large old modulus.
- **MP.7 (paired phase gluing).** For a suitable fixed old split,
  Brown's equation is equivalent to both complementary carry phases
  having odd canonical continued-fraction length and penultimate
  denominators whose product is the missing prime-power product.
  This is a pointwise necessary-and-sufficient criterion for that
  prefix, not a uniform exclusion of all prefixes.

These results improve the structure of the fixed-level reconstruction,
not the global count of Brown indices. No additional Brown index is
excluded. Local labels MP.1--7 are not registry entries.

## 13. Keep the signed carry, including its parity (MP.1)

### 13.1 Setup and general transfer

The conditions k>=kappa_o t!, k>=5 imply j<=2k:
for t<=3 this follows from k>=5; for t>=4 use
kappa_o>2/3 and (2/3)t!>=t+1. Every new prime is simple.

Let w be a positive integer divisible by U, the product of the
full old blocks of M, whose residues at the new primes belong
to {0,+1,-1}. Put
\[
 \xi=w/M,\quad
 \mathcal T=\{p\in\mathcal P:p\nmid w\},\quad
 w\equiv-\sigma_p\pmod p,\ \sigma_p\in\{+1,-1\}.
\]
In the following signed-transfer proof only, use the active rather
than full new-prime set:
\[
 Q_T=\prod_{p\in\mathcal T}p,\quad
 d=\max_{p\in\mathcal T}(j-p),\quad
 D=d!/\gcd(4,d!),\quad
 E=4\sum_{p\in\mathcal T}\frac{\sigma_p}{p(j-p)!},\quad
 A=DQ_T E.
\tag{13.1}
\]
If 0<xi<4/j, the active set is nonempty; otherwise M divides w.
All formulas use the active d and D. We never replace an active
denominator by the full-set denominator when using its parity.

The proof of (6.2) gives the exact integer
\[
 u=D(E-\xi)\in\mathbb Z,\qquad
 A\equiv uQ_T\pmod D,\qquad
 \xi=E-u/D .
\tag{13.2}
\]
Indeed M/Q_T divides w, and Wilson's theorem gives
\[
 Q_T\xi\equiv4\sigma_p(Q_T/p)((j-p)!)^{-1}\pmod p .
\]
Multiply by D, compare with A, and divide the resulting integer
divisibility by Q_T. This proves (13.2).

Conversely for any signed active subset and integer u satisfying
A congruent to u Q_T modulo D, the rational formula
\[
 w=(M/Q_T)(A-uQ_T)/D
\tag{13.3}
\]
is an integer divisible by M/Q_T, and at the active primes its
residues are exactly -sigma_p, by the same Wilson identity.
Thus (13.2) retains the exact arithmetic, not just a size bound.

### 13.2 The parity gain

Suppose d>=4. Then D=d!/4 is even. In
\[
 A=\sum_{p\in\mathcal T}\sigma_p
        \frac{d!}{(j-p)!}\frac{Q_T}{p}
\]
the term at the largest offset is odd and every other term is
even: all offsets have the same parity and so are at most d-2
unless maximal. As Q_T is odd, (13.2) gives
\[
                         \boxed{u\text{ is odd}.}
\tag{13.4}
\]
This is stronger than the nonvanishing of u used in the preceding
manuscript.

The following elementary estimates will be used:
\[
 37/24<C<3/2+5/96,\qquad
 7/6<S_1<7/6+1/100 .
\tag{13.5}
\]
For C bound the entire tail starting at 4! by (1/24)/(1-1/5).
For S_1 bound the entire tail starting at 5! by
(1/120)/(1-1/6). The strict lower bounds keep the first
nonzero additional terms. They give
\[
 0<C-1<\kappa_o,\qquad
 S_1-1/2<\kappa_o,\qquad
 \kappa_o<\kappa_3<\kappa_2,\qquad 2/3<\kappa_o.
\tag{13.6}
\]
For example S_1-1/2<203/300<49/72<kappa_o.
No numerical evaluation of factorial candidates is involved.

Write C_par=C for even d and C_par=S_1 for odd d. With
0<xi<a/j, where a=2 or 4, (13.1)--(13.2) give
\[
 |u|<\frac{d!}{k+1}(C_{\rm par}+a/4).
\tag{13.7}
\]
For a=2 assume k>=kappa_o t!, and for a=4 assume
k>=kappa_3 t!. In both cases (13.7) gives |u|<3.
By (13.4) we obtain u=+1 or -1.

If d<t, then d!<=t!/t and (13.7) improves to |u|<3/t<1,
since t>=5. This is impossible. Hence
\[
                    \boxed{d=t,\quad p_*=k+1\text{ prime}.}
\tag{13.8}
\]
In particular the largest possible new offset must actually be
active. A composite k+1, or odd k, rules out all these nonterminal
collisions.

### 13.3 The terminal-prime constraint

Let L be the odd member of {d-1,d}; it is at least 3.
Every active prime exceeds L. Modulo L, all but the maximal-offset
term of A vanish, since their factorial ratio contains d(d-1).
Also L divides D. Cancelling the unit Q_T/p_* gives
\[
             u p_*\equiv\sigma_*\pmod L,\qquad
             p_*\equiv u\sigma_*\in\{+1,-1\}\pmod L .
\tag{13.9}
\]
This cancellation does not require L prime.

If d is even, j is odd, L=d-1. There are two possible types:

- **Type A:** p_* congruent to +1 modulo d-1; then j-2 is a
  multiple of d-1 greater than d-1, hence composite. Offset 2
  is unavailable.
- **Type B:** p_* congruent to -1 modulo d-1; then j is a
  multiple of d-1 greater than d-1, hence composite. Offset 0
  is unavailable.

They are mutually exclusive at fixed j,k,t. If p_* is congruent
to neither sign, the collision is impossible.

For a=2, every type A collision must use the prime j (offset 0);
every type B collision must use j-2 (offset 2). Indeed if the only
remaining endpoint is also inactive, then
\[
 |u|<\frac{d!}{k+1}\left(\frac12+C-\frac32\right)
     =\frac{d!}{k+1}(C-1)<1,
\]
by (13.6), impossible.

In type B for either a=2 or a=4 under the respective hypotheses,
u=+1 is impossible: offset 0 is absent and
\[
 u<D E\le (C-1)d!/(k+1)<1.
\]
Thus u=-1 and sigma_*=+1. For a=2 the required sign at offset 2
is sigma_(j-2)=-1. If not, the negative part of E is bounded
by the tail with offsets at least 4, and
\[
 1=D(\xi-E)<(C-1)d!/(k+1)<1.
\tag{13.10}
\]
For type A with a=2, the endpoint sign equals u: if u=+1 a
positive offset 0 is required, and if u=-1 a negative offset 0
is required. These follow by bounding the positive or negative
part of E by the same tail if its dominant sign is absent.

If d is odd, j is even. In (13.9) take L=d. For a=2, the
prime j-1 (offset 1) must be active: otherwise
\[
 |u|<(S_1-1/2)d!/(k+1)<1 .
\tag{13.11}
\]
Thus any high-offset oriented collision differs at this same
prime. Also p_* congruent to +1 modulo d would make j-1 composite,
so such an oriented collision requires p_* congruent to -1 modulo d.
For a=4 we do not assert that offset 1 must always be active
in this wider range.

### 13.4 Strengthen the sum regime when k>=kappa_2 t!

For even d, the positive carry is excluded in both types,
since with one endpoint absent
\[
 DE\le (C-1/2)d!/(k+1)<1.
\]
Therefore u=-1. In type A, offset 0 must be active and negative.
Otherwise
\[
 1=D(\xi-E)<(1+C-3/2)d!/(k+1)
              =\kappa_2 d!/(k+1)<1 .
\]
For type B a difference (a=2) is now impossible, because
\[
 1=D(\xi-E)<(1/2+C-1)d!/(k+1)<1.
\]
This uses the exact threshold kappa_2 rather than the preliminary
constant (1+C)/2. We will also derive the unsigned bound directly
from the three-root condition in Section 14.

### 13.5 Terminal offsets, including the small boundary exceptions

For 0<xi<4/j and d<=2 the elementary estimates of Lemma 6.1
still force u=0, independently of the improved lag constants.
At d=2 with j>=11 use 8/j+2/(j-2)<=94/99; at j=9
offset 0 is absent. At d<=1 use 4/j+4/(j-1)<1.
The possible positive values of xi are
\[
 \frac{2}{j-2},\qquad \frac4j-\frac2{j-2}.
\tag{13.12}
\]
The first requires only the active prime j-2, with sign +1,
and is possible for sums but not differences of size <F.
The second requires both endpoint primes with signs +1 at j,
-1 at j-2. These are exactly the earlier P and B collisions
after multiplying by 2M. In particular there is no terminal
collision when j is even.

For d=3, j is even, D=3, and the offset-3 prime is active.
For j>=28 the old inequality
4/28+4/27+2/75<1/3 applies. For even 22<=j<28
one of the two possible offsets is unavailable by 21=3*7
and 25=5^2; when offset 3 is active it is alone, and
4/22+2/57<1/3 suffices. A zero carry is impossible modulo 3
since the maximal-offset coefficient is a unit modulo 3.
For the remaining j>=10 with d=3, the following symbolic
boundary treatment gives the complete cases, not a search.
When j=12 or 18 the offset-3 number is composite.
At j=10 and 16 the offset-1 numbers 9 and 15 are composite.
At j=16 the bound 4/16+2/39<1/3 rules it out.
At j=10, |u|<2 and 3-adic compatibility gives
u=-sigma_* (the active prime is 7), making
xi=sigma_*(2/21+1/3)=sigma_* 3/7, which is outside (0,4/j).

The only exceptional levels are j=14 and j=20. In either,
the active offset-3 prime p_* is 2 modulo 3 and |u|<2;
therefore u=sigma_*. Write a=4/(j-1), b=1/3-2/(3(j-3)).
With optional offset 1, the expression for xi is
sigma_1 a - sigma_* b (omit the first term if inactive).
At j=14, a=4/13,b=3/11, so the possibilities in (0,2/7) are
\[
 \xi=5/143\quad(\sigma_1=\sigma_*=+1),\qquad
 \xi=3/11\quad(\sigma_*=-1,\ \text{offset 1 inactive}).
\]
Indeed a-b=5/143, a+b>2/7 and a>b. At j=20,
a=4/19,b=5/17, so b>4/j, b-a=27/323
and a+b>4/j; the only allowed xi is 27/323
with both signs negative. These rational comparisons cover all
signs, including a missing offset 1.

Under the stated lag hypotheses d=3 at these levels requires
t=3, hence k=10 or 16. For t>=4,
k>=kappa_o t!>16 already implies j>=22.
The corresponding possible positive root differences or sums
2M xi, in units of F, are
\[
\begin{array}{c|c|c}
j&\text{difference (<F)}&\text{sum (<2F)}\\ \hline
14&35/143&35/143\ \text{or}\ 21/11\\
20&270/323&270/323 .
\end{array}
\tag{13.13}
\]
In particular the lone-offset sum at j=14 must not be discarded
by applying a difference bound to it. This is only a list of
necessary collision magnitudes, not a finite root-existence test.
The exact compatibility condition (13.2) is retained throughout.

## 14. Longer-lag prefix multiplicity and the only possible triple (MP.2)

### 14.1 Oriented intervals

Assume k>=kappa_o t!. Consider any half-open real interval for r
of length F, with one fixed oriented prefix. For a pair s<r,
w=(r-s)/2 satisfies 0<xi<2/j and the old-block divisibility and
new-prime signed conditions by Lemma 1.1. This holds for arbitrary
translated intervals, not just positive r.

If any pair has d>=4, (13.8) forces the same p_*=k+1 at all
such collisions. If j is odd, (13.9) makes one of j and j-2
composite, so the other must be an active prime in every
difference. The terminal difference B is impossible because it
would require both primes. Type A and B cannot coexist.
If j is even, every high-offset difference uses j-1 by
(13.11), and no terminal difference is possible. The exceptional
levels 14 and 20 cannot coexist with an active offset at least 4
under these hypotheses. Thus in every high-offset case there
is one common prime at which every pair of roots has opposite
signs. Only two roots are possible.

If no pair has d>=4, all differences have one fixed positive
size, B or the exceptional difference of (13.13), or no pair
is possible. Three ordered real numbers cannot have all
pairwise differences equal to the same positive number. This
proves
\[
 \boxed{k\ge\kappa_o t!\quad\Longrightarrow\quad
       \text{at most two roots per oriented prefix in length }F.}
\tag{14.1}
\]

### 14.2 Positive short roots up to sign

Assume k>=kappa_3 t!, and restrict to 1<=r<F. The prefix and
its negative are distinct since they are units modulo k!>2.
By (14.1) at most two roots occur in each orientation.

For opposite orientations use w=(r+s)/2, giving 0<xi<4/j.
It satisfies exactly the same old-block hypothesis.
Suppose a triple exists. Choose two roots s<r in one
orientation and z in the opposite orientation; their
two positive sums differ by r-s.

If the same-orientation difference is terminal, then j and
j-2 must both be prime. Nonterminal collisions cannot occur
at this j,k,t by the mutually exclusive composite conclusions
of (13.9); d=3 is not possible for odd j. The possible sums
are B and P, whose difference P-B=4F/(j-2) is strictly
less than B for j>=9. A triple is impossible.
At j=14 or 20 only the magnitudes (13.13) occur.
At 14 the difference between the two possible sums is
(238/143)F, not (35/143)F; at 20 there is just one possible
sum. Again a triple is impossible.

Otherwise r-s has high active offset d=t. At p_*=k+1 the
two roots have opposite signs; one of the two sums involving z
is active there and the other is inactive there. The inactive
sum cannot have any high active offset by (13.8). It must be
terminal, since the small d=3 exceptions cannot coexist.
For even j no terminal sum exists. For odd j in type A,
j-2 is composite, so no terminal sum exists either.
Therefore any triple is necessarily type B: j composite,
j-2 prime, p_* prime, t even, p_* congruent to -1 modulo t-1.

In type B the same-orientation difference has u=-1,
sigma_*=+1 and sigma_(j-2)=-1 by Section 13.3. Consequently
\[
\begin{array}{c|cc}
 &p_*&j-2\\ \hline
s&+1&-1\\
r&-1&+1
\end{array}
\tag{14.2}
\]
where the entries denote residues of the roots, not carries.
The terminal sum P must have both roots negative at j-2.
It must therefore be s+z=P, with z negative at j-2;
at p_* the inactive sum forces z negative there as well.
The other sum r+z has p_* active, with u=-1, sigma_*=+1,
and offset 2 inactive. Both offsets 0 and 2 are thus absent
from that sum. Its carry identity gives
\[
 1=D(\xi-E)<(1+C-3/2)t!/(k+1)
           =\kappa_2 t!/(k+1).
\tag{14.3}
\]
In particular
\[
 \boxed{\text{a triple requires }k+1<\kappa_2 t!.}
\tag{14.4}
\]
This is a necessary condition; we have not shown that any
such triple occurs for an actual factorial prefix.

There cannot be four roots. If s<r and z<w are two roots
in each orientation, both differences must be type B
as just proved, with the same terminal signs (14.2).
The two smaller roots s,z both have sign +1 at p_*,
so their sum has maximal active offset t with sigma_*=-1.
As p_* is -1 modulo t-1, (13.9) then forces u=+1.
Type B never permits this carry, a contradiction.

Combining these arguments yields
\[
 \boxed{\begin{aligned}
 k\ge\kappa_3 t! &\implies
   \text{at most three positive short roots per unoriented prefix},\\
 k\ge\kappa_2 t! &\implies
   \text{at most two positive short roots per unoriented prefix}.
 \end{aligned}}
\tag{14.5}
\]
More precisely the second bound holds already under
k>=kappa_3 t! and k+1>=kappa_2 t!.
The possible three-root configuration satisfies
s+z=P and r+z=P+(r-s) together with (14.2), (14.3).
The formulas (13.2)--(13.3) and full signs must still hold.
No triple existence or sharpness claim is made.

The reduction from 8/3 to kappa_2 in the at-most-two
theorem is a genuine strengthening of R3.83.
The narrower collision list of the original theorem is NOT
claimed unchanged in this extended parameter range.

## 15. Decoder width and separation (MP.3--4)

### 15.1 Keep several possible carries

Return to the full new-prime set P and its full-set D,
A(S), E(S), beta from Sections 1--3 of the original manuscript.
For any real c and positive delta the exact equivalence
(2.5)--(2.6) is valid with ALL integers u in (2.4).
The proof of that equivalence never required a unique carry.
The width condition was used only to bound the number of
integers u to one.

For each u, Theorem 3.1 still recovers the high-offset
subset uniquely from uQ modulo D. At most four choices
of low-offset primes remain. The compatible residue count
and periodicity of Corollary 3.4 are unchanged.

Take delta=2/j. For full-set d>=4 the length of (2.4)
is bounded by
\[
 D(E_*+2/j)<(C+1/2)d!/(k+1).
\tag{15.1}
\]
For d<=2 the bound of Lemma 4.1 remains <1.
For d=3 at the small level j=10 only offset 3 is available
and the length is at most 3(2/10+2/21)<1;
at j=12 offset 3 is unavailable; at j>=14 the general bound
3(4/(j-1)+2/(3(j-3))+2/j)<2 suffices, as seen at j=14
and by monotonicity. An empty new set causes no exception.
These bounds also hold in translated intervals.

For k>=kappa_o t!, (15.1) is strictly less than 3;
for k>=kappa_2 t! it is strictly less than 2 because C>3/2.
A half-open interval of length <3 (respectively <2)
contains at most three (respectively two) integers.
Consequently the exact decoder requires at most twelve
(respectively eight) algebraic candidates before the height
test. No computational enumeration was performed.
The actual oriented fiber bound is two by (14.1);
the candidate count is not asserted to be sharp.

### 15.2 A positive separation margin

Assume the stronger k>=5t!/4. It implies both previous
lag hypotheses. For d>=4, u=+1 is impossible in either
even type by the missing endpoint, and for odd d by
DE<S_1 d!/(k+1)<1. Hence u=-1.
For even d, the absolute negative part of E is bounded
by 4(C-1/2)/(k+1); for odd d it is bounded by
4S_1/(k+1). Since S_1>C-1/2 (their difference is
1/2-exp(-1)>0), either way
\[
 \frac{2M\xi}{F}=\frac{j\xi}{2}
 \ge 2j\left(\frac1{d!}-\frac{S_1}{k+1}\right)
 > 2(5/4-S_1)>1/8 .
\tag{15.2}
\]
The last strict inequality follows from S_1<7/6+1/100.
For d<=2 both B/F and P/F exceed 1/8 for j>=9.
All exceptional magnitudes (13.13) also exceed 1/8.
Therefore for same-oriented pairs the difference exceeds F/8,
and for opposite-oriented positive short pairs their sum
exceeds F/8. The unoriented-prefix map is injective on
1<=r<=F/16, and the oriented map on any interval of length F/8.
The theorem is a pointwise separation of roots sharing a
prefix, not a lower bound on every nontrivial root.
For example, comparing a root with 1 requires its prefix
to be the global sign prefix, and says nothing about
arbitrary mixed prefixes.

## 16. Exact compatibility across overlapping cutoffs (MP.5)

The preceding work proposed combining several overlapping carry
restrictions to obtain a pointwise contradiction. Here is an exact
description of the redundancy that such a strategy must overcome.

Let M be any positive integer, Q a unitary divisor (a divisor
coprime to M/Q), U=M/Q, and x an integer with
M dividing x(x+1), 0<=x<U. Let
\[
 0\le v_Q<U,\quad v_Q Q\equiv x\pmod U,\quad
 h_Q=(v_Q Q-x)/U,\quad \beta_Q=v_Q/U .
\]
Assume U>1 for the prefix interpretation. Then
\[
 \boxed{0\le h_Q<Q,\qquad
        h_Q\equiv-x U^{-1}\pmod Q,\qquad
        \beta_Q=x/M+h_Q/Q.}
\tag{16.1}
\]
For Q=1 the residue h_Q is zero. The bounds follow because
v_Q Q is in [0,M) and x is in [0,U); an integral quotient
of their difference is nonnegative and less than Q.
The congruence follows by reduction modulo Q. Since x has
residue 0 or -1 on every complete block of Q, h_Q is uniquely
fixed by the tail sign choices, independently of the
particular old signs. In particular for all formal tail
sign choices there are exactly 2^omega(Q) possible residues
h_Q; this statement does not say every choice admits a root
of the required height.

For the Wilson tail of the original manuscript, Section 2's
carry satisfies
\[
                         uQ= A(S)+D h_Q .
\tag{16.2}
\]
This follows from comparing (2.8) and (16.1). The congruence
modulo D in the exact decoder is automatic for the u defined
by (16.2) from a genuine h_Q and its tail signs. Conversely
for prescribed old prefix v_Q, a small root 0<=x<U has
h_Q=floor(v_Q Q/U)=floor(Q beta_Q) and
x=v_Q Q-h_Q U. The full new-prime test is that h_Q U is
0 or 1 modulo each full block of Q. These are equivalent
descriptions, not independent tests.

For nested removed-block products Q_1=R Q_2 with corresponding
U_2=R U_1, suppose x<U_1. Because R is coprime to Q_2,
(16.1) gives
\[
 h_{Q_1}\equiv R h_{Q_2}\pmod{Q_2},\qquad
 \beta_{Q_1}-\beta_{Q_2}
       =\frac{h_{Q_1}-R h_{Q_2}}{R Q_2}\in R^{-1}\mathbb Z .
\tag{16.3}
\]
Thus h at the largest Q determines the smaller carries by
multiplication by R^{-1} and canonical reduction.
For any nested family containing a largest removed product,
the vector of formal tail carries consistent with these
CRT signs and the reduction laws has exactly as many choices
as the tail signs of that largest product: 2^omega(Q_max).
The assertion concerns formal carries prior to imposing the
old phase and height. It follows in both directions from
(16.1): choose signs at the largest Q, restrict them to
each smaller Q, and the canonical residues are forced.
Distinct largest sign words give distinct largest residues.

Consequently, treating the different cutoff congruences as
independent restrictions would overcount the information.
The real issue is the closeness of the actual old phase
beta_Q to this particular rational h_Q/Q, simultaneously with
the exact numerator condition at Brown height. We next turn
that condition into a pair of rational continued-fraction
certificates.

## 17. The least-root problem as a last-quotient problem (MP.6)

All continued fractions in Sections 17--18 are *ordinary finite
rational continued fractions*, with final partial quotient at
least 2. They are not the continued fractions of quadratic
irrationals in the separate Pell-period investigation A6.109.
The elementary recurrences and determinant identity are included
so no external analytic estimate is needed.

### 17.1 A finite duality for arbitrary moduli

Let U>=6 have at least two distinct prime divisors. A proper
unitary split is U=AB, gcd(A,B)=1, A,B>1. Define
\[
 \rho(U)=\min\{x\ge1:U\mid x(x+1)\},\qquad
 L(U)=\max_{\substack{AB=U,\ (A,B)=1\\A,B>1}}
          \text{last canonical CF quotient of }A/B .
\tag{17.1}
\]
The maximum is finite; the set of splits is nonempty.
Then
\[
                       \boxed{L(U)=\left\lfloor
                                  \frac U{\rho(U)+1}
                                      \right\rfloor .}
\tag{17.2}
\]
In particular
\[
 \frac{U}{L(U)+1}-1<\rho(U)\le \frac{U}{L(U)}-1.
\tag{17.3}
\]

**Proof.** For a reduced positive noninteger A/B write its
canonical continued fraction [a_0;...;a_s] with a_s>=2 and
s>=1. Define the convergents p_i/q_i by
p_(-2)=0,p_(-1)=1,q_(-2)=1,q_(-1)=0 and
p_i=a_i p_(i-1)+p_(i-2), q_i=a_i q_(i-1)+q_(i-2).
Induction gives
p_i q_(i-1)-q_i p_(i-1)=(-1)^(i-1).
For the penultimate convergent p/q, therefore
B p-A q=(-1)^s. Reciprocal A/B -> B/A either inserts or
removes the initial zero, flips s parity, and preserves the
last quotient. Because A,B>1 no integer case is involved.

Choose the even-s orientation. Then s>=2,
\[
                 A q+1=B p .
\tag{17.4}
\]
The penultimate denominator q is strictly less than B/2:
B=a_s q+q_(s-2), with a_s>=2 and q_(s-2)>=1.
The two nontrivial CRT roots associated with the unordered
split are x=A q and U-1-x. The former lies strictly below U/2
and is the smaller one. The only possible ambiguity for odd U
would be x=(U-1)/2, which is not a root since
4x(x+1)=U^2-1; the analogous ambiguity cannot occur for even U.
Every nontrivial root is so obtained by assigning each full
prime-power block to x or x+1. The roots 0 and U-1 do not
affect the least positive root when a proper split exists.

The recurrence also gives A=a_s p+p_(s-2), with
0<=p_(s-2)<p (for s=2 use p_1=a_1 p_0+1; for s>=4
use positivity of the earlier numerators).
Hence the last quotient for the even orientation is
\[
 a_s=\lfloor A/p\rfloor
     =\lfloor U/(B p)\rfloor
     =\lfloor U/(x+1)\rfloor.
\tag{17.5}
\]
Maximizing this decreasing function of the smaller root
over all proper splits proves (17.2). Rearrangement proves
(17.3), including the strict lower endpoint. QED.

For every positive root x of U-divisibility, x>=rho(U),
and (17.3) gives x+1>U/(L(U)+1).
The full-modulus exact Brocard test is
\[
        \boxed{M=n!/4\text{ is pronic}
                      \ \Longleftrightarrow\
                      L(M)\ge\sqrt{M/2}}\qquad(n\ge4).
\tag{17.6}
\]
Indeed if M=rho(rho+1), then L=rho>=sqrt(M/2).
If the least positive root has multiplier at least two,
rho+1>sqrt(2M), so L<sqrt(M/2). Conversely multiplier
one is exactly the pronic equation. This is an exact
reformulation, not an independent proof of the inequality's
failure at large n.

### 17.2 The penultimate product retains the multiplier

More generally let M=UQ with Q coprime to U. Put
\[
                  x_*=(\sqrt{4M+1}-1)/2.
\]
Assume U>2(x_*+1). If a Brown solution exists, its
positive pronic root x=x_* is less than U/2 and x+1<U/2.
Its old split U=AB is proper: A=1 would imply U divides x+1,
and B=1 would imply U divides x. Orient so A divides x and
B divides x+1. By the preceding proof it is the even-s
orientation. The penultimate p/q is exactly
\[
             q=x/A,\qquad p=(x+1)/B,\qquad pq=Q.
\tag{17.7}
\]
Conversely for ANY proper split in the even-s orientation,
if its penultimate product is Q, (17.4) gives
x(x+1)=ABpq=M. The upper-height assumption is needed only
to guarantee that a genuine solution occurs in the smaller
orientation, not for this sufficient direction.

More generally for a positive congruence root in the
smaller orientation, J=x(x+1)/U=pq is its full multiplier
relative to U. If M divides x(x+1), then J=Q times its
multiplier relative to M. The last quotient is
\[
 a_s=\lfloor U/(x+1)\rfloor=\lfloor x/J\rfloor.
\tag{17.8}
\]
Thus at a Brown solution the exact terminal quotient is
a_s=floor(x_*/Q), independent of the choice of old support
with that Q. In particular every such prefix must contain
a penultimate numerator and denominator supported entirely
on the omitted prime-power blocks, in full, and a very
large terminal quotient. When Q is squarefree the two
penultimate coordinates are squarefree and coprime.
The exact remainder x-a_s Q is the nonnegative residue of x
modulo Q; using (17.4) gives
\[
 U=Q a_s^2+(2r_0+1)a_s+r_0(r_0+1)/Q,\qquad
 r_0=x\bmod Q .
\tag{17.9}
\]
The constant term is integral because Q divides x(x+1).
Nested removed moduli Q_1=RQ_2 give
a_(s,1)=floor(a_(s,2)/R) for the Brown terminal quotients.
This is ordinary floor division, not a new independent
restriction across the cutoffs.

### 17.3 Height scale and a precise sufficient target

For M=n!/4 take U_n to be the product of its full prime
blocks with primes through n/2, and Q_n=M/U_n. For n>=4
the omitted primes have exponent one. A simple elementary
bound gives log Q_n=O(n): the product of primes k<p<=2k
divides binomial(2k,k)<=4^k, and covering primes by
dyadic ranges bounds their log sum by O(n).
Also integral comparison gives log M=n log n+O(n).
Consequently U_n>2(x_*+1) for all sufficiently large n,
and uniformly for any larger initial-prime cutoff.
At a Brown solution the terminal quotient in (17.8) is
\[
     \left\lfloor x_*/Q_n\right\rfloor
       =\sqrt{M}/Q_n+O(1),
 \qquad \log(\sqrt M/Q_n)=\tfrac12 n\log n+O(n).
\tag{17.10}
\]
The equality with the explicit integer uses no asymptotic
approximation; the last display merely describes its scale.

A sufficient, still unproved, next lemma in Euclidean terms is:
for some fixed 0<epsilon<1/2 and all sufficiently large n,
\[
                       L(U_n)\le U_n^{1/2-\epsilon}.
\tag{17.11}
\]
By (17.3), every positive root of M-divisibility would then have
x+1>U_n/(1+L(U_n))>=U_n^(1/2+epsilon)/2.
Since U_n=M exp(-O(n)), this implies, for any fixed
0<eta<epsilon and all sufficiently large n,
\[
                             x/M\ge M^{-1/2+\eta}.
\]
This is the earlier Section 8 target. Thus (17.11) would
prove unconditional finiteness, although not classification
without an effective threshold. It asks for a uniform bound
on one terminal Euclidean quotient of every ratio of
complementary prime-power products, not for the behavior
of typical splits. No such bound is proved here.

## 18. Complementary carry phases and a paired Farey test (MP.7)

The duality above works directly with the two inherited factor
products. There is a related exact certificate that uses
the original decoder's phase beta itself.

Fix a proper unitary split U=AB of an old modulus, M=UQ
with gcd(U,Q)=1. Let z be the canonical integer
in [0,U) congruent to 0 modulo A and -1 modulo B.
For y=z+1 reduced modulo U, define two normalized phases
\[
 \beta_-=\frac{v_-}{U},\quad v_-Q\equiv z\pmod U,\qquad
 \beta_+=\frac{v_+}{U},\quad v_+Q\equiv z+1\pmod U,
 \quad 0\le v_\pm<U .
\tag{18.1}
\]
The first phase is exactly the beta of Section 2, and the
second tracks x+1, the complementary factor, rather than
negating an integer and losing one unit. Both have strictly
positive reduced numerators, and their reduced denominators
are B and A, respectively. Indeed gcd(v_-,U)=A and
gcd(v_+,U)=B by CRT and invertibility of Q. Write
\[
                 \beta_-=a/B,\qquad \beta_+=b/A
\tag{18.2}
\]
in lowest terms, with 0<a<B, 0<b<A.

### 18.1 The exact paired criterion

Assume A,B>2Q. Then the prescribed split extends to a
Brown solution if and only if both canonical rational
continued fractions of beta_- and beta_+ have ODD length
index s (that is, odd s in [a_0;...;a_s]), and the product
of their penultimate denominators equals Q.

**Necessity.** A Brown solution respecting this split has
x=A c, x+1=B d with positive integers cd=Q, gcd(c,d)=1.
Both x and x+1 are less than U/2, by the assumed A,B>2Q.
Apply (16.1) separately to x and x+1 (the arithmetic
of that identity uses only their height and invertibility
of Q; the complementary factor has residues 0 or +1).
Their canonical rational tail corrections are
h_-/Q and h_+/Q. From (16.1) and the full block assignments,
gcd(h_-,Q)=c and gcd(h_+,Q)=d. These equalities retain full
exponents and hold also at Q=1, where both gcds are 1.
Write these two fractions in lowest terms as H_-/d and H_+/c.
The exact Brown equality gives
\[
 \boxed{
 \frac aB-\frac{H_-}{d}=\frac1{B d},\qquad
 \frac bA-\frac{H_+}{c}=\frac1{A c}.}
\tag{18.3}
\]
In particular a d-B H_-=1 and b c-A H_+=1.

For a reduced fraction a/B with B>1, the penultimate
convergent of its canonical expansion has denominator
at most B/2 and determinant sign (-1)^(s-1) in the order
a q-B p. All integer pairs H,d with a d-B H=1
and 0<d<B are unique: subtract the equations to see
B divides the denominator difference. The pair is the
penultimate convergent if the sign is +1, and its
complement (a-p,B-q) otherwise. Since d<=Q<B/2,
the complement is impossible. Thus s is odd and the
penultimate denominator is exactly d. The case of
penultimate numerator zero is allowed (beta=1/B and
d=1); canonical [0;B] has odd s. Apply the same reasoning
to the other phase to recover c. This proves necessity.

**Sufficiency.** Suppose the two penultimate denominators
are d and c, with cd=Q and both indices odd.
Their penultimate fractions have determinant +1 as in
(18.3), with integer numerators H_-,H_+. Define
\[
 x=M(\beta_--H_-/d)=A c,\qquad
 y=M(\beta_+-H_+/c)=B d .
\]
The right expressions are positive integers.
The first representations and d,c dividing Q imply
x congruent to z modulo U and y congruent to z+1
modulo U by (18.1). Since A,B>2Q and c,d<=Q,
both x and y lie strictly below U/2. Thus y-x-1
is divisible by U and has absolute value <U;
it must be zero. Consequently
x(x+1)=xy=ABcd=M. This proves the exact equivalence,
without assuming independence of the two phase tests.

For the upper-half removed prime band of Section 17.3,
the size hypothesis A,B>2Q holds at any sufficiently large
hypothetical Brown index: A=x/c>=x/Q and
B=(x+1)/d> x/Q, while x/Q^2 tends to infinity since
log Q=O(n) and log x=(1/2)n log n+O(n).
Hence this paired criterion is a uniform necessary condition
for every hypothetical solution at that cutoff, and an exact
sufficient certificate for each fixed split meeting the
explicit size hypothesis.

### 18.2 Two terminal digits encode the split size

At a solution under the hypotheses of Section 18.1 let
lambda_-,lambda_+ be the last canonical quotients of the two
phases. Since their canonical indices are odd, the preceding
denominator is strictly smaller than the penultimate
denominator, even when the latter equals one: for s=1 use
q_(-1)=0, for s>=3 use strict growth after q_1.
By the continued-fraction recurrence,
\[
 \lambda_-=\lfloor B/d\rfloor
           =\lfloor (x+1)/d^2\rfloor,\qquad
 \lambda_+=\lfloor A/c\rfloor
           =\lfloor x/c^2\rfloor .
\tag{18.4}
\]
In particular
\[
 \lambda_-\lambda_+\le U/Q
       <(\lambda_-+1)(\lambda_++1),\qquad
 \max(\lambda_-,\lambda_+)\ge\lfloor\sqrt{U/Q}\rfloor .
\tag{18.5}
\]
This supplies a second pointwise necessary condition in the
actual Wilson phase coordinates. The two large terminal digits
cannot both be small at a Brown solution. Their product is
controlled by the missing-factor mass, not a random-phase law.

The two phases are not independent. If a_Q is the inverse
of Q modulo U in [1,U-1] and J=(Q a_Q-1)/U, then
\[
 \beta_+-\beta_-\equiv a_Q/U=J/Q+1/M\pmod 1 .
\tag{18.6}
\]
Here 0<=J<Q and J U congruent to -1 modulo Q (Q=1
gives J=0). At a Brown solution (18.3) and (18.6) imply
\[
              H_+/c-H_-/d\equiv J/Q\pmod1 .
\tag{18.7}
\]
For any given complementary unitary tail split c d=Q,
this last congruence determines the two reduced rational
residues H_- mod d and H_+ mod c uniquely: multiply by Q
and use CRT. This is the tail information already in
(16.1), not two new independent arithmetic filters.
The genuinely missing statement is that the old phase
fractions (18.2), tied to the factorial block products,
cannot have the required Farey-adjacent approximants.

## 19. Proof audit, limitations, and integration handoff

### 19.1 What changed

The odd-carry observation (13.4) is the reason for the
improved constants. It prevents carries of absolute value 2,
and allows a width budget of almost three instead of one.
The largest active offset is forced to be exactly t; (13.9)
then decides which endpoint number must be composite.
This proof yields a strictly wider at-most-two multiplicity
range, not a new excluded value of n.

The exceptional d=3 cases were checked by algebraic boundary
inequalities, not a search. In particular at j=14 the
single active offset 3 can contribute the larger sum
21F/11, which would be wrongly omitted if the difference
bound were imposed on sums. The two exceptional magnitudes
have no compatible difference of the required size for
a triple. The previous examples are not recomputed.

At the wider unsigned threshold, a type B triple is only
a necessary possibility, with the explicit signs in (14.2)
and forced terminal sum P. We neither assert realizability
nor exclude it by an unjustified generic argument. The
same-orientation sign condition and the loss of the maximal
active prime in one sum are both essential.

The multi-carry decoder uses the full-set D, while the
collision proofs use the active-set D. Confusing them
would invalidate the odd-carry conclusion. The exact
compatibility congruence remains mandatory for every
candidate. The phase width <3 or <2 is strict.

The overlap law identifies precisely why merely adding
nested congruences cannot supply extra independent
information. This statement is conditional on the common
height x<U_min for the normalized phases. Formal carry
vectors are not counted as actual small-root vectors.

In Euclidean duality, canonical CF index parity is the
parity of s in [a_0;...;a_s], not the number s+1 of
entries. For the old product ratio, reciprocal orientation
changes that parity; the smaller CRT root uses even s.
For the carry phases in (18.3) the positive determinant
requires odd s. These are different conventions because
the determinant is written in a different order. The
last quotient in (17.8) is floor(x/J), not always
floor((x+1)/J): the latter can fail when q=1.
For the phase ratios (18.4) the odd-index hypothesis
justifies using denominator ratios and handles s=1
with penultimate numerator zero. The inequalities (18.5)
are floor bounds, not asymptotic equalities.
The paired test requires A,B>2Q and does not silently
assume these inequalities for arbitrary old splits.

All new arguments have been checked by same-author
symbolic review. No fresh independent referee or proof
assistant has been used in this continuation. The
earlier internal AI reviews apply to the earlier results,
not automatically to MP.1--7. All new claims remain
pending independent review.

### 19.2 First gap and next lemma

The first missing pointwise step remains the uniform
exclusion of the actual old phases at Brown height.
The new exact formulation is (18.3), or the pair of
canonical penultimate denominators in Section 18.1.
Equivalently, for the old product ratio one can try
to exclude penultimate products Q in (17.7).
A sufficient quantitative next lemma is (17.11):
uniformly bound the last Euclidean quotient for every
proper unitary split of the product of full prime
blocks through n/2. This would prove the earlier
positive-power height improvement. A weaker sufficient
target would only exclude the simultaneous odd-index
phase condition with denominator product Q at each
large factorial index. No such uniform estimate is
proved; a proof only for most splits would not suffice.

Neither multiplicity nor a comparison of carries at
nested cutoffs prevents one exceptional mixed prefix.
The structural results therefore sharpen the search
for a proof but do not establish finiteness or a new
finite exclusion range. No computational search has
been substituted for this gap.

### 19.3 References and scope

All new lemmas are self-contained elementary arithmetic
and continued-fraction deductions. The classical
continued-fraction recurrences and determinant identity
are proved in Section 17; the prime product bound uses
the central binomial coefficient. No new external
theorem is used. Previous verified references remain
in Section 10. For comparison, the following repository
sources were read at the original main base:

- [R3.82--83 and their signed transfer](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/docs/research/2026-12-12-zero-runs.md),
  Sections 3--4. Their short-lag collision theorem is
  the baseline refined here.
- [R3.19--24, factorial prime-prefix least roots](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/R-prime-prefix-roots.md).
  In particular its modular-inverse target on a fixed
  split is related to (17.2); we do not claim priority
  for the general CRT/Bezout connection. The novel
  statements here are the explicit last-quotient duality
  and paired carry-phase equivalence relative to the
  inspected manuscripts.
- [R3 and R4 unit-shift models](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/R-unit-shift-models.md)
  for the multiplier and prefix transport framework;
  [A-arithmetic](https://github.com/glorpware/brocard-problem/blob/5cd33a380926705e083a3addbebe7515b05ac389/branches/A-arithmetic.md)
  for the unitary partition model.

The new proofs concern fixed-level modular-root fibers,
rational CRT phases, and Euclidean quotients of finite
integer ratios. They do not treat Pell periods, class
groups, Wilson independence across indices, multicolumn
cluster determinants, or distance-three quadratic
norm obstructions. No literature priority is claimed.

### 19.4 Coordination

No new branch has been created. The initial live check
confirmed main at 5cd33a380926705e083a3addbebe7515b05ac389,
this branch at 8fdb0463cb186eb8a0a81f2259871e37d0d0be53,
and no open pull requests or issues. The changed
gap-three-cubic-collision and higher-intersection-determinants
manuscripts were inspected; their scope remains distinct.
The later pre-write check found advanced tips for those
two branches and even-reflection-norm-descent. Their
continuation sections and handoffs were inspected again:
the distance-three work's continued fractions concern
the specific two-index norm obstruction, not rational
CRT phase gluing; the higher-intersection work concerns
alternant quotients and multi-root rank; the reflection
work concerns a variable-degree field. No overlapping
reservation was found. Main remained unchanged and
the PR/issue lists were empty at the pre-write check.

The parent workspace instruction files remain unavailable
as recorded in Section 0 of the earlier manuscript.
Only docs/research/web-R3.83.md is modified. No merge,
force-push, deletion, research code, Lean, experiments,
or numerical counterexample searches. Shared indexes and
claims.sql are left for the integrator. The new results
remain AI proof candidates pending independent review.
The remote tip, file comparison and commit trailers will
be checked at delivery in the conversation handoff.


---

## 20. Final continuation: the sparse terminal-quotient spectrum (MP.8--10)

**AI-authored deductions, pending independent review.**
13 December 2026. Same branch, continuing 3490fbfec73ff29a1e25cd335715486c1426b535.
Model tag gpt-6.2-sol-web. No numerical enumeration, code, Lean, or
counterexample searches. This closes the reserved investigation
as a research handoff, not as a proof of the Brocard conjecture.

The bound (17.11) was deliberately stronger than needed.
The following exact digit criterion replaces that sufficient
power bound by an equivalent pointwise target. We also retain
the modulus from the entire largest-offset gap in the signed
Wilson calculation; this permits additional factorial-lag
levels for almost all anchors, even relative to prime-eligible
anchors. These are different advances: the former identifies
the exact Brown-height obstruction, and the latter extends
the short-fiber theorem. Neither is an all-index exclusion.

### 20.1 Quantization and isolation of a large terminal digit (MP.8)

Let U be an integer with at least two distinct prime divisors.
Use proper complementary unitary splits U=AB as in Section 17.
Write Lambda(U) for the set of last canonical continued-fraction
quotients of A/B over all those splits; thus L(U)=max Lambda(U).
For J>=1 real define
\[
 g_U(J)=\frac{\sqrt{1+4UJ}-1}{2J},
 \qquad \lambda_U(J)=\lfloor g_U(J)\rfloor .
\tag{20.1}
\]
The function g_U is strictly decreasing: it is the positive
solution of J g_U(J)^2+g_U(J)=U.

For each unordered proper split choose the even-index orientation
of Section 17, with penultimate convergent p/q, smaller positive
root x=Aq, and J=x(x+1)/U=pq. Its terminal digit is exactly
lambda_U(J), by (17.8). In particular every actual digit comes
from a positive integer multiplier J. Not every such integer
is attained.

**Theorem.** If an actual terminal digit lambda satisfies
\[
                         \lambda^3\ge3U,
\tag{20.2}
\]
then its multiplier, its smaller root, and its unordered proper
split are uniquely determined. In fact
\[
                   \boxed{J=\lfloor U/\lambda^2\rfloor.}
\tag{20.3}
\]
For the multiplier recovered in this way the two possible ordered
splits are reciprocals of one another.

**Proof.** Put y=x+1. Since lambda=floor(U/y),
\[
 U/(\lambda+1)<y\le U/\lambda,\qquad J=y(y-1)/U.
\]
Here y>=2, lambda<=U/2, and U>=6, so the function y(y-1)
is strictly increasing on the entire bounding interval. Hence
\[
 \frac{U}{(\lambda+1)^2}-\frac1{\lambda+1}
      <J\le \frac{U}{\lambda^2}-\frac1{\lambda}.
\]
Consequently
\[
 0<\frac{U}{\lambda^2}-J
   <\frac{U(2\lambda+1)}{\lambda^2(\lambda+1)^2}
       +\frac1{\lambda+1}
   <\frac{2U}{\lambda^3}+\frac1{\lambda+1}
   \le1 ,
\]
using (20.2) and lambda>=2. This proves (20.3).
A given J fixes the unique positive real solution of
x(x+1)=UJ; if the digit is attained, that solution is an integer.
Coprimality of x and x+1 fixes the allocation of every full
prime-power block of U. This fixes the unordered split. QED.

Thus the extreme terminal-digit spectrum has no repetitions
apart from reciprocal orientation. It does not require an
estimate of the number of typical split ratios.

A useful separation estimate for any two adjacent multipliers is
\[
 \begin{split}
 g_U(J)-g_U(J+1)
 &>\sqrt U\left(J^{-1/2}-(J+1)^{-1/2}\right)-\frac1{2J}\\
 &\ge \frac{\sqrt U}{2(J+1)^{3/2}}-\frac1{2J},
                         \qquad J\ge1.
 \end{split}
\tag{20.4}
\]
The first inequality uses
sqrt(U/J)-1/(2J)<g_U(J)<sqrt(U/J);
the second is the integral of (1/2)t^(-3/2) from J to J+1.
Taking floors costs strictly less than one in their difference.
In particular if Q is a positive integer with
\[
                         U\ge9(Q+1)^3,
\tag{20.5}
\]
the integers lambda_U(1),...,lambda_U(Q+1) strictly decrease.
Monotonicity for the remaining multipliers then gives
\[
 \boxed{J\ne Q\quad\Longrightarrow\quad
 |\lambda_U(J)-\lambda_U(Q)|
       >\frac{\sqrt U}{2(Q+1)^{3/2}}-\frac32}
                         \qquad(J\in\mathbb N,\ J\ge1).
\tag{20.6}
\]
For J<Q use the adjacent pair Q-1,Q, and for J>Q use Q,Q+1.
There is no lower adjacent multiplier when Q=1.
The strict right side is nonnegative under (20.5).
We do not assert optimality of the constants 3 or 9.

### 20.2 Exact single-digit test at an earlier modulus (MP.9)

**Theorem.** Let U have at least two distinct prime divisors,
Q>=1 be integral, and assume (20.5). Then
\[
             \boxed{UQ=x(x+1)\text{ for some }x\ge1
                      \iff \lambda_U(Q)\in\Lambda(U).}
\tag{20.7}
\]
Neither coprimality of U,Q nor A,B>2Q is needed for this
particular theorem. If the digit occurs, exactly one unordered
proper unitary split of U attains it.

**Proof.** If UQ is pronic, its positive root x satisfies
x+1<sqrt(UQ)+1<U/2. The last inequality follows from (20.5),
which in particular implies U>=16Q and U>4. The split of U
between x and x+1 is proper: assigning all of U to one of
these integers would contradict that height. It is the smaller
root associated with its unordered split. Section 17 identifies
its digit as lambda_U(Q). Conversely an actual split with that
digit gives a positive integer multiplier J. By (20.4)--(20.6),
lambda_U(J)=lambda_U(Q) forces J=Q, and the split's smaller
root is therefore a positive root of UQ=x(x+1). The proof also
gives uniqueness since x determines the split. QED.

For a fixed U and target Q, this is an equality test against
one specified integer, not a bound on the maximum digit.
In particular a larger actual digit, coming from a multiplier
J<Q, is not evidence that Q is attained. Controlling the
maximum L(U) is sufficient but not necessary for excluding Q.

The exact transfer law follows at once, with its full quantifiers.
Let U_1 have at least two distinct prime factors, H>=1 integral,
U_1>=9(H+1)^3, U_2=R U_1 with R>=1 integral, and let
1<=J<=H, R dividing J. Then
\[
 \lambda_{U_1}(J)\in\Lambda(U_1)
 \quad\Longleftrightarrow\quad
 \lambda_{U_2}(J/R)\in\Lambda(U_2).
\tag{20.8}
\]
Both conditions are equivalent to the same pronic equation
x(x+1)=J U_1=(J/R)U_2. This proof uses (20.7) at both
levels; its size condition is inherited by U_2 and J/R.
For nested factorial unitary cutoffs this supplies the exact
spectral counterpart to the carry redundancy (16.3).
It is not a source of independent probabilities.

### 20.3 The exact Brown target is smaller than a power-bound target

Return to M_n=n!/4 and let U_n be the product of complete
blocks of M_n with primes <=n/2, Q_n=M_n/U_n. For all
sufficiently large n there are at least two prime factors in U_n,
and
\[
 \log Q_n=O(n),\qquad
 \log U_n=n\log n+O(n).
\]
The elementary argument in Section 17.3 suffices. In particular
U_n/(Q_n+1)^3 tends to infinity. Thus all sufficiently large
indices are covered by (20.7), with the explicitly specified
target
\[
 \boxed{\displaystyle
 \ell_n=\left\lfloor
       \frac{\sqrt{n!+1}-1}{2Q_n}\right\rfloor,\qquad
 n\text{ Brown}\iff\ell_n\in\Lambda(U_n).}
\tag{20.9}
\]
The width of the empty digit band around this target
*for any different multiplier* is at least the positive
lower bound in (20.6), of order sqrt(U_n)/(Q_n+1)^(3/2).
Its logarithm is (1/2)n log n+O(n).
The target digit need not occur. This is a separation of
possible multiplier labels, not a proof that the target is
arithmetically impossible.

Using the classical PNT already imported in Section 7,
\[
 \log Q_n=\vartheta(n)-\vartheta(n/2)
           =n/2+o(n),\qquad
 \log\ell_n=\tfrac12\log U_n-\tfrac14 n+o(n).
\tag{20.10}
\]
Here vartheta(x)=sum_(p<=x) log p; vartheta(x)~x follows
from the PNT by partial summation. The floor and the -1
in (20.9) have o(1) logarithmic effect at this scale.
A sufficient uniform estimate, weaker than (17.11), is
\[
 \log L(U_n)\le \tfrac12\log U_n-(1/4+\epsilon)n
       \quad\text{eventually, for a fixed }\epsilon>0.
\tag{20.11}
\]
It would force L(U_n)<ell_n eventually.
The saving in (20.11) is only exponential in n, whereas
the fixed positive power saving of (17.11) is exponential
in n log n. Neither estimate is proved here. More precisely
the exact target is just the eventual nonoccurrence of ell_n
in the discrete set Lambda(U_n), not either maximum bound.

For comparison, ordinary integer abc would give the much
stronger conditional estimate L(U_n)=U_n^o(1).
Here is the explicit dependence, not a new unconditional claim.
Assume that for every epsilon>0 there exists K_epsilon such
that any coprime positive triple a+b=c obeys
c<=K_epsilon rad(abc)^(1+epsilon).
For a proper split's root x and J=x(x+1)/U, put R_U=rad(U).
Applying this hypothesis to 1+x=x+1 gives
\[
 x+1\le K_\epsilon(R_U J)^{1+\epsilon}
       =K_\epsilon(R_U x(x+1)/U)^{1+\epsilon}.
\]
Since x+1<=2x, rearrangement yields
\[
 x\ge c_\epsilon(U/R_U)^{(1+\epsilon)/(1+2\epsilon)},\qquad
 L(U)\le C_\epsilon
      U^{\epsilon/(1+2\epsilon)}
      R_U^{(1+\epsilon)/(1+2\epsilon)} .
\tag{20.12}
\]
The constants depend on the stated abc constants and epsilon.
For U_n, log R_U=O(n)=o(log U_n), so arbitrarily small
fixed epsilon gives the claimed conditional subpower bound.
This is a Euclidean restatement of the ordinary-abc
prefix obstruction (cf. R3.20); no effective value of
K_epsilon or threshold is available from this argument.
No conjectural input is used in (20.1)--(20.11).

### 20.4 The exact second digit and the smooth part of the quotient (MP.10)

The full penultimate product can also be read in reverse
using one Euclidean division. Let U,Q obey (20.5), set
lambda=lambda_U(Q), and note lambda>Q (e.g. by (20.1)).
Define the integers
\[
  b=\lfloor U/\lambda\rfloor-Q\lambda,\qquad
  c=U-\lambda\lfloor U/\lambda\rfloor .
\tag{20.13}
\]
Then UQ is pronic if and only if
\[
   1\le b\le2Q-1,\quad b\text{ odd},\qquad b^2-4Qc=1.
\tag{20.14}
\]
Indeed, at a root x, write x=Qlambda+r_0, 0<=r_0<Q.
Equation (17.9) is
\[
 U=Q\lambda^2+(2r_0+1)\lambda+c_-,\qquad
 c_-=\frac{r_0(r_0+1)}Q.
\tag{20.15}
\]
The integer c_- is between 0 and Q-1, hence below lambda.
Thus b=2r_0+1 and c=c_-, proving necessity.
Conversely (20.14) gives r_0=(b-1)/2 in [0,Q) and
c=r_0(r_0+1)/Q; substitution proves
UQ=(Qlambda+r_0)(Qlambda+r_0+1).
This is an exact coefficient test, algebraically equivalent
to the square test; no computational complexity gain is
claimed.

At a root there are only 2^omega(Q) possible residues r_0
because Q divides r_0(r_0+1); this includes Q=1.
The corresponding allowed pairs (b,c) are distinct.
This does not assume a distribution of the Euclidean remainder
c of the actual U.

There is a further useful restriction on the smooth part
of this potentially enormous terminal quotient. Put
\[
 c_+=\frac{(Q-r_0)(Q-r_0-1)}Q=Q-2r_0-1+c_- .
\]
Evaluating (20.15) modulo lambda and modulo lambda+1 gives
\[
 \gcd(U,\lambda)=\gcd(c_-,\lambda),\qquad
 \gcd(U,\lambda+1)=\gcd(c_+,\lambda+1).
\tag{20.16}
\]
Both c_-,c_+ are integers in [0,Q-1]. In particular,
\[
 \lambda\mid U\iff r_0=0,\qquad
 \lambda+1\mid U\iff r_0=Q-1.
\tag{20.17}
\]
For Q=1 both endpoints coincide. The implication from
divisibility uses lambda>Q, so that the corresponding small
coefficient must be zero. The endpoint factors lambda
or lambda+1 are unitary divisors of U: in the first case
U=lambda(Qlambda+1), in the second case
U=(lambda+1)(Q(lambda+1)-1).

For an interior residue 0<r_0<Q-1, both coefficients are
positive, and coprimality of lambda,lambda+1 gives
\[
 \boxed{\gcd(U,\lambda(\lambda+1))
       \le c_-c_+\le Q^2/16.}
\tag{20.18}
\]
The last inequality follows by multiplying
r_0(Q-r_0)<=Q^2/4 and
(r_0+1)(Q-r_0-1)<=Q^2/4 and dividing by Q^2.
If gcd(U,lambda(lambda+1)) is larger than Q^2/16
at a root, all omitted blocks must therefore lie on one
side, and the exact endpoint factorization just given holds.
When gcd(U,Q)=1, r_0=0 means that every block of Q divides
x and r_0=Q-1 that every block divides x+1.
No assertion that these endpoint splits are impossible is made.
Equations (20.16)--(20.18) are necessary structural restrictions,
not a uniform estimate on the gcd of the actual target quotient.

## 21. The full largest-offset gap in signed Wilson transfer (MP.11)

We now return to the notation of Section 13.1, with
M=j!/4, F=(j-1)!, j=k+t+1<=2k, and an active signed
half-difference or half-sum w with 0<xi=w/M<4/j.
Assume the largest active offset d>=4. All new primes
are odd and exceed k, so their offsets have the same parity.
Let e be the second-largest active offset if present, and
e=0 if the active set is a singleton. In particular e<=d-2.
Set
\[
 G=\gcd(D,d!/e!),\qquad D=d!/4,\qquad p_*=j-d .
\tag{21.1}
\]
Then
\[
                 \boxed{u p_*\equiv\sigma_*\pmod G,\quad
                         \gcd(u,G)=1.}
\tag{21.2}
\]
To prove this, start with the exact signed congruence (13.2)
\[
 \sum_{p\in{\cal T}}\sigma_p
         \frac{d!}{(j-p)!}\frac{Q_T}{p}
                  \equiv uQ_T\pmod D .
\]
Every nonmaximal term vanishes modulo G, by the definition
of e. Every prime in Q_T exceeds k>d; hence Q_T/p_* is
a unit modulo G. Cancel it. This proves (21.2).
In particular it is the full modulus G, not just an odd
divisor of d(d-1), which the carry must invert.

For d>=6,
\[
                          d(d-1)\mid G,
\tag{21.3}
\]
since (d-2)! is divisible by four. More generally, for an
integer g>=2 with d-g>=4, if all other active offsets are
at most d-g, then
\[
                          (d)_g=d!/(d-g)!\mid G .
\tag{21.4}
\]
This applies in particular if no prime lies strictly between
p_* and p_*+g. The exact congruence remains valid for a
singleton active set. Moduli smaller than d! are important
here; we do not cancel four in a ring in which it is not
invertible.

If |u|=1, put tau=u sigma_*. Equation (21.2) implies
p_* congruent to tau modulo G, so every other active prime
p_*+a (a>0) must satisfy
\[
                           \gcd(a+\tau,G)=1.
\tag{21.5}
\]
Otherwise a prime factor of G would divide p_*+a; that
factor is at most d<k, impossible for a new prime.

### 21.1 A stricter pointwise triple obstruction

Retain the wider thresholds of Section 14.
For a high-offset oriented collision of type B with even
d=t, Section 13.3 proved u=-1 and sigma_*=+1, so tau=-1.
The terminal prime j-2 must be active.
If d>=6 and the offset d-2 is not active, all nonmaximal
offsets are <=d-4. The odd integer d-3>=3 divides G,
and then p_* congruent to -1 modulo d-3 implies
j-2=p_*+d-2 congruent to 0 modulo d-3, impossible.
When d=4 the required terminal offset 2 is itself d-2.
Thus every type B oriented collision requires the prime
p_*+2 to be active.

Also if 3 divides the even integer d>=6, (21.3) gives
p_* congruent to -1 modulo 3, and j-2 is divisible by
three. This is impossible. In particular the triple
described in (14.2) must satisfy the stronger conditions
\[
 \boxed{\text{triple}\ \Longrightarrow\
      p_*=k+1,\ p_*+2=k+3\text{ both prime},\
      t\text{ even},\ 3\nmid t,\
      p_*\equiv-1\pmod{t(t-1)}\ (t\ge6).}
\tag{21.6}
\]
For t=4 use the exact modulus (21.1) instead of the
last displayed congruence. The earlier terminal-prime signs,
j composite, j-2 prime, and k+1<kappa_2 t! still apply.
The twin-prime condition is necessary, not sufficient.

It follows in particular that for k>=kappa_3 t!,
the at-most-two unsigned bound already holds if t is divisible
by six or if k+1,k+3 are not both prime. This strengthens
(14.5) pointwise for that range of anchors; it does not
depend on an asymptotic twin-prime estimate.

There is a related restriction when d=t is odd in an
oriented high-offset collision. Section 13.3 forced
tau=-1 and the prime j-1 to be active. If no offset d-2
is active, then the odd number d-2>=3 divides G, by (21.1).
But j-1=p_*+d-1 is divisible by d-2, a contradiction.
Thus such a collision also requires the active prime p_*+2.
For type A with even d we make no blanket twin-prime claim;
(21.5) is the appropriate general test.

### 21.2 A further arithmetic carry threshold

Let t>=6 be congruent to 0 or 1 modulo 3, let a=2 or 4,
and assume k>=((C+a/4)/5)t!, in the general model j<=2k.
For 0<xi<a/j and active d>=4, (13.7) gives |u|<5.
If d<t it improves to |u|<5/t<1, contrary to oddness.
Hence d=t. Now 6 divides d(d-1), so (21.2)--(21.3)
show u is coprime to 6. The only such integers with
|u|<5 are +/-1. This extends the forced-carry conclusion
of Section 13.2 for these t; it does not extend all the
multiplicity conclusions to this smaller constant.
Their proofs use additional endpoint height estimates
which would need to be reconsidered at the smaller k.

## 22. Arbitrarily many fixed extra lag levels for almost all anchors (MP.12)

The enlarged congruence (21.4) gives a deterministic
pointwise sieve, and a density result stronger than merely
discarding anchors where no new prime is present.

Fix a nonnegative integer h. For k>=5 let
\[
 m=m(k)=\max\{v\in\mathbb N:v!\le k\},\qquad t=m+h.
\tag{22.1}
\]
For sufficiently large k depending on h, j=k+s+1 satisfies
the general model j<=2k for every integer 1<=s<=t.
In this section the active offset is bounded by s, while
t is the common upper bound for all tested lags.
The eligible anchors are those k for which at least one
of k+1,...,k+h+1 is prime.

**Theorem.** For each fixed h, except for o(X/log X)
anchors k<=X, the following holds simultaneously for every
1<=s<=m(k)+h. Every signed collision with 0<xi<4/j
has largest active offset <=2. In particular, on each
such anchor and lag, the exact terminal collision list
of Theorem 5.2 is valid, and the unsigned prefix contains
at most two positive roots below (j-1)!.
The exceptional set has relative density zero even among
the eligible anchors. The assertion is for each fixed h;
it is not uniform in a growing h.

### 22.1 The deterministic necessary residue classes

For a collision with d>=4, oddness and (13.7) give
\[
 1\le |u|<(C+1)d!/(k+1)<3d!/(k+1).
\tag{22.2}
\]
If d<=m-1, the right side is <3/m, impossible for
m>=3. Hence
\[
 m\le d\le m+h,\quad
 p_*=j-d=k+a_*,\quad 1\le a_*\le h+1,\quad
 1\le |u|<3(m+h)^h.
\tag{22.3}
\]
The last inequality uses d!/m!<= (m+h)^h, with empty
product one for h=0. These estimates do not suppose the
carry is +/-1.

Choose the fixed integer g=h+2. For all sufficiently
large m, d-g>=4. Either there is a prime within the
next g-1 integers after p_*, or all other active offsets
are at most d-g. In the latter case (21.4) gives the
modulus L_d=(d)_g and
\[
               p_*\equiv\pm u^{-1}\pmod {L_d},
               \qquad (u,L_d)=1,\quad
               1\le |u|<3(m+h)^h.
\tag{22.4}
\]
For fixed d, at most 6(m+h)^h reduced residue classes
can occur: use the positive value |u| and allow both
signs. Multiple u values may give the same class, which
only improves the upper bound. Equations (22.3)--(22.4)
are explicit deterministic necessary conditions for a
high-offset collision, independent of the old prefix.
If none holds and no close prime pair exists, there is no
such collision for any of the lags under consideration.

### 22.2 Analytic input and a close-prime estimate

For the counting conclusion only, use the classical
Brun--Titchmarsh inequality in the form
\[
 \pi(Z;L,a)\le\frac{2Z}{\varphi(L)\log(Z/L)}
       \quad(Z>L,\ (a,L)=1).
\tag{22.5}
\]
A verified statement is [S-BT] below. We also use the
PNT already used in Section 7 to compare with the eligible
anchor count. No conjecture on prime pairs or prime gaps
is needed. In particular we do not use independence
of actual factorial signs.

For completeness, (22.5) already proves the qualitative
fixed-close-pair estimate needed here. Fix a positive
integer r. Choose any finite set P of odd primes not
dividing r, and let W be their product. Apart from
finitely many small primes, if p,p+r are prime then p
lies in one of exactly prod_(q in P)(q-2) reduced
classes modulo W. This follows because both p=0 and
p=-r are forbidden modulo each q, and the two are distinct.
The CRT and (22.5) give
\[
 \limsup_{Z\to\infty}
    \frac{\#\{p\le Z:p,p+r\text{ prime}\}}{Z/\log Z}
 \le 2\prod_{q\in P}\frac{q-2}{q-1}.
\tag{22.6}
\]
The product tends to zero as P grows through the allowed
primes: the sum of reciprocals of primes diverges.
For a self-contained proof of this last fact, convergence
would bound all finite Euler products prod_(p<=Y)(1-1/p)^(-1),
but their geometric-series expansions contain every 1/a
for 1<=a<=Y, contrary to divergence of the harmonic series.
Removing finitely many primes has no effect on divergence.
The limit in Z was taken with W fixed before expanding P,
so there is no unjustified uniformity in a growing W.
Thus for each fixed r the count is o(Z/log Z).
A finite union over 1<=r<g, 1<=a_*<=h+1 shows that the
close-prime-pair alternative of Section 22.1 contributes
only o(X/log X) exceptional anchors.

### 22.3 Count the residue-class alternative

On the factorial shell m!<=k<(m+1)!, fix m and truncate
at X. Write Z_m=min(floor X,(m+1)!-1)+h+1; every p_*
in the shell is <=Z_m. The choices of d and a_* in
(22.3) number at most (h+1)^2. For each d, L_d is
the product of g consecutive integers, and for fixed h,
\[
 L_d\asymp_h m^g,\qquad
 \log(Z_m/L_d)\ge\tfrac12\log Z_m
\]
for all sufficiently large m, since Z_m>=m! while
L_d<= (m+h)^g. These estimates are uniform over the
truncated shell and over d.

For any fixed delta>0, an elementary totient estimate is
phi(v)>=c_delta v^(1-delta): for all sufficiently large
primes q, (1-1/q)>=q^(-delta); absorb the finitely many
exceptions into one positive constant in the product formula
for phi. Use delta=1/g. We get
\[
                    \varphi(L_d)\gg_h m^{g-1}=m^{h+1}.
\]
Combining the at-most-6(m+h)^h classes in (22.4) with
(22.5), the number of anchors in the shell satisfying the
residue-class alternative is
\[
                         O_h\left(\frac{Z_m}{m\log Z_m}\right).
\tag{22.7}
\]
There is no loss from counting all primes up to Z_m,
rather than only the primes in the actual shell: it is
an upper bound. Mapping p_* to k=p_*-a_* adds only the
fixed finite number of shifts already accounted for.

Summing (22.7) yields o(X/log X). Here are the details for
possibly truncated last shells. Let M_0=m(floor X).
The number of shells is O(log X), since m!>=2^(m-1).
Also sum_(m<=M_0) Z_m=O_h(X): the full factorial shell
endpoints up to M_0! have a geometric-tail sum bounded
by a constant multiple of M_0!, and the final endpoint
is at most X+h+1. Shells with Z_m<=sqrt X therefore
contribute O_h(sqrt X log X)=o(X/log X).
For the remaining shells log Z_m>=(1/2)log X and their
smallest m tends to infinity with X, since any fixed
finite collection of shell endpoints is bounded.
Their total is bounded by
O_h(X/log X) times a factor tending to zero (the
maximum 1/m on those shells). Finitely many initial
shells contribute only a constant. This proves the
required little-o without treating X as the end of
a full shell.

Combining the two alternatives, all high-offset collisions
at any lag <=m+h require a set of anchors of cardinality
o(X/log X). This is a global counting statement about
necessary anchor conditions; it does not count Brown indices.
The eligible anchors up to X number at least
pi(X+1)-O(1)~X/log X, by including the shift a_*=1.
Thus the result really holds for relative density one
among those anchors. It is not merely a consequence
of the vanishing density of the primes among integers.

### 22.4 Recover the complete terminal collision list

Outside the exceptional set, d>=4 is impossible for all
lags in the theorem. For sufficiently large j, d=3 is also
impossible: D=3, its maximal coefficient is a unit modulo 3,
whereas
\[
 |u|<3(4/j+4/(j-1)+2/(3(j-3)))<1\quad(j\ge28).
\]
The latter contradiction is exactly the terminal argument
of Section 13.5; it does not need the former lag condition.
For d<=2 and j>=28, the same elementary bounds of
Section 13.5 force u=0. The only possible positive xi<4/j are
2/(j-2) (only offset 2 active, sign +1) and
4/j-2/(j-2) (offsets 0,2 active, signs +1,-1).
If no new prime is active then M divides w, also impossible
at this height. Hence all signed half-differences and
half-sums have exactly the terminal forms of Theorem 5.2.

For same-oriented roots below F, only the difference
B=F(j-4)/(j-2) can occur. Opposite-oriented positive roots
have sums B or P=Fj/(j-2), with the original terminal
sign conditions. A triple would contain two same-oriented
roots with difference B; the sums of those two with the
third would have to be B and P. But P-B=4F/(j-2)<B
for j>=9. Thus at most two roots occur. The sufficiency
of the terminal moves, when the signs, congruences and
height hold, is the arithmetic of Theorem 5.2 and
does not depend on the lag bound either. This proves
the theorem in its exact stated range.

This extends the original factorial-lag cutoff by any
fixed number of additional levels for almost all eligible
anchors. It says nothing about an adversarial sequence of
exceptional anchors, and cannot establish unconditional
finiteness. The Brown-index problem is much more sparse
than the exceptional set we have bounded.

## 23. Final proof audit, first gap and handoff

### 23.1 Consolidated mathematical outcome

The investigation began with R3.83, a statement marked
heuristic at the base. Its original signed-Wilson transfer
and unoriented at-most-two theorem have a self-contained
proof, including the dyadic precision and exact boundary
cases (Sections 1--6). The mixed-prefix decoder retains
the congruence modulo a small factorial denominator; the
higher-offset subset is uniquely recovered by its binary
and ternary valuations. Its explicit concentration bound
does not assume that actual prefix phases are random.

The first continuation retained odd carries, proved the
wider lag thresholds kappa_o,kappa_3,kappa_2, characterized
the only possible triple, and identified exact dependencies
between nested carry constraints (Sections 12--16).
Sections 17--18 gave the Euclidean duality and exact paired
Farey phase test, distinguishing finite rational continued
fractions from the separate quadratic-irrational Pell work.

This final continuation adds the following, with local
labels only:

- MP.8: at cube-scale terminal digits, the multiplier and
  unordered unitary split are uniquely determined by the
  digit; adjacent multiplier digits have an explicit
  separation estimate.
- MP.9: a single specified terminal digit is an exact
  Brown test at the upper-half prime cutoff for all
  sufficiently large n. Nested multiplier spectra obey
  the exact transfer law (20.8). The weaker exponential
  saving (20.11) is sufficient if a maximum bound is sought.
- MP.10: exact Euclidean coefficient and gcd restrictions,
  including the dichotomy (20.17)--(20.18) for the
  smooth part of the target quotient. These retain the
  actual tail residue rather than treating the quotient
  alone as freely variable.
- MP.11: full largest-offset-gap modulus and carry inversion,
  sharper twin-prime and congruence obstructions to the
  three-root configuration, and an arithmetic refinement
  of the forced +/-1 carry threshold.
- MP.12: for any fixed number of additional factorial-lag
  levels, the old terminal collision classification holds
  simultaneously at all those lags for relative density one
  of the eligible anchors; the exceptional count is
  o(X/log X). This uses Brun--Titchmarsh and PNT, not a
  prime-pair conjecture.

No new individual Brown index is excluded, no improved
global Brown-index count is proved, and no unconditional
finiteness claim is made. The exact digit and coefficient
criteria are equivalent descriptions, not additional
statistically independent tests. No assertion of literature
priority is made.

### 23.2 Final symbolic audit

The following potential errors were explicitly checked.

* The active and full-set denominators D remain distinct.
  The parity proof for the signed carry uses active d.
  The transfer moduli G and L_d divide that active D;
  in the largest-gap argument the four lost in d!/4
  is supplied by the retained (d-g)!, not inverted.
* The sign in u p_* congruent to sigma_* follows directly
  by cancelling Q_T/p_* in (13.2); it is not obtained
  by assuming u positive. The largest-gap modulus does
  not require d(d-1) itself to be prime or squarefree.
  The stronger congruence (21.3) is restricted to d>=6.
* The previous d=3 exceptions at j=14 and j=20 were
  reread symbolically. They cannot be imported into
  the asymptotic theorem, whose proof separately assumes
  j>=28. The sum 21F/11 at j=14 is not a difference.
* The twin-prime necessity uses an active terminal offset
  and tau=-1. It is not asserted for all even-d type A
  collisions or for all opposite-orientation sums.
  The case d=4 has its own simple endpoint argument.
* The smaller coefficient 1/5 in Section 21.2 forces
  +/-1, not the entire earlier multiplicity proof at
  that smaller coefficient. When d<t its bound is
  <5/t<1; otherwise d=t and u is a unit modulo six.
* Canonical continued-fraction index parity is as in
  Sections 17--18. For the product ratio choose the
  even-index orientation; the phase ratios use odd
  index in the positive determinant criterion.
  Every terminal spectrum digit is computed using the
  smaller root for a proper split. It does not include
  the trivial roots 0,U-1. The size condition (20.5)
  ensures that an actual target root yields a proper split.
* The floor in (20.3) is justified by a strict interval
  of length less than one below U/lambda^2. It is not
  a nearest-integer approximation without an error bound.
  The strict separation of adjacent g_U values is proved
  before taking floors. Larger multipliers are handled
  by monotonicity, not by assuming the gap estimate stays
  large at every integer. The two threshold constants
  are sufficient and not asserted optimal.
* Formula (20.7) requires only U,Q positive with its
  explicit size and U support assumptions. The nested
  transfer law pays those assumptions at both levels.
  The paired phase criterion of Section 18 has its
  own separate A,B>2Q hypothesis.
* For the second digit and gcd identities the residual
  coefficients c_-,c_+ are nonnegative integers
  strictly smaller than Q. Only the interior residue
  permits the product gcd bound using two positive
  coefficients; endpoints instead yield exact unitary
  factors. Q=1 is handled by the coincident endpoint.
* The PNT scale in (20.10) concerns the squarefree
  upper-half product, not rad(M_n) or the number of
  new primes. The conditional abc comparison (20.12)
  uses the fully stated hypothesis and no numerical
  constant or effective threshold.
* The density estimate for prime pairs is qualitative
  and obtained with fixed modulus before passing to
  larger finite sets of primes. In (22.7) the moduli
  are at most a fixed power of m whereas Z_m>=m!.
  All residue classes are reduced. The fixed h controls
  every implied constant, and the sum handles a
  truncated last factorial shell. The exceptional set
  is relative to anchors, not candidate roots or
  Brown indices. No independence assumption, unproved
  prime-pair law, or distribution of actual prefix
  phases is used.

This is same-author symbolic review, not human review
or formal verification. The original internal AI audits
apply to the portions reviewed at that time; MP.1--12
are still pending fresh independent mathematical review.

### 23.3 Exact first gap and next proof obligation

For sufficiently large n define U_n,Q_n,ell_n by
(20.9). The remaining pointwise lemma can now be stated
without an unnecessarily strong auxiliary exponent:

**Unproved target.** Eventually, no ratio A/B of proper
complementary full prime-power products of U_n has last
canonical continued-fraction quotient equal to ell_n.

By (20.7)--(20.9) this is equivalent to the assertion that
there are only finitely many Brown indices. An effective
threshold and exhaustive rigorous exclusion below it would
still be needed for the exact classification.

A stronger sufficient quantitative target is (20.11);
the earlier positive-power target (17.11) is stronger
still. Alternatively, the two canonical phase denominators
in Section 18 must be ruled out pointwise, or the exact
coefficient and gcd constraints of Section 20.4 must be
shown incompatible with the actual factorial blocks.
No uniform incompatibility is established. A proof of
rarity of high digits, a count of prefix fibers, or the
prime-anchor exceptional count cannot substitute for the
nonoccurrence of the single required digit. Indeed (20.8)
shows why nesting the same spectral conditions cannot
provide independent exclusions.

The mathematical obstacle is therefore localized precisely:
control the extreme terminal Euclidean quotients of
the complementary factorial block products, or prove a
pointwise obstruction specific to the exact target.
We have not found a theorem supplying this missing
uniform control. The main conjecture and the global
counting claims remain at their previous statuses.

### 23.4 Sources, coordination, integration

**[S-BT]** Adva Mond and Julien Portier, "Ternary Egyptian
fractions with prime denominator", Research in Number Theory
8, article 41 (2022), DOI:
https://doi.org/10.1007/s40993-022-00339-4 .
Publisher HTML, Section 3, Theorem 3.1:
https://link.springer.com/article/10.1007/s40993-022-00339-4 .
Opened and checked 13 December 2026. Only the classical
Brun--Titchmarsh inequality is imported (their reference [4],
Iwaniec--Kowalski, Analytic Number Theory, Theorem 6.6).
The fixed-close-pair estimate and the factorial shell
counting application are proved above. No data or prime
enumerations are used. The PNT source previously verified
in Section 10 remains sufficient for (20.10) and the
eligible-anchor comparison.

The exact Euclidean calculations are self-contained,
with recurrences proved in Section 17. The related
base-repository results R3.19--24, R3.67--89,
R4.6--9, A1/A3 and A4 were consulted to avoid duplicating
the least-root scale, support bounds, transport, and
assignment-list results. The new results concern terminal
digits, fixed-level signed fibers and their active offset
gaps. They do not claim an improvement of the existing
prime-prefix certificate asymptotics or the global
determinant counting bounds.

The initial and final pre-write live reservation checks
confirmed all competing research branches at their last
recorded tips, main unchanged at
5cd33a380926705e083a3addbebe7515b05ac389, and the
open PR and issue lists empty. The required repository
AGENTS.md, README.md, ai/DIGEST.md and ai/P.md were
reread. No other reservation overlaps the present scope.
The unavailable external workspace instruction files
remain a disclosed limitation. No conjectural input
is used in MP.8--12, apart from the explicitly separated
conditional comparison (20.12).

This completes the reserved manuscript. All new assertions
should remain AI proof candidates until independently
reviewed. Shared indexes, claims.sql and other agents'
manuscripts are untouched. No merge, force-push, deletion,
new branch, Lean, research program, numerical experiment,
enumeration, or counterexample search was performed.
The final remote tip, commit trailers, branch comparison,
and live reservations are verified at the conversation
handoff.
