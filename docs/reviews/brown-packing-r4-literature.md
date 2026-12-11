# Brown packing r4: literature and polynomial-scope audit

Date: 2026-12-10. Baseline: `1b9187c444631a7887f18b80a284ffe490832830`.

This review concerns a reconstruction from the supplied brief. The two named
draft notes and four named Lean modules are absent from the supplied baseline;
this is not an audit of their unseen contents. Repository `AGENTS.md` was read.
The referenced `~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md`
were reported absent by the lead. As required for this run, every mathematical
conclusion below is unconditional: neither abc nor the December announcement
is an input. No claim here has been promoted to `formalized`.

## 1. Published comparison and attribution

For fixed `P ∈ Z[X]`, `deg P ≥ 2`, and fixed nonzero integer `s`,
Bui–Pratt–Zaharescu Theorem 1.1 bounds the number of integers `n ∈ [N,2N)`
for which `P(x)=s n!` has an integer solution by `C(P,s) N^(33/34)`.
Remark 1.4 gives `O_{P,s,ε}(N^(12√2−16+ε))` for each fixed positive `ε`.
The endpoint without `ε` is not stated. The theorem allows repeated roots,
nonmonic polynomials and either sign; it counts indices, with existence of an
integer witness. Summing dyadic ranges gives the corresponding count up to
`N`; counting all pairs costs at most `deg P`. This is an unconditional theorem.
The final article places the statement and remark on pp. 2–3; the arXiv v1
places both on p. 2. [BPZ]

Gallagher's original Theorem 1 already allows a finite set `S` of prime powers:
if a set of integers in an interval of length `H` occupies at most `g(q)`
classes modulo each `q ∈ S`, then

\[
 |A|\leq
 \frac{\sum_{q\in S}\Lambda(q)-\log H}
 {\sum_{q\in S}\Lambda(q)/g(q)-\log H},
 \qquad \sum_{q\in S}\Lambda(q)/g(q)>\log H.
\]

Here `Λ(p^a)=log p`, not `log(p^a)`. Its proof sums equal-residue pairs and
uses `Σ_{p^a | u-v} log p = log|u-v|`. Thus the proposed product-of-differences
argument belongs to the larger-sieve/Vandermonde framework. [G]

The distinction between all levels and one full block matters. Taking
`p,p²,…,p^a` gives total weight `a log p`. Alternatively, one may prove
directly the pairwise-coprime-moduli variant using the single block `p^a`
with weight `log(p^a)`. Using that latter weight at every nested level would
overcount divisibility and is invalid.

The archimedean estimate needed here is only the elementary bound

\[
 \Delta(A):=\prod_{i<j}|x_i-x_j|
 \leq H^{\binom{k}{2}}.
\]

It follows term by term from the diameter bound. No stronger determinant
estimate, equidistribution statement, probabilistic independence assumption,
or prime number theorem is being imported. The proof of the repeated-root
adaptation is supplied in §4 rather than attributed to Gallagher.

## 2. Later-literature check, with limits

Targeted searches on 2026-12-10 covered the exact BPZ title and author names,
`polynomial-factorial` with 2024–2026 dates, and Brown/Brocard combined with
`larger sieve`, `Vandermonde`, `packing`, `logarithmic`, and `polylogarithmic`.
The author publication list [Bui-list] was also checked. No later
**verified general counting improvement** was located in this bounded search.
That is a retrieval result, not a claim of exhaustive coverage or novelty.

The following relevant later items were located:

| Item | What was inspected | Relevance and limit |
| --- | --- | --- |
| Saša Novaković, *A note on some polynomial-factorial Diophantine equations*, Glasnik Mat. 60 (2025), 21–38, DOI `10.3336/gm.60.1.02` [N] | Publisher abstract and references | Studies finiteness and infinitude for broader polynomial/arithmetic-function equations; cites BPZ. The inspected abstract supplies no replacement general counting exponent. Full proof text was not inspected. |
| Ma Yicen, *Weighted equidistribution of factorial prime valuations in fixed power bands*, arXiv `2609.37460`, submitted 2026-09-27 [Y] | Primary arXiv abstract returned by indexed search | Announces weighted valuation-distribution asymptotics and a necessary capacity condition for infinite polynomial-factorial families. It is a preprint, and its proof was not inspected. The abstract does not state a general Brown-counting improvement. It is not an input here. |
| Other 2026 Brocard search results | Titles/abstracts only where returned | Included restricted recurrence problems, matrix analogues, structural-sieve proposals and a purported complete solution. None was accepted as a proved general counting or finiteness theorem in this audit. |

The Novaković publisher labels the volume 2025; an aggregator attached a
2026 online date. The volume citation above follows the publisher. The
existence of unreviewed announcements is neither evidence against the
present arithmetic nor evidence that it is new.

## 3. Brown specialization: exact scope of the elementary steps

For `n ≥ 4`, an integer solution of `n!+1=m²` has odd `m`. Choosing a sign
and putting `x=(m−1)/2` gives

\[
 x(x+1)=n!/4.
\]

The involution `x ↦ −x−1` preserves this equation and swaps its roots `0`
and `−1` modulo every full prime-power divisor of `n!/4`. Since consecutive
integers are coprime, each full block `p^{v_p(n!/4)}` lies entirely in one
factor. In a window with `n ≥ N`, normalize each row so that the common base
block `2^{v_2(N!)-2}` divides the signed `x`. This uses an exact involution,
not a simultaneous independent choice of signs at different primes.

At an odd prime, two rows carrying the same root label have difference
divisible by `p^{v_p(N!)}`. At 2, all normalized rows have the corresponding
common divisibility. Different solution indices give distinct signed `x`:
equality would give equal factorials. Negative values cause no difficulty;
one uses a diameter bound, with a harmless constant factor in the height.

For the Brown polynomial the local roots are separated at every prime after
the `n!/4` normalization, so no bad-prime repair is required. The positive
surplus is of order `N` from the common dyadic block. The factorial height
can absorb that surplus in a window of length `c N/log N` for sufficiently
small fixed `c>0`. Pair-counting leaves an error of order `k N log N`, so
this comparison gives `k=O(log N)` in such a window, `O(log² N)` in a dyadic
range, and `O(log³ X)` up to `X`. These are reconstructed proof conclusions,
not claims that BPZ or Gallagher explicitly states these specializations.

No unsupported arithmetic step was found in this reconstruction. This is
not certification of the missing draft files, and does not prove finiteness
or exclusion of all `n>7`.

## 4. A general-polynomial extension that survives the local audit

The following is a separate written proof candidate. It is useful for
checking whether the Brown mechanism depends on its two rational roots.
It is not a literature attribution or a Lean-verified theorem.

Fix `P ∈ Z[X]` of degree `d≥2` and `s ∈ Z\{0}`. At each prime `p`, factor
over an algebraic closure of `Q_p`:

\[
 P(X)=a_d\prod_{\alpha\in R_p}(X-\alpha)^{m_\alpha},
 \qquad \sum_{\alpha\in R_p}m_\alpha=d.
\]

The valuation is extended with `v_p(p)=1`. Its values on roots may be
rational, which is harmless. Distinct-root multiplicities are invariant
under the choice of splitting field. Put

\[
 A_p=\max\bigl(0,\{v_p(\alpha-\beta):\alpha\ne\beta\}\bigr),
 \qquad
 C_p=\max(0,v_p(a_d)+d A_p-v_p(s)),
\]

where the maximum over no pairs is omitted. The numbers `C_p` vanish away
from a finite set: outside primes dividing the leading coefficient and the
discriminant of the squarefree part, all roots are integral and distinct
roots have unit difference. For rational coefficients or rational nonzero
`s`, clear fixed denominators first. In either formulation

\[
 E:=\sum_p C_p\log p<\infty
\]

depends only on the fixed equation.

### 4.1 Closest-root lemma, including bad primes

For an integer `x` with `P(x)=s n!`, choose a root `α` maximizing
`v_p(x−α)`. Ties may be resolved arbitrarily. If `β≠α`, then

\[
 v_p(x-\beta)\leq v_p(\alpha-\beta)\leq A_p.
\]

Indeed, a strict reverse inequality would give
`v_p(x−α)=v_p(α−β)<v_p(x−β)` by the ultrametric inequality, contradicting
the choice of `α`. Consequently, with `a_p=v_p(N!)` and `n≥N`,

\[
 v_p(x-\alpha)\geq \frac{a_p-C_p}{m_\alpha}.
\]

If two witnesses have this same color `α`, another application of the
ultrametric inequality gives

\[
 v_p(x_i-x_j)\geq \frac{a_p-C_p}{m_\alpha}.                 \tag{1}
\]

Neither root needs to belong to `Q_p`; the difference `x_i−x_j` is still
an integer, with an ordinary nonnegative integer valuation. A negative
right side in (1) is allowed.

### 4.2 Weighted collisions and the sign of the error

Take `k` distinct witnesses. Let `k_{p,α}` count their colors at `p`.
Weighted Cauchy–Schwarz and `Σm_α=d` give

\[
 \sum_\alpha\frac{k_{p,\alpha}^2}{m_\alpha}\geq\frac{k^2}{d},
 \qquad
 \sum_\alpha\frac{k_{p,\alpha}}{m_\alpha}\leq k.
\]

Also `Σ_α binom(k_{p,α},2)/m_α ≤ binom(k,2)`. Splitting the nonnegative
`a_p` term from the nonnegative `C_p` error in (1) therefore gives

\[
 \sum_{i<j}v_p(x_i-x_j)
 \geq \frac{a_p}{2}\left(\frac{k^2}{d}-k\right)
       -C_p\binom{k}{2}.                                  \tag{2}
\]

This separation is essential. Multiplying Cauchy–Schwarz directly by
`a_p−C_p` would reverse the inequality when that quantity is negative.
Summing (2) over primes gives, for `L=log(N!)`,

\[
 \log\Delta\geq \frac L2\left(\frac{k^2}{d}-k\right)
                  -E\binom{k}{2}.                         \tag{3}
\]

Thus bad primes cost a fixed constant times `k²`, not a fixed positive
fraction of `N k²`. Discarding them entirely would lose
`Σ_{p bad} v_p(N!) log p`, which can be of order `N` and cannot be ignored.

### 4.3 One fixed prime supplies a positive surplus

Suppose `P` has at least two distinct roots, and let
`m_* = max m_α < d`. Fix one good prime `p_0`. Partition the witnesses into
their at most `d` colors at `p_0`. Work with one group, of size `k`, having
multiplicity `m≤m_*`. In (2), the `a_{p_0}` part can be replaced by its
exact same-color value. Relative to (3), this adds at least

\[
 \frac{k^2}{2}\left(\frac1m-\frac1d\right)
 v_{p_0}(N!)\log p_0.
\]

The unused linear correction is
`k(1−1/m)v_{p_0}(N!)log p_0/2 ≥ 0`. Define

\[
 \gamma=1/m_*-1/d>0,\qquad B=v_{p_0}(N!)\log p_0.
\]

Combining the stronger lower bound with the diameter upper bound gives,
provided the denominator is positive,

\[
 k\left(L/d+\gamma B-E-\log H\right)
 \leq L-E-\log H,
\qquad
 k\leq\frac{L-E-\log H}{L/d+\gamma B-E-\log H}.            \tag{4}
\]

A fixed bad prime would also work with its fixed error retained, but a good
prime makes the comparison simpler. The good prime need not split `P`
completely: a lack of usable local roots can only reduce the actual groups.

### 4.4 The height calculation and counts

For fixed `P,s`, polynomial growth gives `|x|≤C_{P,s}(n!)^{1/d}` for every
integer solution, after increasing the constant to handle bounded `x`.
If `N≤n≤M`, take `H=2C_{P,s}(M!)^{1/d}`, enlarged to at least 2. Then

\[
 \log H\leq \frac1d\log(M!)+O_{P,s}(1),
 \quad
 \log(M!)-\log(N!)\leq(M-N)\log M.
\]

For the fixed prime, Legendre's formula gives

\[
 B=\frac{\log p_0}{p_0-1}N+O_{p_0}(\log N).
\]

Set `κ=γ log(p_0)/(p_0−1)>0`, and choose a fixed `c>0` with `c/d<κ/2`.
For `M−N≤c N/log N`, the denominator in (4) is at least `κ N/3` for all
sufficiently large `N`, while its numerator is at most `L≤N log N`.
Thus each color group contains `O_{P,s}(log N)` witnesses. There are at
most `d` groups, so the same order holds in the whole short interval.

Covering `[N,2N)` by `O_{P,s}(log N)` such intervals gives
`O_{P,s}(log² N)` indices in that dyadic range. Summing the dyadic ranges
up to `X` gives `O_{P,s}(log³ X)`. Each index has at most `d` integer
witnesses. Choosing one witness per index is injective for `n≥1`, since
the factorial is then strictly increasing. The collision `0!=1!` is a
bounded exception.

### 4.5 The one-root exception

If there is only one distinct root, the preceding surplus vanishes. In
characteristic zero, `P(X)=a_d(X−α)^d` then has rational `α`, as seen from
the coefficient of `X^{d−1}`. Clearing fixed denominators gives an equation

\[
 S n!=C(a x+b)^d
\]

with fixed nonzero integers `S,C,a`. For sufficiently large `n`, Bertrand's
postulate supplies a prime `q` in `(n/2,n]` beyond every prime dividing
`SC`. The left side has `q`-valuation 1, while the right side has valuation
divisible by `d≥2`, a contradiction. This exceptional family has only
finitely many indices, unconditionally. No multiplicity-one assumption
is hidden in the combined scope.

## 5. Failure modes located in overly broad shortcuts

These counterexamples concern possible shortcuts, not the repaired proof.

| Shortcut | Concrete failure | Required repair |
| --- | --- | --- |
| A degree-`d` polynomial has at most `d` roots modulo every prime power | `X²≡0 mod p^a` has `p^{floor(a/2)}` roots. | Color distinct algebraic roots and weight by inverse multiplicity, or state a simple-root hypothesis. |
| Same residue-root label gives the full `p^a` in a difference at a bad prime | For `P=X(X−2)`, both `P(8)` and `P(16)` are divisible by `2^4`, but `8−16` is not. | Retain the fixed root-separation loss; the roots coalesce modulo 2. |
| A nonmonic leading coefficient may be ignored at every prime | For `P=2X(X−1)`, a power of 2 in `P(x)` can come from the leading factor. | Include the coefficient valuation in `C_p`. |
| Repeated roots can be assigned full valuation weight | For `P=X²`, the values at `p^{ceil(a/2)}` and twice that integer are divisible by `p^a`, while their difference need not be. | Use the weight `1/2` in this example. |
| Finitely many bad primes may be discarded at negligible cost | `v_2(N!) log 2` alone is asymptotic to `N log 2`. | A finite prime set can carry the entire order of magnitude of the surplus. Keep a fixed loss per prime, not the whole block loss. |
| Any fixed-prime group yields a strictly positive surplus | A one-root polynomial has multiplicity `d`, so `1/m−1/d=0`. | Handle pure powers of a linear polynomial separately. |
| A short-window bound is already a bound up to `X` | There are `O(log N)` windows per dyadic range and `O(log X)` dyadic ranges. | Distinguish `O(log N)`, `O(log² N)` and `O(log³ X)`. |
| Constants are uniform while `P` or `s` varies | Degree, coefficient, root-separation and local constants vary with the equation. | Keep `P,s` fixed and retain their dependencies. |

Degree at least two and `s≠0` are necessary scope restrictions: a linear
polynomial can represent every factorial, while `s=0` and an integer root
of `P` permit every index. Clearing a *fixed* rational denominator is
harmless; allowing denominators or the polynomial to change with `N` is
a different problem.

## 6. Review conclusion and earliest unsupported promotion

The published comparison and the larger-sieve attribution are verified at
the statement level. The closest-root proof above was checked independently
of the Brown-specific signed-row argument, including repeated roots,
nonmonic coefficients, denominators, bad primes, negative local thresholds,
tie choices and the pure-power exception. No mathematical gap was found in
this reconstructed written route.

The first unsupported promotion would be to describe it as an already
published, novel, optimal, formally verified, or finite-solution theorem.
Those are different claims. The named source drafts are absent, no Lean
build is supplied by this review, the literature search is bounded, and a
polylogarithmic count still allows infinitely many solutions. The general
polynomial extension should remain explicitly separate from whichever
Brown-specific assertions the lead ultimately registers.

## Primary sources and read depth

- **[BPZ]** H. M. Bui, K. Pratt, A. Zaharescu, *Power savings for counting
  solutions to polynomial-factorial equations*, Advances in Mathematics
  422 (2023), article 109021, DOI
  [10.1016/j.aim.2023.109021](https://doi.org/10.1016/j.aim.2023.109021).
  [Final article at Oxford](https://ora.ox.ac.uk/objects/uuid%3A0df29972-974c-4109-914e-5955d4399e68/files/r9c67wn78x#page=3);
  [arXiv v1 full text](https://arxiv.org/html/2204.08423v1);
  [arXiv PDF](https://arxiv.org/pdf/2204.08423).
  Theorem 1.1 and Remark 1.4 read in full in arXiv text and checked against
  indexed final-article text. The full Padé proof was not reverified.
- **[G]** P. X. Gallagher, *A larger sieve*, Acta Arithmetica 18 (1971),
  77–81, DOI
  [10.4064/aa-18-1-77-81](https://doi.org/10.4064/aa-18-1-77-81).
  [Original article, Theorem 1, p. 77](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf#page=1);
  [original proof continuation, p. 78](https://bibliotekanauki.pl/articles/1393976.pdf#page=2).
  The theorem and proof continuation were inspected through indexed text
  of the original scans; direct PDF opening failed in the web reader.
- **[N]** S. Novaković, *A note on some polynomial-factorial Diophantine
  equations*, Glasnik Matematicki 60 (2025), 21–38, DOI
  [10.3336/gm.60.1.02](https://doi.org/10.3336/gm.60.1.02).
  [Publisher abstract and references](https://web.math.pmf.unizg.hr/glasnik/vol_60/no1_02.html).
  Abstract/reference-level inspection only; no claimed theorem adoption.
- **[Y]** M. Yicen, *Weighted equidistribution of factorial prime valuations
  in fixed power bands*, [arXiv:2609.37460](https://arxiv.org/abs/2609.37460),
  2026-09-27. Primary abstract inspected through indexed search; direct
  article retrieval failed. No proof or counting theorem adopted.
- **[Bui-list]** [Hung M. Bui's author publication list](https://personalpages.manchester.ac.uk/staff/hung.bui/),
  inspected on 2026-12-10 for later works. This supplies search coverage,
  not a proof of absence of other publications.
