# A10 — A conditional exclusion of the complete close lower-square window

This investigation connects the exceptional-prime reduction in
[A10.15](A-arithmetic.md#a1015-shape-of-a-close-lower-square) to an explicit
Chebotarev theorem. The target is the whole window, with a bound uniform in
the exceptional prime. Ordinary abc is not used.

**Main statement, conditional on Dirichlet GRH (B3.15).** For natural numbers
\(n,m,w,s\),

\[
n\ge32,\qquad n!+1=m^2,\qquad m=w^2+s,\qquad s\ge2
\quad\Longrightarrow\quad s\ge n. \tag{1}
\]

The analytic argument below supplies a simultaneous quadratic nonresidue
witness for every odd prime \(p\ge65536\). A finite check covers the
exceptional-prime residue classes below that threshold. The existing reduction
then rules out \(2\le s<n\).

**Evidence state, 2026-12-10.** A10.40 is `published`: the primary analytic
theorem was read. A10.41 and A10.43 are `derived`: their written proofs passed
an exploratory cross-check followed by a hostile-referee review in a fresh context. A10.42 is
`computed`: two independent exact methods agree on every row in the finite
range. No person has checked this research. The [scoped Lean check and review](../docs/research/A10-chebotarev-review.md)
record the precise verification boundary. The new Lean sources remain drafts
pending a successful full project build and axiom audit; no new result in this note is currently described as `formalized`.

## The precise hypothesis and existing reduction

The only unproved analytic input is the existing claim
[B3.15](B-witness-scales.md): every zero of every Dirichlet \(L\)-function
in \(0<\operatorname{Re}s<1\) has real part \(1/2\). In particular this
includes the Riemann zeta function, obtained from the principal character
of conductor one. Every conclusion using this hypothesis says so. This
note does not use a numerical abc constant, ordinary abc, or a further
statement from the December 2026 announcement.

The existing, Lean-checked theorem A10.15 says that an instance of
\(2\le s<n\) in (1) would supply a prime \(p\) with

\[
s=p+1,\qquad n<2p,\qquad p\equiv5\text{ or }7\pmod8.
\tag{2}
\]

It supplies additional conditions, but they will not be needed here.
Since \(s<n\), we also have \(p\le n-2\). Since \(n\ge32\) and
\(n<2p\), necessarily \(p>16\).

The elementary obstruction A10.1 has a direct form in this situation. If
an odd prime \(q\le n\) makes both \(-p\) and \(-p-2\) quadratic
nonresidues, reduction of \(n!+1=m^2\) gives \(m\equiv\pm1\pmod q\).
Then \(m=w^2+p+1\) would give

\[
w^2\equiv-p\quad\text{or}\quad w^2\equiv-p-2\pmod q,
\tag{3}
\]

which is impossible. The research question is therefore to produce such a
\(q<p\), uniformly for the primes in (2), rather than continue lifting at
the exceptional prime itself.

### A10.40 The published explicit Chebotarev input

**Status:** `published`; the theorem statement, its notation and
its hypotheses were read on 2026-12-10 in the authors' PDF, pp. 1–2.

Let \(L/K\) be a Galois extension of number fields, let
\(G=\operatorname{Gal}(L/K)\), and let \(C\) be a conjugacy class in
\(G\). Write \(\Delta_L\) for the absolute value of the field
discriminant and \(n_L=[L:\mathbb Q]\). The function used here is

\[
\psi_C(x)=
\sum_{\substack{\mathfrak q\text{ unramified in }L/K,\ k\ge1\\
                  N\mathfrak q^k\le x\\
                  \operatorname{Frob}_{\mathfrak q}^{\,k}\in C}}
\log N\mathfrak q.
\tag{4}
\]

Under GRH, Grenié and Molteni's Theorem 1.1, equation (1.5), gives for every
real \(x\ge1\)

\[
\left|\frac{|G|}{|C|}\psi_C(x)-x\right|
\le\sqrt x\left[
 \left(\frac{\log x}{2\pi}+2\right)\log\Delta_L
 +\left(\frac{(\log x)^2}{8\pi}+2\right)n_L
\right]. \tag{5}
\]

The paper defines a second function \(\psi(C;x)\), which also includes
ramification corrections. Equation (5) here is specifically the bound for
\(\psi_C(x)\), the sum over unramified prime powers in (4). The absolute
degree and the absolute discriminant belong to \(L\), not to \(K\).

For the application below, \(L\) is biquadratic over \(\mathbb Q\).
Its Dedekind zeta function is the product of \(\zeta(s)\) and the
Dirichlet \(L\)-functions of its three nontrivial primitive quadratic
characters. B3.15 therefore gives the GRH required by (5) for every such
field. There is no assumption of independence between quadratic symbols
at different primes.

**Source:** Loïc Grenié and Giuseppe Molteni, *An explicit Chebotarev density
theorem under GRH*, Journal of Number Theory **200** (2019), 441–485,
[doi:10.1016/j.jnt.2018.12.005](https://doi.org/10.1016/j.jnt.2018.12.005).
[Authors' full text](https://sites.unimi.it/molteni/research/papers-pdf/44-molteni-An_explicit_Chebotarev_density_theorem_under_GRH.pdf).
The abstract specifies the Dedekind-zeta GRH setting; the proof's reduction
to zeros of \(\zeta_L\) is in §3.1, particularly Lemma 3.2. The
specialization, discriminant bound, excluded-prime correction and numerical
threshold below are deductions in this note, not statements quoted from
that paper.

### A10.41 A simultaneous witness below every sufficiently large prime

**Plain statement:** Conditional on B3.15, for every odd prime \(p\ge65536\),
there exists an odd prime \(q<p\) such that

\[
q\nmid p(p+2),\qquad
\left(\frac{-p}{q}\right)=
\left(\frac{-(p+2)}{q}\right)=-1. \tag{6}
\]

This statement applies to all odd primes above the cutoff; no congruence
condition on \(p\) is required. **Status:** `derived`; the written proof
passed independent AI hostile-referee review on 2026-12-10.

Proof idea: prescribe the two negative characters in a biquadratic field,
subtract every potentially misleading prime divisor, and compare the explicit
Chebotarev error with its main term. The detailed proof follows.

#### The field and a discriminant bound

Put

\[
L_p=\mathbb Q(\alpha,\beta),\qquad
\alpha^2=-p,\quad\beta^2=-(p+2).
\]

The two negative radicands are nonsquares over \(\mathbb Q\). Their
product \(p(p+2)\) is also a nonsquare: \(p\) is odd, so it does not
divide \(p+2\), and the product has \(p\)-adic valuation one. The two
quadratic squareclasses are therefore independent. It follows that
\([L_p:\mathbb Q]=4\) and its Galois group is the Klein four group.

Let \(\sigma\) send both \(\alpha\) and \(\beta\) to their
negatives, and take \(C=\{\sigma\}\). This is a singleton conjugacy
class containing a nonidentity element of order two.

All four elements of the basis
\((1,\alpha,\beta,\alpha\beta)\) are algebraic integers. They span
the integral order \(\mathbb Z[\alpha,\beta]\). Its trace matrix is
diagonal, with diagonal entries

\[
4,\qquad -4p,\qquad -4(p+2),\qquad 4p(p+2).
\]

Consequently this order has discriminant \(256p^2(p+2)^2\). The
discriminant of an order equals the field discriminant multiplied by the
square of its index in the ring of integers; hence

\[
\Delta_{L_p}\le256p^2(p+2)^2\le1024p^4. \tag{7}
\]

The last step uses \(p+2\le2p\) for \(p\ge2\). No assertion that this
order is maximal is needed. This deliberately conservative estimate also
avoids needing the squarefree factorization of \(p+2\).

Write \(t=\log p\). Since \(\log2<7/10\), (7) gives

\[
\log\Delta_{L_p}<4t+7. \tag{8}
\]

#### A lower bound for the weighted class count

Specialize (5) to \(K=\mathbb Q\), \(L=L_p\), \(x=p\). Since
\(|G|/|C|=4\), \(n_L=4\), and \(\pi>3\), (8) gives

\[
4\psi_C(p)\ge p-\sqrt p\,P(t),\qquad
P(t)=\frac56t^2+\frac{55}{6}t+22. \tag{9}
\]

Indeed, the bracket in (5) is bounded above by

\[
\left(\frac t6+2\right)(4t+7)
+4\left(\frac{t^2}{24}+2\right)=P(t).
\]

#### Removing primes dividing the radicands

A prime that is unramified in \(L_p\) need not be coprime to the original
integer \(p+2\). For example, an even valuation can disappear on passing
to its squarefree part. At such a prime the Legendre symbol of the original
radicand is zero, so it would not be a witness in (6). A bare assertion that
Chebotarev gives an unramified prime is therefore insufficient.

Remove from (4) every term whose base prime divides \(2p(p+2)\). This
also removes 2 and \(p\) without any separate ramification calculation.
The number of these primes is at most

\[
2+\omega(p+2)\le2+\frac{\log(p+2)}{\log3}<t+3. \tag{10}
\]

Here \(\omega\) counts distinct prime factors. Every prime factor of
the odd number \(p+2\) is at least 3. We also used \(\log3>1\) and
\(\log(p+2)<\log p+1\), the latter following from \(p+2\le2p\)
and \(\log2<1\).

For a fixed base prime \(q\), all powers \(q^k\le p\) together
contribute at most

\[
\left\lfloor\frac{\log p}{\log q}\right\rfloor\log q\le t
\]

to (4). The total contribution removed by (10) is therefore at most
\(t(t+3)\). It suffices to show

\[
p>\sqrt p\,P(t)+4t(t+3). \tag{11}
\]

This subtraction is valid even when some of the excluded primes ramify
and thus contribute nothing to (4): it remains an upper bound.

#### The exact scalar cutoff

For \(p\ge2^{16}\), we have \(\sqrt p\ge256\). Define

\[
Q(t)=P(t)+\frac{t^2+3t}{64}
=\frac{163}{192}t^2+\frac{1769}{192}t+22. \tag{12}
\]

If \(\sqrt p>Q(t)\), multiplication by \(\sqrt p\) and the inequality
\(\sqrt p/64\ge4\) imply (11). To prove this sufficient inequality
on the full half-line, differentiate the ratio \(e^{t/2}/Q(t)\).
Its derivative has the sign of

\[
\frac12Q(t)-Q'(t)
=\frac{163}{384}t^2+
 \frac{1117}{384}t+
 \frac{343}{192}, \tag{13}
\]

which is strictly positive for \(t\ge0\). Also \(Q(t)>0\) there.
At \(t_0=16\log2\), we have \(t_0<56/5\), and \(Q\) is increasing
on the nonnegative real numbers. Exact rational arithmetic gives

\[
Q(t_0)<Q(56/5)=\frac{46337}{200}<256=e^{t_0/2}. \tag{14}
\]

The increasing-ratio argument extends (14) to every \(t\ge t_0\).
Thus (11) holds for every \(p\ge65536\). This is a proved numerical
threshold for the specialized bound, not an asymptotic notation with an
unspecified onset. No attempt is made to optimize 65536.

#### A prime power supplies an actual witness prime

By (9)–(11), the sum (4) is still positive after all terms with base
dividing \(2p(p+2)\) are removed. Thus there are a prime \(q\) and
an integer \(k\ge1\) such that

\[
q^k\le p,\qquad q\nmid2p(p+2),\qquad
\operatorname{Frob}_q^{\,k}=\sigma.
\]

Every element of the Klein four group has square equal to the identity.
Since \(\sigma\ne1\), the exponent \(k\) must be odd, and
\(\operatorname{Frob}_q=\sigma\). Its restrictions to both quadratic
subfields are nontrivial. Because \(q\) is odd and does not divide either
radicand, those two restrictions say precisely that both Legendre symbols
in (6) equal \(-1\). Finally \(q\le p\) and \(q\ne p\), so \(q<p\).
This proves A10.41 under B3.15.

This last argument explains why higher prime powers in (4) require no
general error estimate. For this class in this group, a contributing power
already has a contributing prime as its base. The exclusion of primes
dividing the original radicands is a different issue and was handled
explicitly in (10)–(11).

### A10.42 The finite range below the analytic cutoff

**Status:** `computed`, with full agreement of two independent exact methods.

**Finite statement.** For every prime \(p\) with

\[
13<p<65536,\qquad p\equiv5\text{ or }7\pmod8,
\]

there is an odd prime \(q<p\) satisfying (6). This is a claim about a
specified finite set of primes, not an unbounded classification by
computation.

The complete enumeration contains 3292 primes \(p\le65535\) in the two
residue classes, including the small primes. For each of them, both methods
find the least odd prime \(q\le1000\) for which both symbols in (6)
are negative. There are exactly three rows with \(q\ge p\):

| Exceptional prime \(p\) | Least simultaneous witness \(q\) |
| ---: | ---: |
| 5 | 13 |
| 7 | 19 |
| 13 | 37 |

Every other row has \(q<p\). The largest least witness in the full table
is 137, attained at \(p=36767\). Both methods enumerate the complete set
of candidate primes independently; they do not merely verify a supplied
list of candidates.

**Method A:** Eratosthenes primality and Euler's criterion for the two
quadratic characters. **Method B:** trial-division primality and explicitly
enumerated square-residue sets, including zero. The second program imports
no arithmetic implementation from the first and uses neither a sieve nor
Euler's criterion. Since zero belongs to each square-residue set, a prime
dividing either radicand never supplies a witness.

Run the complete comparison from the repository root:

```sh
uv run python scripts/arithmetic/chebotarev_window.py \
  --compare-independent \
  --rows docs/data/a10-chebotarev-witnesses.csv \
  --output docs/data/a10-chebotarev-window.json
```

The [complete rows](../docs/data/a10-chebotarev-witnesses.csv) use canonical
ASCII `p,q` lines, ascending in \(p\), with no header and a final newline.
Their SHA-256 is
`32ce898b7713a073574a221728c9d70e798e57e54a07d8908a7843ac1d520098`.
The [compact report](../docs/data/a10-chebotarev-window.json) records the
range, source hashes, least-witness histogram, exact rational scalar
certificate and full-row agreement. The programs are
[method A](../scripts/arithmetic/chebotarev_window.py) and
[method B](../scripts/arithmetic/chebotarev_window_independent.py).

An independent hostile referee also replayed every finite row and confirmed
the complete checksum. This finite computation and its prime-witness
interpretation use no GRH; only the analytic tail A10.41 uses B3.15.

The three small exceptions cannot arise from (2) when \(n\ge32\): that
reduction requires \(p>16\). A finite certificate need not reproduce the
Wilson congruences or the factorial search, because it excludes every
prime in these residue classes above 13, including all primes that could
pass those additional conditions. The report additionally records a direct
integer check of the smaller indices: for \(n<32\) and \(2\le s<n\),
the only tuple \((n,m,w,s)\) with \(n!+1=m^2\) and \(m=w^2+s\) is
\((5,11,3,2)\). This supplementary small-index check is not needed for
the theorem with \(n\ge32\).

### A10.43 The full close lower-square window under Dirichlet GRH

**Plain statement:** Equation (1), conditional on B3.15. **Status:** `derived`;
the written implication passed independent AI hostile-referee review on
2026-12-10, including its use of A10.15, the analytic tail A10.41 and the
complete finite verification A10.42.

Proof idea: A10.15 reduces a close offset to a prime p; A10.41 and A10.42
supply a simultaneous witness below p in both ranges.

**Proof.** Suppose instead that \(2\le s<n\). Apply A10.15 to get the
prime in (2). In particular \(p>16\) and \(p\le n-2\).

If \(p\ge65536\), A10.41 gives a prime \(q<p\) satisfying (6). If
\(p<65536\), A10.42 gives such a prime. In either case \(q\le n\),
and (3) contradicts the two nonresidue conditions. Hence \(s<n\) is
impossible, proving \(s\ge n\). \(\square\)

The proof uses the unconditional existing A10.15 reduction, the published
conditional estimate A10.40, the new conditional specialization A10.41,
and the finite certificate A10.42. Its use of B3.15 is through A10.41;
the modular implication (3) and the finite certificate are unconditional.

### A10.44 Exact polynomial margins for the cutoff

Plain statement: let Q(t) = (163/192)t² + (1769/192)t + 22. Then
Q(56/5) = 46337/200 < 256. For every real t >= 0,
Q(t)/2 - ((163/96)t + 1769/192) > 0. For every u >= 0,
Q(56/5+u) < 256(1+u/2+u²/8).

Proof idea: expand each expression. The derivative difference has positive
coefficients; the Taylor-polynomial comparison reduces to a polynomial with
positive coefficients and a positive constant. The exact arithmetic also
appears in the computation report alongside the two-method prime check. The theorem does not prove
GRH, Chebotarev, or the logarithmic estimates used in A10.41.

Lean: `Brocard.ChebotarevWindow.cutoff_polynomial_certificate` in
[ChebotarevCutoff.lean](../lean/Brocard/Arithmetic/ChebotarevCutoff.lean).
The module compiled separately with the pinned toolchain and passed its
scoped axiom audit. The full project build and audit remain pending.
Proof-source status is `draft`, and claim status is `heuristic`.

### A10.45 The algebraic bridge with an explicit witness hypothesis

Plain statement: suppose that for every prime p >= 17 with p = 5 or 7
modulo 8 there is a prime q < p at which both -p and -p-2 are nonsquares.
For natural n,m,w,s with n >= 32, n!+1=m², m=w²+s and s >= 2, one has
n <= s.

Proof idea: assume s < n, obtain p from A10.15, and apply the assumed
witness with A10.1. The witness property is an explicit theorem argument.
The Lean statement makes no unconditional claim about that property's
truth and does not formalize its deduction from GRH.

Lean: `Brocard.LowerGap.lower_square_full_index_of_witnesses` in
[LowerSquareChebotarev.lean](../lean/Brocard/Arithmetic/LowerSquareChebotarev.lean).
The module compiled separately with the pinned toolchain and passed its
scoped axiom audit. The full project build and audit remain pending.
Proof-source status is `draft`, and claim status is `heuristic`.

### A10.46 An explicit GRH bound for every lower-square offset

Plain statement: conditional on B3.15, for natural n,m,w and integer s >= 2,
n!+1=m² and m=w²+s imply n < (64 log s + 93)², equivalently
s > exp((sqrt(n)-93)/64). Logarithms are natural. There is no unspecified
constant or large-index qualification.

Proof idea: in the field generated by sqrt(1-s), sqrt(-1-s) and
sqrt(rad(s²-1)), every prime dividing the raw radicands ramifies. Lift the
automorphism negating the first two roots to this field, whose degree is
four or eight and whose discriminant is less than 2^24 s^16. A10.49 gives
an odd simultaneous nonresidue prime q < (64 log s+93)². A10.1 forces q > n.
The degree cases and ramification at 2 are proved separately in the
[detailed proof, Section 3](../docs/research/A10-grh-offset-bound.md).
This written deduction passed independent AI hostile-referee review;
status `derived`, with B3.15 explicit.

### A10.47 A separate local proof of the close-window tail

Plain statement: conditional on B3.15, no natural n,m,w,s satisfy n >= 100000,
n!+1=m², m=w²+s and 2 <= s < n.

Proof idea: the degree-four field generated by sqrt(1-s) and sqrt(-1-s)
gives a prime q < (16 log s+38)² < n by A10.49. If q divides neither raw
radicand, it is a direct simultaneous nonresidue witness. If it divides a
removed square factor, its negative character gives a nonsquare leading
unit and its factorial valuation is strictly larger than the even valuation
of that factor. Both alternatives contradict the equation. This proof
uses neither A10.15 nor the new finite prime certificate A10.42.
See the [detailed proof, Section 4](../docs/research/A10-grh-offset-bound.md).
Status `derived` after independent AI hostile-referee review, conditional
on B3.15.

### A10.48 Exact classification of the close-window configurations

Plain statement: conditional on B3.15, the only natural tuple (n,m,w,s)
with n!+1=m², m=w²+s and 2 <= s < n is (5,11,3,2).

Proof idea: A10.47 excludes n >= 100000. Existing P4 classifies the smaller
indices as n=4,5,7, with roots m=5,11,71. The squares in the required ranges
leave only w=3 at n=5. Conversely 5!+1=11² and 11=3²+2.
The [detailed proof, Section 5](../docs/research/A10-grh-offset-bound.md)
checks the three intervals explicitly. Status `derived` after independent
AI hostile-referee review, conditional on B3.15. This proof is independent
of the new finite witness calculation.

### A10.49 The published Bach–Sorenson least-prime bound

Under the ERH assumptions on the relevant Dedekind zeta functions,
Bach and Sorenson's Theorem 5.1 gives, for a Galois number field K different
from Q and a specified Frobenius class, an unramified rational prime
q <= (4 log Delta_K + (5/2)[K:Q] + 5)² in that class. This is the
specialization to base field Q of the published theorem, not an assertion
that ERH has been proved. Its constants and hypotheses were read in the
original paper, printed page 1729 and Section 2; status `published`.

For the multiquadratic fields of A10.46 and A10.47, their Dedekind zeta
functions factor into quadratic Dirichlet L-functions, so B3.15 supplies
the required hypothesis. The precise source and the specialization are
recorded in [Section 1 of the detailed proof](../docs/research/A10-grh-offset-bound.md).

## Why this direction was selected

At the branch audit on 2026-12-10, no remote research branch reserved an
A10 continuation. The starting point was the existing lead K76 in
[the parking lot](../parking-lot.md), supported by the finite observation K77.
The base commit was `560e24a4f789da5a76ce2b73696b039e8d1effcf`. The existing A10 work supplied two directly relevant
pieces of evidence: every eligible prime \(13<p\le10^6\) had a witness
below \(p\) in the earlier two-method scan A10.37, and A10.38 proved that
no fixed finite list of witness primes can work for every exceptional
prime. An explicit theorem giving a witness that grows with \(p\) is
therefore a precise continuation. It converts the finite observation into
a statement on all sufficiently large primes under a named hypothesis.

The actual branch comparison also ruled out overlap with the unmerged J8
gcd/radical-gap work, E6 elliptic-denominator work and N4 gcd/character-lift
work. The empty reservations for smooth-neighbour height bounds and H3
multistep even products were treated as occupied. The I3 Wilson work
concerns sign patterns at a fixed outside prime for several factorial
indices; here the varying object is the exceptional prime of a close
lower-square configuration. The mathematical questions are different.

## What this does and does not establish

The conditional result improves
A10.16's lower bound \(2s>n+2\) to \(s\ge n\), for \(s\ge2\), under
Dirichlet GRH. It covers the entire close lower-square window, instead of
only a fixed bounded set of shifts or a finite interval of indices.

It does not classify the solutions of \(n!+1=m^2\). A hypothetical
additional root can have its lower squares at distances at least \(n\),
apart from distances 0 and 1, which are outside the statement. Equation (1)
permits this. Upper-square distances are
also outside its scope. The result gives no unconditional cutoff for
Brocard indices and requires no claim about the frequency or independence
of factorial residues.

The earlier finite witness bound 107 was already known not to persist
(A10.37 has an example with least witness 149). Nothing here proposes a
uniform finite witness list. The growing search ceiling \(q<p\) is the
essential feature of the argument.

Alternative least-prime Chebotarev bounds, or a larger multiquadratic field
forcing every radicand prime to ramify, could give another proof with a
different cutoff. They are unnecessary for this result: the explicit
subtraction in (10) handles the original-integer zero-symbol issue inside
the degree-four field. The separate
[all-offset continuation](../docs/research/A10-grh-offset-bound.md) studies
explicit GRH bounds for every lower-square offset and a second route through
local prime-power obstructions; its own statements and evidence status are
recorded there.
