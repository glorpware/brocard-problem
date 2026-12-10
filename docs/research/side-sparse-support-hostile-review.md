# Independent hostile review: uniform sparse support

Date: 2026-12-10. Reviewer: an independent ChatGPT subagent
(`/root/identify_pell_question`), separate from the authoring agent. This is
an AI mathematical review, not a human review or a Lean verification.

## Verdict and precise scope

**PASS for the written mathematical deductions in Theorems A, B and C**
of `branches/W-uniform-sparse-support.md`, including the exact product
bound, largest-prime and radical bounds, the all-rank constant 13, the
fixed-power support consequences, and the prime-power exponent cutoff
`f < log_2 n` for `n >= 128`.

The reviewed main-note SHA-256 is
`9ffb7ddd1803955461f85f9549f809bc0a4b64a0e1799ea6a851dd305648c7ce`.
The reviewed source-audit SHA-256 is
`fce1f32ad0930670c135890287e545d2654adcc30b69f0e94604821b46b0d984`.
The source audit's older denominator constant 14 is valid; the final
main note proves the stronger constant 13 separately.

This pass is relative to the cited published p-adic estimate. I checked
its stated hypotheses and the displayed formula in the primary paper;
I did not verify Yu's complete proof or the entirety of the source
paper. The review does not cover the separate smooth-neighbour
prime-power classification, its scripts, its finite census, or any
older claim beyond the precise inputs identified below. It does not
establish a classification or a new exhaustive search range for the
Brocard equation.

## Sources independently opened

I independently opened the publisher's full PDF of A. Berczes,
J.-H. Evertse and K. Gyory, *Effective results for hyper- and
superelliptic equations over number fields*, Publ. Math. Debrecen 82
(2013), 727--756, DOI 10.5486/PMD.2013.5748:

<https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf>.

I inspected the extracted text of printed pages 737--738, including
Section 3.5, the definitions preceding Proposition 3.10, and its
finite-place proof. I also requested the two page screenshots. The
mathematical transcription below was checked against the source text.

The source uses at least two nonzero algebraic numbers, integer
exponents not all zero, and a nonzero product minus one. It defines the
exponent parameter with a floor of 3 and the rational height floor as
`log 2`. The finite-place formula contains the factors

`(16 e d)^(2r+2) r^(3/2) log(2rd) log(2d) e_p^r`

and, separately, `Np/(log Np)^2`, the product of the height parameters,
and the logarithm of the exponent parameter. The inequality is
non-strict. The formula in the note agrees with this displayed
estimate. The source attributes it to the consequence of Yu's Main
Theorem on p. 190 of *p-adic logarithmic forms and group varieties III*
(2007). I did not open Yu's full original proof.

The local historical W4.1 proposal was also read. Its source audit was
explicitly unfinished and its varying-rank dependence was heuristic;
the present review does not silently promote that entire old record.

## Attempts to break the reductions

### 1. Local normalization, support, and exponent parameters

In the rational specialization the degree and ramification index are
one, the norm of the prime ideal is the rational prime, and the height
of a prime base is its natural logarithm. In particular, specialization
at 2 retains the factor `2/(log 2)^2`. Omitting that factor would be an
unjustified strengthening. The note retains it in `K_r`.

Every prime divisor of `n!+1` exceeds `n`. Consequently all the selected
bases are 2-adic units. The source does not require multiplicative
independence; in the actual application distinct prime bases would
satisfy that additional condition anyway. The nonzero linear-form
quantity is exactly `n!`, so no limiting or vanishing case is used.

For `n>=4`, the bound `n!+1<n^n` and the strict inequality `q_i>n`
give `f_i<n`. Therefore `B_f=max(3,f_i)<=n`. Both division by
`log B_f` and its replacement by `log n` have the stated direction.
The lower estimate `v_2(n!)>=n/2` holds throughout this domain: the
first two terms `floor(n/2)+floor(n/4)` already suffice. The integer
and parity boundary cases do not introduce an exception at 4 or 5.

The largest-prime deduction uses
`product(log q_i) <= (log P)^r`. For the radical deduction, AM--GM
gives a lower bound for the sum of these positive logarithms from the
lower bound for their product. This is the correct direction; no
upper bound on the radical has been substituted.

### 2. The constant when the support size grows

A fixed-rank theorem with an unspecified rank-dependent constant would
not justify Theorem B. Here the source formula is explicit. Its
logarithm has a term linear in `r` and logarithmic lower-order terms,
with neither a factorial nor a rank-to-rank term.

I checked the final inequality `K_r<exp(13r)` uniformly for every real
`r>=2`, which includes every permitted integer rank. The note's bounds
give, without relying on sampled numerical values,

`log K_r < (57/5 + 15/16 + 3/5) r = (207/16) r < 13 r`.

The ingredients `log(2r)<=r`, `log r<=r/e`,
`2/3<log 2<7/10`, `e>8/3`, and `log 3<6/5` are sufficient.
In particular the final constant includes, rather than forgets, the
extra rational-prime normalization in `K_r`.

Taking logarithms of the resulting upper bound on the 2-adic
valuation gives Theorem B. Its denominator is positive because
`P>n>=4`. Its numerator is also positive for `n>=4`, so replacing
the denominator using an upper bound on `P` preserves the asserted
lower bound. The statements involving fixed `C>1` and fixed `A>=1`
have the correct quantifiers. An unbounded sequence satisfying the
prime bound is not asserted to exist. Without that additional upper
bound on the largest prime, no growing lower bound for support is
claimed.

### 3. Rank one is not an application outside the source's domain

The published input requires rank at least two. The note does not
apply it at rank one. Instead, for `n!+1=q^f`, the elementary 2-adic
lifting identities give `2^a<=f(q+1)`. For odd `f` this follows
already from `2^a<=q-1`; for even `f`, exactly one of the valuations
of `q-1` and `q+1` equals one, and `2^{v_2(f)}<=f` gives the
inequality. This covers `f=1` as well as even exponents.

Since `f<n<q` and `q+1<q^2`, it follows that `2^a<q^3`. This
supplies the deliberately weaker rank-one version of the uniform
exponential bound, with enough room to preserve its strictness.
Thus Theorem B is valid for all `r>=1`.

The explicit lower bounds on `q` in Theorem C also have the correct
sign: the even-exponent case needs the allowance `-1`, since the
highly divisible adjacent integer can be `q+1`. Replacing it by
`+1` in that case would be false without an extra residue condition.

### 4. The prime-power exponent cutoff

The strengthened factorial inequality needed here is for `n!+1`,
not just for `n!`. The note proves the stronger statement directly,
starting with `721<729`. The induction uses
`(n+1)!+1 < (n+1)(n!+1)` and
`(1+1/n)^n>2`, so it is valid for every integer `n>=6`.

For `L=log_2 n`, binary digit counting yields `a>=n-L-1`.
For all real `L>=7`, the function `2^L-2L^2-2L` is positive:
it is 16 at 7, its first derivative is positive there using
`log 2>2/3`, and its second derivative is positive thereafter.
Thus all denominators in Theorem C are positive for `n>=128`.

The lower bound on `q` then gives
`log_2 q > n-2L-2`, whereas the strengthened factorial upper bound
gives `f log_2 q < n(L-1)`. The final comparison with `L` is
equivalent to `n>2L^2+2L`, already established. The strict conclusion
`f<log_2 n` is justified. The cutoff is sufficient; no claim that it
is the best possible cutoff is being reviewed.

### 5. Interpretation for the original equation

At a Brocard solution, `n!+1=m^2` has the same distinct prime
divisors and largest prime as `m`. This gives the stated transfer of
the support inequalities. If `m=q^t`, then `f=2t`, so the final
prime-power restriction is `2t<log_2 n` in the stated range.

The proof does not constrain the parity of an individual prime
exponent in a general factorization. Prime roots of sufficiently
large size and roots with sufficiently large support remain
possible under these necessary conditions. The stated limitation
is mathematically essential, not merely an evidence disclaimer.

## Lean and computation boundaries

I read the standalone source `lean/SparseSupportTransfer.lean`, SHA-256
`6a87b5040969a4a8adddc3261427a066c2e3b230d81e29a7817da98c736d8a89`.
Its mathematical content is the elementary finite-product comparison
and positive division described in the note. It neither states nor
axiomatizes the external p-adic theorem. I did not compile this file,
run Lake, or execute its axiom-print command. This review supplies no
`formalized` status.

No finite numerical search is needed to establish the deductions
reviewed here. I made a few floating-point diagnostic evaluations of
the logarithm of `K_r`; the pass does not rely on them, and they are
not an independently certified computation. The rational analytic
inequalities above are the evidence for the universal constant.

## Nonblocking wording comments

At the reviewed hash, the proof of Theorem A says "last two terms"
of Legendre's sum; these are the **first** two terms. This is an
editorial error and does not affect the displayed inequality.

The historical W4.1 text specified a big-O expression for its
rank dependence. The exact ratio to `C_r` should therefore be
described as comparison with the **earlier proposed expression**,
rather than as the ratio of an exactly specified old constant.
This does not alter the new source formula or any deduction.

The main note's opening evidence paragraph may be updated to cite
this scoped pass. These editorial changes do not require a renewed
mathematical review. Any change to the mathematical statements or
proofs requires checking the new content against the scope above.

## Final integration confirmation

On 2026-12-10 I read the integrated main note and source audit again.
The final reviewed SHA-256 hashes are:

- `branches/W-uniform-sparse-support.md`:
  `2f493330ea6c48e4060c5b6e655a116aa2604180fc16312823e48c21bdfe316c`.
- `docs/research/side-sparse-support-source-audit.md`:
  `5e3d9f0c4c72ff02e2c79e0e53480143eeab5910e772a6b6df9ab64dc607ad8c`.

I checked that the changes since the initially reviewed bytes consist
only of registered W4.2--W4.5 heading labels, the approved wording
corrections, review-status prose, and links to the review and
complementary rank-one note. Reversing exactly those editorial
replacements reproduced both originally recorded SHA-256 hashes.
There were no changes to mathematical statements, constants,
hypotheses, or proof arguments. The mathematical **PASS remains in
force** for these final bytes.

I also fetched both complete files independently from GitHub at commit
`9b89926fdbd1f2defc42c94fe94d586e651d3b1e` and verified exact equality
with the local reviewed contents. Their Git blob IDs at that commit
are respectively `af25d05e1c4d6ecacf2ce9587aff882898bf46ad` and
`b69b15788477f260427a42d8d37fd494c1083844`.

This integration check adds no Lean compilation, axiom audit, or
unrelated computation claim. The scope exclusions above remain in
effect.
