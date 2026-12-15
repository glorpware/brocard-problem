# Independent hostile review of the Brown and polynomial counting arguments

Date: 2026-12-10. Reviewer: a fresh ChatGPT subagent, `/root/hostile_review`.
Repository baseline: `1b9187c444631a7887f18b80a284ffe490832830`.

## Verdict and independence

**Final verdict: PASS for C6.1–C6.8 as written in the corrected manuscripts,
with the exact scopes below.** This is an independent AI review of written
mathematics. It is not a Lean verification, a human referee report, a priority
determination, or a proof of unrestricted Brown finiteness.

The reviewer first read `AGENTS.md`, the README evidence rules, and the two
manuscripts. Neither the arithmetic, packing, nor literature review report
was read before reaching the initial verdict; none was needed or read later.
The initial mathematical findings, including two explicit counterexamples to
malformed polynomial displays, were sent to the coordinating agent before
consulting any author's or other reviewer's verdict. The author subsequently
corrected those displays. The corrected polynomial manuscript was then read
again in full. The addition of claim labels and proof summaries did not add
new mathematical hypotheses or conclusions.

The upstream files `~/workspace/AGENTS.md` and
`~/workspace/rules/mathematics.md` were unavailable at their advertised paths.
The local README's distinction between written, computed, and formalized
evidence was respected. The review used no abc assumption, announcement
hypothesis, GRH, or finite Brown search bound.

Original mathematically reviewed manuscript snapshots:

| Manuscript | SHA-256 |
| --- | --- |
| `branches/C-brown-index-count-fourier.md` | `8378f5db4d611d6f4f19e9b318c0ad1fd9666a0620f481dab6b8196a9b37841f` |
| `branches/C-polynomial-factorial-count-fourier.md` | `9f7b47bf8951a32a549d0aa901c9146a06ad34db922da9999dc7f97a65e19222` |

### Administrative integration comparison

After the mathematical review, the reviewer compared the final branch files
against the preserved snapshots
`/workspace/scratch/8877bc068a0b/reviewed-C-brown-index-count-fourier.md` and
`/workspace/scratch/8877bc068a0b/reviewed-C-polynomial-factorial-count-fourier.md`.
The preserved files have exactly the original SHA-256 values listed above.

The complete diffs show that the Brown manuscript adds evidence-status prose,
replaces its future-review wording with passed-review wording, and appends
the C6.9 finite-check inventory. The polynomial manuscript changes only its
evidence-status paragraph. **No mathematical statement, hypothesis, formula,
or proof step of C6.1–C6.8 changed.** The PASS verdict therefore also applies
to C6.1–C6.8 in the following final current versions, with precisely the
same mathematical scope:

| Final current manuscript | SHA-256 |
| --- | --- |
| `branches/C-brown-index-count-fourier.md` | `3076a4eab09730fb6321865b83e679d4e0b8bd72196e633ea39beab8603e8696` |
| `branches/C-polynomial-factorial-count-fourier.md` | `48b82b28517c2ef0af02fbc8f44a0b69cef071ef1dac1bfbee2a0958e14bb997` |

This comparison is administrative only. It does not add C6.9 to the
mathematical verdict or independently audit the other programs and aggregate
data inventory mentioned there. The independent checker and its executed
cases remain covered by the finite-calculation section below. Any subsequent
mathematical strengthening would require a new review.

## Exact theorem verdicts

| Claim or displayed result | Verdict | Exact scope |
| --- | --- | --- |
| C6.1, Brown (3)–(5) | PASS | Integer anchors `N>=4`, integer `0<=H<=N`, fixed baseline `T=N!/4`, distinct indices and the specified signed representatives. The error is `H log(2N)+4 log 2`. |
| Brown squared-gcd supplement (6)–(7) | PASS | Every choice of the two integer roots for each of two actual Brown indices. Nonvanishing is proved, including opposite signs. Its coarse aggregate error is not substituted for the sharper agreement bound. |
| C6.2, weighted sign packing (8)–(9) | PASS | Nonnegative fixed coordinate weights, fixed common signs of weight `W`, pairwise inner-product bound `E<W`, and `K>0` for the displayed division. The empty case is treated separately. |
| C6.3, short-window bound | PASS | For integers `N>=64`, `0<=H<=N/(10 log(2N))`, the number of indices in the closed window is at most `4 log N`. |
| C6.3, explicit cumulative bound (13) and Brown (1) | PASS | The actual integer blocks cover all positive integer indices once. This proves `B(X)=O((1+log X)^3)` for real `X>=1`. |
| C6.4, Brown (2) | PASS | `limsup B(X)/(log X)^3 <= 8/[3(log 2+(log 3)/2)^2]`, approximately `1.7274622558178987`. This optimizes the parameter of the stated two-prime argument. |
| C6.5, determinant (D1) | PASS | Any integer polynomial of degree `r>=2` with nonzero leading coefficient `a`, any positive integer modulus `M`, and distinct integer representatives with `M|P(x_i)`. All prime valuations remain included. |
| C6.5, floor sum (D2)–(D3) | PASS | Exact floor sum; the normalized inequalities require `k>=2`. They remain valid for `k<r`. |
| C6.6, root class (R4) | PASS | A prime avoiding `a disc(R)`, a single root class of the squarefree part, `E>=1`, and the original factor multiplicity `e`. The corrected proof explicitly allows `P(x)=0`. |
| C6.6, quotient and packing (P1)–(P4) | PASS after correction | The corrected displays contain the four previously missing addition signs. `k>=2`, `M>=1`, and the same root class are required. The exceptional prime contribution is measured after subtracting `JE`. |
| Height estimate (H2) | PASS | Fixed integer coefficients, any nonzero integer multiplier, and both signs of the integer root and leading coefficient. |
| C6.8, explicit window bound (H6) | PASS | Squarefree-part degree `d>=2`, a fixed good prime with at least one root, and the constants `Gamma, eta, N_0, K` printed in (H3)–(H4). Both `N` and `H` are explicitly integers. |
| C6.8, dyadic and cumulative bounds (G3)–(G4) | PASS | Fixed polynomial and multiplier. All small anchors and all final partial blocks are covered. |
| C6.7, pure-power cutoff | PASS | For `P=cQ^e`, `c!=0`, `e>=2`, `s!=0`, no solution index exceeds `max(4,2|cs|)`. In particular this handles the one-distinct-root case. |
| Full C6.8 counting theorem | PASS | Every fixed `P in Z[X]` of degree at least two and fixed nonzero integer `s`, counting indices `n>=2`. No squarefreeness, irreducibility, or monicity assumption is missing. |
| Fixed rational data and fixed denominator extension | PASS | Clear fixed denominators in coefficients, multiplier, and the permitted lattice of root values. No uniform statement for unbounded root denominators follows. |

The claim IDs above refer to the manuscript statements, not to a separately
audited database import. No unrestricted finiteness theorem is asserted by
C6.1–C6.6 or C6.8.

## Brown proof audit

### Signed integers, full blocks, and nonzero differences

For an index at least four the positive square root is odd, so
`a=(m-1)/2` is an integer and `a(a+1)=i!/4`. The two integer roots are
`a` and `-a-1`; exactly one is even. Choosing that root does not change
the factorial equation. Coprimality of consecutive integers is valid for
negative representatives as well as positive ones, so every complete prime
power of the fixed baseline `T` lies on precisely one side. The complete
power of two belongs to the chosen even root.

An equality of selected roots at different indices would imply equality of
the factorials. Strict growth for indices at least two rules this out. This
is the necessary nonvanishing statement; injectivity of the binary assignment
vectors is neither needed nor generally true. The manuscript's coincident
assignment example at indices five and seven is consistent with the proof.

For every agreeing prime the difference is zero modulo the full baseline
power. For every disagreeing prime it is `1` or `-1` modulo that prime.
Consequently the stronger equality

$$
A_{ij}=\gcd(T,x_i-x_j)
$$

is valid. There is no omitted residual prime power and no loss at two.

The signed-height estimate uses `|x|<=sqrt(i!/4)+1`, which is valid for the
negative root. The relaxed bound `|x|<=2 sqrt(i!/4)` is valid throughout the
specified range. Thus

$$
|x_i-x_j|\le4\sqrt T\exp\bigl(H\log(2N)/2\bigr),
$$

and taking twice its logarithm gives the stated additive constant `4 log 2`.
The factor of two in the agreement identity has been applied correctly.

For the independent squared-gcd identity, the equation
`R u(u+1)=v(v+1)` gives `Ru-v=v^2-Ru^2`. If `Ru=v`, it gives
`R(R-1)u^2=0`, impossible here. This argument covers all four root choices.
The bound `|Ru-v|<=4R sqrt(i!/4)` is valid because `sqrt R<=R`.
These estimates do not independently provide the sharper error in (5);
the manuscript correctly distinguishes the two routes.

### Packing and explicit endpoints

Expanding the norm of the sum counts ordered off-diagonal pairs, hence gives
exactly `KM+K(K-1)E`. The aligned coordinates contribute exactly `K^2W`
to a portion of that norm. Rearrangement gives

$$
K(W-E)\le M-E
$$

after division by positive `K`. The hypothesis `E<W` gives the positive
second denominator. The manuscript does not divide by an empty class.

The lower bound for the dyadic weight is valid. At `N=64`, its relaxed
difference from `N/2` is `55 log 2-32>0`; the printed derivative is positive
for every larger real `N`. The estimate for `E` is also safely valid at
64. Therefore `(M-E)/(W-E)<=4 log N` holds, including `H=0`.

For the dyadic partition, the use of `L=h+1` is correct for a closed block
whose diameter is `h`. Its number of integer indices is `h+1`. Because
`L>A/(10 log(2A))`, the number of blocks is less than
`10 log(2A)+1`, and the weaker printed bound follows. The increasing
function `t/log(2t)` makes every later anchor admissible. The final block
may be a singleton, and the endpoint `2A` belongs only to the next dyadic
interval. Substituting `A=2^j` yields exactly the indices and coefficients
in (13), including `X=64` and nonintegral `X`.

### The optimized coefficient

For a fixed prime, the digit-sum form of Legendre's formula gives
`v_p(N!)=N/(p-1)+O(log N)`. The division by four changes only the constant
term at two. Thus the aligned weight after the two-class partition is

$$
W_N=cN+O(\log N),\qquad c=\log2+\tfrac12\log3.
$$

For fixed `0<alpha<c`, the denominator in each class is
`(c-alpha)N+O(log N)>0` eventually. Adding two class bounds gives the
coefficient `2/(c-alpha)` in (15). The dependence of the error is on the
anchor and fixed parameter, so the tail bound applies simultaneously to
every sufficiently late adaptive block.

The recursion advances by `floor(alpha N/log(2N))+1`, which is positive
and has relative size `alpha/log N+o(1/log N)`. Its integral increment for
`F(t)=(log t)^3/3` is `(alpha+o(1))log N`. Dividing the local count by this
increment gives `2/[alpha(c-alpha)]+o(1)`. Telescope before dividing by
`(log X)^3`; the factor `1/3` must be retained and is retained. The final
successor endpoint differs from `X` by `O(X/log X)`, contributing only
`O(log X)` to `F`. Finally

$$
\alpha(c-\alpha)\le c^2/4
$$

with equality at `alpha=c/2`, producing the stated constant. No bound
uniform over varying choices of `alpha` is needed, since one fixed optimum
is chosen.

## Polynomial proof audit

### Determinant and all prime valuations

The basis polynomial of degree `j=r ell+i` is `X^iP(X)^ell`; its leading
coefficient is `a^ell`. The change-of-basis matrix is triangular, so its
determinant is exactly `a^J`. Every evaluation column contains its claimed
power of `M`. The Vandermonde determinant is nonzero for distinct integer
arguments, even if some polynomial values vanish. Hence

$$
U=a^JD/M^J\in\mathbb Z\setminus\lbrace0\rbrace.
$$

This is divisibility of integers. Primes dividing the content, leading
coefficient, discriminants, or resultants remain included in `M`; no local
simple-root bound is used to justify this baseline divisibility.

The leading coefficient factor is essential. For example,
`P=2X(X-1)`, `M=4`, and representatives `2,3,4` give `r=2`, `J=1`,
and `D=2`. Then `4` divides `aD=4`, but does not divide `D`.
The manuscript keeps this factor throughout.

Grouping the floor sum by residues modulo `r` proves (D2). Its error bound
is valid even when the intermediate lower estimate for `J` is negative.
There is no hidden assumption `k>=r`.

### Good prime, multiplicities, and the quotient

Since `a=c product lc(F_j)^{e_j}`, a prime avoiding `a` avoids the content
and the leading coefficient of every factor. Avoiding `disc(R)` preserves
the squarefree reduction and separates the factors' root classes. A single
fixed such prime suffices. If it has no root, the stated finite exclusion
for `n>=p` follows directly.

In a root class belonging to `F_j`, all other factors and the content are
units. The required precision is therefore `ceil(E/e_j)`, not `E`.
The unique simple-root lifting is applied to `F_j`, not to the possibly
repeated polynomial `P`. The revised proof handles a zero polynomial value
without applying a finite valuation to zero.

The distinction is substantive: for `P=X^2(X-1)`, `p=3`, `E=3`, both
`x=9` and `y=18` lie in the zero class and have polynomial values divisible
by `27`, while their difference is divisible by `9` and not by `27`.
The corrected precision `ceil(3/2)=2` is exactly the one available.

Each pair contributes `ceil(E/e)` to `v_p(D)`. The quotient already
contains the denominator contribution `JE`, so only

$$
T\lceil E/e\rceil-JE
$$

is additional. It is nonnegative because `J<=T/r` and `e<r`. Its use as
an absolute-value lower bound is justified by the nonzero integrality of
`U`. This neither discards bad primes nor counts the good prime twice.

Writing `epsilon_k=1/r-J/T`, the algebra in corrected (P2) is sound even
when `log M-log|a|-E log p` is negative: replacing that bracket by the
larger `log M` weakens the inequality in the permitted direction. The
case `E=0` uses only `|U|>=1` and is valid separately.

### Constants, pure powers, and asymptotic quantifiers

The root-height estimate follows from domination by the leading term once
`|x|>=max(1,2A/|a|)`. The complementary compact range is included in `C_x`.
Absolute values make the argument valid for negative `s`, negative leading
coefficient, and negative roots.

At `M=N!`, the elementary estimate `E>=N/(2p)` supplies `Gamma N`.
The chosen `N_0` and window parameter each use at most `Gamma N/4`; the
remaining half yields exactly `K=2(r-1)/(r Gamma)`. The constants depend
only on the fixed data and one fixed prime. No equidistribution, density of
good primes, or exceptional set depending on `N` is invoked.

The integer block length in the polynomial proof is deliberately different
from the Brown proof: it uses at most `h` indices, hence diameter at most
`h-1`. Both constructions are valid. The printed `N_1` ensures `h>=1`
and the floor lower bound. The initial allowance `2N_1` covers every dyadic
block whose anchor lies below `N_1`; the extra small-index sum terms in
(G4) are positive and harmless. The subsequent sum is cubic in `log X`,
not quadratic.

For a one-root polynomial the squarefree degree is one, and `e=r`; the
positive gain used in the counting proof vanishes. The separate proof is
therefore necessary. Bertrand's theorem supplies a prime strictly above
`n/2` also for odd `n`: apply it to `floor(n/2)` and use integrality.
For `n>max(4,2|cs|)`, this prime avoids `cs`, occurs once in `n!`, and
cannot have valuation a positive multiple of `e>=2` on the pure-power
side. The same argument proves the explicitly stated cutoff for general
`cQ^e`. Its nontrivial prime-existence input is unconditional.

Together the one-root case, the rootless-good-prime case, and the positive
gain case exhaust the fixed polynomials of degree at least two. There is
no missing repeated-root or nonmonic family. The denominator-clearing
extension is valid only with fixed data, as stated.

## Objections found and corrected

The first polynomial version omitted four addition signs: in (P1), in (P2),
in the expansion involving `epsilon_k`, and in (H9). These were not merely
harmless notation when read literally. The following regressions distinguish
the correct addition from the original multiplication.

1. Take `P=X(X-1)`, `M=256`, `p=2`, `x=(256,512,768)`, and `B=512`.
   Then `r=2`, `e=1`, `J=1`, `T=3`, and `E=8`. Every hypothesis of the
   packing lemma holds. The original displayed right side of (P1), read as
   a product, is `128(log 2)^2/9`, approximately `6.8331095313`, whereas
   `log B=9 log 2`, approximately `6.2383246250`. The literal inequality is
   false. The corrected additive right side is `8 log 2`, which is valid.
2. Take the same polynomial, `M=30`, `p=2`, `x=(6,10)`, and `B=4`.
   Then `e=1`, `r=2`, `k=2`, and `E=1`. Since `a=1`, the original last
   product in (P2) vanished. Its right side was
   `log 4-(log 30)/2`, approximately `-0.3143043297`, while the left side
   is `(log 2)/2`, approximately `0.3465735903`. The corrected additive
   error term restores the valid inequality.

All four signs were corrected and reread. The integer status of `H` was
also made explicit. The zero-value case in the root-class proof now avoids
undefined finite valuation notation. The Brown citation's volume was
made internally consistent with the polynomial citation. This review did
not independently verify bibliographic priority or the external literature.

No outstanding mathematical repair is required for the reviewed statements.

## Independent finite stress calculations

The reviewer wrote a separate standard-library Python checker without reading
the authors' checkers or reports. It uses exact integer arithmetic for the
determinants, divisibility, strengthened quotient bounds, and combinatorial
packing checks. Bareiss elimination evaluates the determinant independently
of the direct Vandermonde product. Logarithms are used only to display the
two malformed-formula counterexamples and the numerical leading coefficient.

The original independent execution completed successfully with exit code 0.
The exact checker has since been copied into the repository; reproduce it
from the repository root with:

```sh
python3 scripts/analysis/brown_count_hostile_checks.py
```

The original execution used
`/workspace/scratch/8877bc068a0b/hostile_brown_packing_checks.py`.
The reviewer confirmed that the original and repository copies are
byte-for-byte identical; both have SHA-256
`e7e948b114c69069080730ec76dd75e0899ca5f9f3290708c840fe65a33d6a9f`.

| Check | Cases and range | Result |
| --- | --- | --- |
| Exact floor sum and normalized error | 7,905 pairs, `2<=r<=32`, `2<=k<=256` | All passed |
| Evaluation determinant versus Vandermonde | 1,857 cases; ten fixed polynomial constructions, degrees 2–5, signed content, 25 moduli from 1 through 210, up to ten representatives | All passed |
| Determinant cases with a prime shared by modulus and leading coefficient | 1,041 of the preceding cases | All passed |
| Determinant cases including a zero polynomial value | 552 of the preceding cases | All passed |
| Root-class quotient and corrected (P2) | 2,150 cases, primes 2, 3, 5, 7, 13; `1<=E<=5`; multiplicities through four; mixed moduli | All passed |
| Full-block signed CRT agreement identity | 41,419 pairs at factorial anchors 4, 5, 8, 12, 16, 20, 24 | All passed |
| Squared-gcd identity with all four sign choices | 12 pairs from the known indices 4, 5, 7 | All passed |
| Weighted binary packing | All 65,535 nonempty subsets of sixteen five-coordinate sign vectors with weights `(13,7,5,3,2)` and fixed first coordinate; 140 subsets meet `E<W` | All applicable cases passed |
| Malformed (P1) and (P2) regressions | The two exact input examples above | Both original displays fail; corrected displays pass |

The integer version of corrected (P2) used by the checker is, with
`B=max x_i-min x_i`,

$$
p^{(r-e)(k-1)E}M^{e\max(k-r,0)}
\le B^{re(k-1)}|a|^{e(k-1)}M^{e\max(r-k,0)}.
$$

It follows by multiplying the logarithmic inequality by `re(k-1)` and
moving the possible negative power of `M` to the other side. This avoids
floating-point tolerance in that check.

The CRT and determinant inputs are generic congruence examples, not newly
found Brown solutions. The checks do not extend any published Brown search
range. They are targeted arithmetic regressions supporting the written
review; the universal statements are justified by the proofs audited above.

## Limits of the accepted conclusions

The count is over indices. Arbitrarily many choices of integer roots for one
index are not being counted independently. Constants in the polynomial
theorem are allowed to depend on the polynomial and multiplier; this review
does not establish a bound uniform over a varying family.

A cumulative cubic logarithmic bound permits an infinite sufficiently sparse
set of indices. The Brown theorem supplies no effective last possible index,
and the polynomial theorem supplies such a cutoff only in the specifically
identified finite cases. In particular, `P=X^2-1` is not a pure power and has
two distinct complex roots, so C6.7 does not convert the Brown count into a
finiteness proof.

The accepted mathematical dependency chain is unconditional. Recognition of
these written deductions as `derived` under the repository's evidence rules
must remain separate from any claim that their full statements have been
formalized in Lean or independently checked by a human.
