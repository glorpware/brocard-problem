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
