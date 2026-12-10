# Brocard–Ramanujan: audit and research extension

**Date:** 10 December 2026  
**Repository:** [glorpware/brocard-problem](https://github.com/glorpware/brocard-problem)  
**Inspected revision:** `560e24a4f789da5a76ce2b73696b039e8d1effcf`  
**Equation:** \(n!+1=m^2\), with \(n\ge0\) and \(m>0\). Allowing negative \(m\) adds the corresponding negative square roots.

## Executive findings

The attached discussion contains correct exact reformulations, but its final proposed prime-interval theorem is false. The December repository has already developed considerably beyond that discussion. The useful next step is to preserve its exact arithmetic, correct the false sieve target, and concentrate on estimates that connect local prime-power information to the required integer size.

This report establishes or verifies the following points.

1. **The first-interval target fails.** At each of \(n=12,15,23\), \(n!+1\) is not a square, yet it is a square modulo every positive integer whose prime factors are at most \(2n\). Neither larger powers of those primes nor their composite products repair the proposed universal test on \((n,2n]\).
2. **The complete higher-power test is explicit.** For odd \(p\), write \(A=p^v u\), \(p\nmid u\). Then \(A\) is a square modulo every power of \(p\) exactly when \(v\) is even and \(u\) is a quadratic residue modulo \(p\). In a failing case the first obstructing power is \(p^{v+1}\). In particular, passing a zero-residue test modulo \(p^2\) is insufficient.
3. **All primes at most \(n\) are locally soluble.** For \(n\ge4\), \(n!+1\) is a square in every \(\mathbb Z_p\) with \(p\le n\). A method using these primes must retain a height restriction or the exact allocation of the factorial prime powers.
4. **Any fourth solution needs substantial prime powers in both neighbors.** A classical explicit bound on the product of primes, together with the published search through \(10^9\), implies that each of \(m-1\) and \(m+1\) must contain a prime to exponent at least ten. Thus the three known solutions are the only ones with either neighbor 10-free. This is a deduction presented here; no claim of priority is made.
5. **Prime allocation yields quantitative restrictions.** Each normalized factor \(a,a+1\), where \(a(a+1)=n!/4\), needs at least \((2e^{\gamma-1/2}-o(1))\sqrt n/\log n\) distinct prime factors. The lower coefficient doubles for the odd factor. The assignment of 3 gives further explicit coefficients.
6. **A new bounded check reproduces the counterexamples.** Two independent methods agree on all 72,576 pairs \((n,p)\) with \(8\le n\le1000\) and \(n<p\le2n\). These computations are an audit of the proposed sieve, not an extension of the global search record.

No complete resolution follows. The primary sources inspected still treat the integer problem as open. The 2026 polynomial result concerns a different factorial over finite-field polynomial rings. [S1], [S4], [S9]

## 1. Scope, provenance, and evidence

### 1.1 Attached material

The four supplied files describe a July 2026 conversation and its export metadata:

| File | Role in this review |
|---|---|
| `conversation.md` | Main mathematical discussion, exact reductions, proposed theorems and literature assertions |
| `branches.md` | Earlier alternate answers and their mathematical framing |
| `exported_details.md` | Auxiliary exported material, used to distinguish tentative statements from finished arguments |
| `metadata.json` | Provenance, message organization and source references |

The metadata describes 206 message records, including 197 assistant and nine user records. It does not turn a mathematical claim into evidence merely by retaining its provenance. In particular, the export contains no tool-message records certifying its computational assertions. The new executable checks supplied with this report make the relevant numerical claims reproducible.

The main discussion has 5,335 lines. Its own earlier example gives \(n=23\) and witness prime 59; the later universal proposal restricts the witness to primes at most 46. This internal inconsistency was a useful audit signal.

### 1.2 Repository review

The repository was inspected through the GitHub connector at the revision above. The review covered the README, claim index, research synthesis, proof dependency tree, prescribed smooth-neighbor overview, and the relevant modular, prime-prefix, conditional-abc and literature files. It was not a line-by-line audit of every file in the repository.

The relevant existing branches include:

| Branch or document | Relevance |
|---|---|
| [P: the problem][R-P] | Distinguishes known solutions, published searches and bounded Lean certificates |
| [B: modular methods][R-B] | Correct Wilson reduction, fixed-window limitations and finite witness calculations |
| [B: witness scales][R-BW] | Studies how the witness window changes with the index |
| [R: prime-prefix roots][R-R] | Retains factorial prime powers together with an upper bound on a possible root |
| [E: two-prime obstruction][R-E2] | Uses the factorial depths at 2 and 3 in a broader smooth-neighbor family |
| [Conditional synthesis][R-S] | Separates ordinary abc, explicit numerical hypotheses and remaining intervals |
| [Prescribed smooth neighbors][R-T] | Catalogues the stronger restrictions already obtained for small prime support |

The repository reports a Lean certificate through \(n=100000\), further interval certificates, and substantially larger specialized computations. Those reports were read here; the full Lean project and the historic \(10^9\) or \(10^{15}\) searches were not rebuilt or rerun. The new proofs below are written mathematical arguments checked independently in this review, not newly kernel-verified Lean declarations.

The repository adopts ordinary abc as a standing research hypothesis. It also records E1.43, an announced explicit abc inequality, as a separate hypothesis without a published proof. This report preserves that distinction. A proof assistant verifying a deduction from an explicit hypothesis does not prove the hypothesis. [R-S], [R-E]

## 2. The exact arithmetic that should remain central

For \(n\ge4\), the factorial is divisible by 8. Consequently a possible square root is odd. Write

\[
m=2a+1,\qquad N_n=\frac{n!}{4}.
\]

Then

\[
n!+1=m^2
\quad\Longleftrightarrow\quad
a(a+1)=N_n.
\tag{2.1}
\]

Because adjacent integers are coprime, every full prime-power factor of \(N_n\) must be assigned to exactly one neighbor. If

\[
N_n=\prod_{p\le n}p^{e_p},\qquad
e_2=v_2(n!)-2,\quad e_p=v_p(n!)\ (p\text{ odd}),
\]

then a solution requires a partition of these complete factors into two products differing by one. A divisor \(d\mid N_n\) is *unitary* if \(\gcd(d,N_n/d)=1\); the sought factors are complementary unitary divisors.

The known solutions become

| \(n\) | \(m\) | \(a\) | \(a+1\) | \(N_n\) |
|---:|---:|---:|---:|---:|
| 4 | 5 | 2 | 3 | 6 |
| 5 | 11 | 5 | 6 | 30 |
| 7 | 71 | 35 | 36 | 1260 |

There is also a correct odd-part formulation. Put

\[
E=v_2(n!)-2,\qquad O=\frac{n!}{2^{v_2(n!)}}.
\]

Exactly one of \(a,a+1\) is even, so the two neighbors must be \(2^E u\) and \(v\), where

\[
uv=O,\qquad \gcd(u,v)=1,\qquad v=2^E u\pm1.
\tag{2.2}
\]

These formulations preserve the factorial exponents, the complementary product and the unit gap. Merely asking for two consecutive \(n\)-smooth numbers loses the prescribed exponents. Merely imposing \(M\mid a(a+1)\) loses the exact product unless an appropriate height restriction is retained.

For example, \(224\cdot225=5(8!/4)\). This pair carries the required factorial powers of 2 and 3 and is 8-smooth, but it is not a solution of (2.1). This false positive already appears in the repository's broader prescribed-depth program. [R-T]

Likewise, a smooth–rough–smooth triple is only a necessary pattern: at \(n=8,m=11\), both 10 and 12 are 8-smooth and 11 has no prime divisor at most 8, but \(11^2-1\ne8!\).

## 3. Correcting the moving-prime sieve

### 3.1 Wilson's reduction is valid

Let \(p=n+k\) be prime and put \(t=(k-1)!\). Since

\[
(p-1)!=n!\prod_{j=1}^{k-1}(p-j)
\equiv n!(-1)^{k-1}t\pmod p,
\]

Wilson's theorem gives

\[
n!t\equiv(-1)^k\pmod p.
\]

In particular,

\[
t^2(n!+1)\equiv t\bigl(t+(-1)^k\bigr)\pmod p.
\tag{3.1}
\]

Because \(p\nmid t\), multiplication by \(t^2\) preserves squarehood, including the zero residue. Thus (3.1) is an exact and useful modular test. For small \(k\), it requires a short factorial tail rather than the full factorial.

### 3.2 A squarefree simplification can wrongly reject a known solution

The attachment replaces the integer on the right of (3.1) by its squarefree kernel. That simplification needs an exception at every prime dividing the square factor that was removed.

For \(k=6\),

\[
t(t+1)=120\cdot121=30\cdot22^2.
\]

Its squarefree kernel is 30. At \(p=11,n=5\),

\[
\left(\frac{30}{11}\right)=-1,
\]

but \(5!+1=11^2\), whose residue modulo 11 is zero. Cancelling \(22^2\) modulo 11 is invalid. The current repository explicitly recognizes this exception. The safest implementation evaluates the unreduced right side of (3.1), or tracks the removed factor and handles its prime divisors separately. [R-B]

### 3.3 The proposed universal interval theorem is false

The later attachment proposes that every \(n\ge8\) admits a prime \(n<p\le2n\) at which \(n!+1\) is a nonsquare, possibly detected by a failed \(p^2\) lift in the zero case.

Take

\[
A=23!+1=25\,852\,016\,738\,884\,976\,640\,001.
\]

All primes in \((23,46]\) are accounted for below:

| \(p\) | \(A\bmod p\) | A square root modulo \(p\) |
|---:|---:|---:|
| 29 | 23 | 9 |
| 31 | 20 | 12 |
| 37 | 25 | 5 |
| 41 | 23 | 8 |
| 43 | 11 | 21 |

Every residue is a nonzero square. There is no zero-residue case for a \(p^2\) test to eliminate. Nevertheless,

\[
A\equiv39\pmod{59},\qquad39^{29}\equiv-1\pmod{59},
\]

so \(A\) is not an integer square. An entirely integer check also gives, for \(r=160\,785\,623\,545\),

\[
A-r^2=130\,518\,272\,976>0,
\]
\[
(r+1)^2-A=191\,052\,974\,115>0.
\]

The attachment already listed \(n=23\) with the witness 59 in its earlier computational examples. Its later restriction to \(p\le46\) contradicts that example.

**What this refutes:** the assertion for every \(n\ge8\). **What it leaves open:** a suitably formulated eventual assertion after a larger cutoff. No eventual assertion is established by the present finite check.

## 4. The stronger local-solubility result

### 4.1 Every prime at most \(n\) admits all lifts

**Proposition 4.1.** For every \(n\ge4\), \(A_n=n!+1\) is a square modulo every positive integer whose prime factors are at most \(n\), with no restriction on the exponents of those primes.

**Proof.** At an odd prime \(p\le n\), \(A_n\equiv1\pmod p\). The roots \(\pm1\) are simple. If \(x_j^2\equiv A_n\pmod{p^j}\), choose \(t\pmod p\) satisfying

\[
2x_jt\equiv\frac{A_n-x_j^2}{p^j}\pmod p.
\]

The coefficient \(2x_j\) is invertible, so \(x_{j+1}=x_j+t p^j\) lifts the root. At 2, \(A_n\equiv1\pmod8\), which is exactly the square-unit condition in \(\mathbb Z_2\). Roots exist at every power of 2. Finally the Chinese remainder theorem combines the roots at the prime-power factors of any allowed modulus. \(\square\)

This is stronger than the observation that a fixed modulus eventually divides \(n!\). The modulus may change with \(n\), and its exponents may exceed the factorial exponents by an arbitrary amount. Squarehood remains locally possible at every old prime.

The proposition does not invalidate methods using those primes with extra global information. The missing information is that one *small ordinary integer* must realize the local choices while retaining the exact factorial factorization.

### 4.2 Three counterexamples survive every \(2n\)-smooth modulus

**Proposition 4.2.** For \(n\in\{12,15,23\}\), \(n!+1\) is a nonsquare but a square modulo every positive modulus with prime divisors at most \(2n\).

By Proposition 4.1, it remains to check primes in \((n,2n]\). For \(n=23\), the preceding table supplies simple roots. For the other two indices:

| \(n\) | \(p\) | \((n!+1)\bmod p\) | One root modulo \(p\) |
|---:|---:|---:|---:|
| 12 | 13 | 0 | See the valuation calculation below |
| 12 | 17 | 13 | 8 |
| 12 | 19 | 11 | 7 |
| 12 | 23 | 13 | 6 |
| 15 | 17 | 2 | 6 |
| 15 | 19 | 17 | 6 |
| 15 | 23 | 9 | 3 |
| 15 | 29 | 7 | 6 |

In the exceptional zero case,

\[
12!+1=13^2\cdot2\,834\,329,
\qquad2\,834\,329\equiv4\pmod{13}.
\]

The unit factor has a simple square root at 13, so multiplying its lifts by 13 gives roots of \(12!+1\) at every 13-adic precision. All other roots lift directly. Chinese remaindering proves the proposition's local assertion.

Nonsquareness is certified outside the permitted prime support:

\[
12!+1\equiv17\pmod{29},\quad17^{14}\equiv-1\pmod{29},
\]
\[
15!+1\equiv19\pmod{37},\quad19^{18}\equiv-1\pmod{37}.
\]

Together with the certificate at 59 for \(n=23\), this completes the proof. Larger powers of the original interval primes cannot remove these counterexamples.

## 5. Completing the higher-prime-power analysis

### 5.1 The valuation and unit criterion

Let \(p\) be odd and write \(A=p^v u\) with \(p\nmid u\). Then

\[
A\text{ is a square in }\mathbb Z_p
\iff v\text{ is even and }
\left(\frac{u}{p}\right)=1.
\tag{5.1}
\]

Necessity follows because squaring doubles the valuation and squares the remaining unit. Conversely, a square root of \(u\pmod p\) lifts to \(\mathbb Z_p\); multiplying it by \(p^{v/2}\) gives the desired root.

If (5.1) fails, every modulus \(p^j\) with \(j\le v\) sees zero. Modulo \(p^{v+1}\), an odd \(v\) cannot be a square valuation, and for even \(v\) a nonsquare unit cannot be the reduced square of a unit. Thus the first failing exponent is exactly \(v+1\).

For a nonzero square residue modulo \(p\), higher powers cannot add an obstruction. They only add information in the zero-residue branch. That is a useful algorithmic distinction.

### 5.2 Passing \(p^2\) can still fail at \(p^3\)

For \(n=23,p=47\), exact arithmetic gives

\[
23!+1\equiv19\cdot47^2=41971\pmod{47^3},
\]

and

\[
19^{23}\equiv-1\pmod{47}.
\]

So the valuation is two, but the unit is a nonsquare. The number passes \(47^2\) and fails \(47^3\).

A second example directly concerns the \(p=n+1\) Wilson-prime branch:

\[
562!+1\equiv290\cdot563^2=91\,921\,010\pmod{563^3},
\]
\[
290^{281}\equiv-1\pmod{563}.
\]

Here too the valuation is two and the unit is a nonsquare. Requiring \(p^2\mid(p-1)!+1\) is therefore necessary but does not complete the square test even at that same prime.

### 5.3 Least prime base versus least numerical modulus

| \(n\) | First nonresidue prime | Smallest prime base with any local failure | First failing power at that base |
|---:|---:|---:|---:|
| 12 | 29 | 29 | 29 |
| 14 | 31 | 23 | \(23^2=529\) |
| 15 | 37 | 37 | 37 |
| 23 | 59 | 47 | \(47^3=103823\) |

Ordering by prime base is different from ordering by modulus size. For example, 59 is numerically smaller than \(47^3\). Higher lifting supplies an additional certificate, but it need not supply the cheapest certificate.

## 6. Quantitative restrictions on any further solution

The deductions in this section use established prime estimates and exact factorial arithmetic. They are presented with proofs and do not assert new priority in the literature.

### 6.1 A 10-free classification from the published search

For a positive integer \(d>1\), define

\[
K(d)=\max_{p\mid d}v_p(d),\qquad
\vartheta(n)=\sum_{p\le n}\log p.
\]

Let \(d\) be either \(m-1\) or \(m+1\) at a hypothetical solution. Since \(d\mid n!\),

\[
\log d\le K(d)\vartheta(n).
\]

For \(m\ge3\), either choice also satisfies \(n!\le2d^2\). Hence

\[
K(d)\ge\frac{\log(n!)-\log2}{2\vartheta(n)}.
\tag{6.1}
\]

Rosser–Schoenfeld's Theorem 9 gives \(\vartheta(x)<1.01624x\) for \(x>0\). The elementary lower estimate \(\log(n!)\ge n(\log n-1)\) then yields

\[
K(d)>\frac{\log n-1-(\log2)/n}{2.03248}.
\tag{6.2}
\]

The right side is increasing in \(n\). At \(10^9\) it exceeds 9.704. Therefore each neighbor has \(K(d)\ge10\) at any solution with \(n\ge10^9\). Combining this with the published Berndt–Galway search gives:

> **Corollary.** The only positive solutions for which at least one of \(m-1,m+1\) is 10-free are \((4,5),(5,11),(7,71)\).

Here *10-free* means that no prime tenth power divides the integer. The primes supplying the large powers on the two sides need not be the same. The condition therefore produces no contradiction with \(\gcd(m-1,m+1)=2\). [S2], [S5]

At \(n=10^{15}\), the right side of (6.2) exceeds 16.501. If the larger publicly reported computation is accepted as an input, the analogous conclusion is 17-free. That stronger numerical corollary has the extra provenance dependency of the reported \(10^{15}\) search. [S3]

For context, Naciri's 2025 theorem classifies the 7-free case and establishes finiteness when one neighbor has bounded prime support or bounded prime exponents. The preceding calculation sharpens the particular free-exponent condition using a classical explicit prime-product bound. [S4]

### 6.2 Each normalized factor needs many distinct primes

Now use \(a(a+1)=n!/4\) and let \(d\in\{a,a+1\}\). Both factors satisfy

\[
\log d\ge\tfrac12\log(n!)-O(1).
\tag{6.3}
\]

Let \(t=\omega(d)\), the number of distinct prime divisors. If \(p_j\) denotes the \(j\)-th prime, Legendre's bound and the decreasing function \(\log x/(x-1)\) imply

\[
\frac{\log d}{n}
\le\sum_{p\mid d}\frac{\log p}{p-1}
\le\sum_{j=1}^{t}\frac{\log p_j}{p_j-1}.
\tag{6.4}
\]

The standard prime sum is

\[
\sum_{p\le x}\frac{\log p}{p-1}
=\log x-\gamma+o(1),
\tag{6.5}
\]

where \(\gamma\) is Euler's constant. It follows, for example, by adding the convergent correction \(\sum_p\log p/[p(p-1)]\) to the prime harmonic logarithm formula of Rosser–Schoenfeld; Axler also records the needed constant. [S5], [S6]

The quantity \(t\) must grow in any unbounded family of such factors: otherwise the right side of (6.4) would stay bounded while \(\log d/n\) grows. Combining (6.3)–(6.5) with Stirling's formula gives

\[
\log p_t\ge\tfrac12\log n+\gamma-\tfrac12+o(1).
\]

Write

\[
c_*=e^{\gamma-1/2}=1.0802750286\ldots.
\]

Then \(p_t\ge(c_*-o(1))\sqrt n\). The prime number theorem converts this to

\[
\boxed{\omega(d)\ge(2c_*-o(1))\frac{\sqrt n}{\log n}.}
\tag{6.6}
\]

The precise interpretation is: for every \(\varepsilon>0\), all sufficiently large solution indices satisfy \(\omega(d)\log n/\sqrt n\ge2c_*-\varepsilon\). No assumption of infinitely many solutions is needed.

This is related to the repository's R3.20 scale \(c_*\sqrt n\) for factorial prime prefixes. The same prime mass now supplies a restriction on the number of primes in each individual factor. [R-R]

### 6.3 The allocation of 2 and 3 strengthens the coefficients

Suppose a fixed finite set \(S\) of primes is absent from \(d\). Put

\[
W(S)=\sum_{p\in S}\frac{\log p}{p-1}.
\]

Replacing the first \(t\) primes in (6.4) by the first \(t\) allowed primes subtracts \(W(S)\) from (6.5). Therefore

\[
\boxed{\omega(d)\ge
\left(2c_*e^{W(S)}-o(1)\right)\frac{\sqrt n}{\log n}.}
\tag{6.7}
\]

One normalized factor is odd and thus omits 2. Recording the location of 3 gives the following necessary coefficients multiplying \(\sqrt n/\log n\):

| Allocation | Even normalized factor | Odd normalized factor |
|---|---:|---:|
| No restriction on where 3 goes | \(2c_*\approx2.16055\) | \(4c_*\approx4.32110\) |
| 2 and 3 on the same side | \(2c_*\approx2.16055\) | \(4\sqrt3c_*\approx7.48436\) |
| 2 and 3 on opposite sides | \(2\sqrt3c_*\approx3.74218\) | \(4c_*\approx4.32110\) |

These inequalities use no abc hypothesis. They provide additional constraints for the repository's allocation cases. They remain much smaller than the total number \(\pi(n)\sim n/\log n\) of available primes, so they do not exclude either case on their own.

### 6.4 Exact finite support bounds

An integer version avoids asymptotic errors. Sort the full factors \(p^{v_p(N_n)}\) by their numerical sizes:

\[
b_1\ge b_2\ge\cdots\ge b_{\pi(n)}.
\]

At a solution, \(a=\lfloor\sqrt{N_n}\rfloor\). If

\[
b_1\cdots b_t<\lfloor\sqrt{N_n}\rfloor,
\]

neither neighbor can contain at most \(t\) prime factors. For the odd side, omit the 2-block; for the even side, force it into the initial product before maximizing over the other blocks.

The supplied integer calculation gives:

| \(n\) | Available primes | Minimum on either side | Minimum on even side | Minimum on odd side |
|---:|---:|---:|---:|---:|
| 8 | 4 | 2 | 2 | 3 |
| 23 | 9 | 3 | 3 | 4 |
| 100 | 25 | 4 | 4 | 7 |
| 1000 | 168 | 10 | 10 | 17 |
| 10000 | 1229 | 26 | 26 | 45 |

For \(n=8\), the side-specific minimum counts sum to five while only four primes are available, so this elementary size condition already excludes the partition. For the larger rows the counts are compatible; compatibility is not evidence that an adjacent pair exists.

## 7. Where the global difficulty remains

### 7.1 Local roots and bounded integer roots are different requirements

The local-solubility proposition does not make the repository's prime-prefix method redundant. Define

\[
M(n,y)=\prod_{p\le y}p^{v_p(N_n)},\qquad
H_n=\max\{h\in\mathbb Z_{\ge0}:h(h+1)\le N_n\}.
\]

Every solution supplies a positive root \(a\le H_n\) of

\[
M(n,y)\mid a(a+1).
\]

Let \(r(n,y)\) be the least positive root. Then

\[
r(n,y)>H_n
\tag{7.1}
\]

is an exclusion certificate. At the full modulus \(M=N_n\), it is exact: a positive root below \(H_n\) has \(0<a(a+1)\le N_n\), and divisibility forces equality.

The root \(M-1\) always exists. Thus a prefix with \(M-1\le H_n\) cannot certify exclusion. This is an elementary limitation on certificate size, separate from the much harder distribution of the other CRT roots.

The repository has developed this distinction in R3.19–R3.24, including a certificate covering a finite interval with one common modulus. A prospective improvement should bound the smallest allowed integer root, not merely show that each prime has locally permissible roots. [R-R]

### 7.2 An unrestricted nonresidue witness is equivalent to nonsquareness

For a fixed \(n\), the integer \(A_n=n!+1\) is fixed. Wilson's formula changes how its residue is evaluated; it does not create a different underlying integer for each prime.

If \(A_n=D r^2\) with squarefree \(D>1\), the quadratic character associated with \(D\) is nonprincipal and has prime nonresidues. Conversely, a square has no prime nonresidue. Thus an assertion that every \(n\ge8\) has some nonresidue prime with no upper restriction is another form of the original conjecture. A witness theorem whose premise already assumes \(A_n\) is nonsquare cannot establish that premise.

This clarifies the current B3.1 wording: locating witnesses for **nonsolutions** can improve certification complexity, but it does not by itself prove that every new index is a nonsolution. [R-B]

### 7.3 What abc supplies

For the exact adjacent pair, let \(P_n=\prod_{p\le n}p\). Then

\[
\operatorname{rad}(a(a+1))=P_n.
\]

An abc bound applied to the coprime triple \((a,1,a+1)\) gives

\[
a+1<K_\varepsilon P_n^{1+\varepsilon}.
\]

Its logarithm is \(O(n)\) for fixed \(\varepsilon\), whereas

\[
\log(a+1)=\tfrac12 n\log n-\tfrac12n+O(\log n).
\]

The growth rates are incompatible for sufficiently large \(n\), establishing conditional finiteness. The absence of a usable numerical value for \(K_\varepsilon\) prevents this argument from identifying the last index. This is the distinction behind Overholt's conditional finiteness result. [S7]

For the repository's broader two-prime family, write

\[
B=a(a+1),\quad R=\operatorname{rad}(B),\quad E=B/R.
\]

Ordinary abc implies

\[
E<K_\varepsilon^2 R^{1+2\varepsilon}.
\tag{7.2}
\]

Prescribing only the factorial powers of 2 and 3 forces

\[
\log E\ge
\left(\log2+\tfrac12\log3\right)n-O(\log n)
=1.242453\ldots n-O(\log n).
\]

If the pair is \(n\)-smooth, \(\log R\le\vartheta(n)\sim n\). Choose fixed \(\varepsilon\) with \(1+2\varepsilon<1.242453\ldots\); (7.2) becomes impossible eventually. The argument controls pairs of arbitrary height, but still supplies no practical cutoff under ordinary abc alone. This is existing repository work, not a new theorem asserted by this review. [R-E2]

The separate E1.43 hypothesis provides enormous explicit constants, and the repository derives a bound \(n<2^{2^{90}-88}\) conditional on its \(j=0\) case. An explicit bound of that size is not a computational classification. The assumption, deduction, numerical endpoint and finite verified interval must remain separate evidence items. [R-E], [R-S]

## 8. Literature corrections and research status

### 8.1 Counting results are stronger than the attachment reports

Bui–Pratt–Zaharescu prove, for a fixed integer polynomial \(P\) of degree at least two and nonzero fixed \(s\),

\[
\#\{N\le n<2N:s\,n!=P(x)\text{ for some integer }x\}
\le C(P,s)N^{33/34}.
\]

Their stated Brocard consequence is \(\#\{n\le N:n!+1\text{ square}\}\ll N^{33/34}\). This supersedes the attachment's emphasis on density zero. It still allows infinitely many sparse exceptions. The current repository already cites this work. [S1]

### 8.2 Search bounds have different evidence histories

| Range | Source | Meaning in this report |
|---|---|---|
| \(n\le10^9\) | Berndt–Galway, 2000 | Published computational exclusion; used as an input to the 10-free corollary |
| \(n\le10^{15}\) | Epstein–Glickman public project report, 2020 | Authors' report with implementation; not reproduced here |
| \(n\le100000\) | Repository P4 | Repository reports a Lean certificate; its full build was not repeated in this audit |
| \(8\le n\le1000\), \(n<p\le2n\) | This report's two implementations | Reproduced comparison of the proposed local tests |

The reported 49-of-50-test survivor in the larger search is a modular statistic. Passing many modular tests is not a statement about the real distance from a square. Probability estimates for independently random characters do not become theorems about the factorial sequence merely because a sieve uses many primes. [S2], [S3], [R-P]

### 8.3 Fixed smoothness and polynomial analogues do not settle the integer problem

Størmer/Pell techniques enumerate consecutive integers supported on a fixed finite prime set. In Brocard's problem the allowed primes grow with \(n\), and the factorial exponents are also prescribed. A theorem for one fixed prime set supplies no uniform last index. [S8]

The polynomial analogue solved by Takeda uses a different factorial in a finite-field polynomial ring. The author's institution explicitly distinguishes that result from the unresolved integer equation. It is relevant context rather than an integer classification. [S9]

## 9. Additional corrections to the attached argument

The following repairs are smaller than the first-interval counterexample but matter for a reliable research record.

| Attached claim or step | Correction |
|---|---|
| Discriminant of \(u(u+\delta)=O\), \(\delta=\pm1\) | It is \(1+4O\), not \(1+4\delta O\). For \(-u^2+\delta u=O\), it is \(1-4O\). In the proposed \(2^E\pm1\) moduli, these reproduce the original discriminant \(n!+1\). |
| A smooth–rough–smooth triple is an exact characterization | It is necessary; the factorial exponents and the exact product must also be imposed. |
| A sign choice \(\pm1\) describes every root of 1 at 2 | For modulus \(2^e\), \(e\ge3\), there are four roots of 1. Odd-prime sign descriptions require this separate 2-adic treatment. |
| Factorial growth alone excludes a square | The variable \(m\) also grows, at scale \(\sqrt{n!}\). Growth must enter a comparison with a genuinely restrictive second bound. |
| A probabilistic expectation is a deterministic exclusion | A model needs stated sampling and dependence assumptions; even a summable model expectation does not classify a deterministic sequence. |
| Repeated equivalent formulations progressively narrow the problem | An equivalence is useful when it exposes a tractable extra lemma. Rewriting without proving that lemma leaves the same solution set. |

The audit appendix locates the relevant passages by the supplied conversation's line numbers. Those references identify the reviewed export; they are not immutable repository source locations.

## 10. Concrete research program

### Priority 1: preserve the corrected modular claims and regression examples

Record the universal \((n,2n]\) proposal as refuted, with 12, 15 and 23 as permanent counterexamples. Keep the exact transformed residue (3.1), the full valuation/unit test (5.1), and the \(n=5,p=11\) squarefree-cancellation example together. These prevent a future implementation or proof attempt from silently restoring a disproved premise.

The next useful sieve result should have explicit quantifiers: either a bound on the least witness for indices already known to be nonsolutions, or an eventual exclusion theorem for all indices in a stated class. These are different achievements. Empirical success in a growing window is insufficient to exchange one statement for the other.

### Priority 2: add factor-capacity restrictions to actual allocation searches

The exact sorted-block bounds can prune impossible branches before a CRT or subset-product calculation. The odd factor's missing 2-block, and the assignment of the 3-block, should be retained explicitly. A worthwhile evaluation measures how many candidate partitions these bounds actually eliminate, in addition to checking that every known solution is preserved.

The new asymptotic coefficients predict stronger requirements on the factor missing the smallest primes. They suggest which allocation cases deserve separate estimates. Their immediate role is necessary-condition pruning; they do not supply a uniform contradiction.

### Priority 3: prove a bound on the least integer root

For a specified prime prefix, every unitary split \(uv=M\) yields a root through

\[
a=ut,\qquad t\equiv-u^{-1}\pmod v.
\]

A uniform lower bound on these small modular inverses at the necessary factorial height would address the actual missing step in (7.1). A bound for a typical split, a mean root, or a lattice covolume alone does not bound the minimum. An exceptional split can contain the entire difficulty.

The repository's interval-certificate work already provides a concrete finite model. Its best next extension is a theorem or a substantially improved uniform certificate that closes a specified remaining interval, with every size estimate explicit. [R-R]

### Priority 4: make one two-prime allocation effective

The existing abc deduction for the 2- and 3-adic depths is structurally stronger than repeating the full adjacent-factor abc proof: it applies to arbitrary heights and does not prescribe the other valuations. An effective bound for one allocation can be a meaningful partial result. The other allocation still has to be covered before claiming a Brocard classification.

The fixed small-support classifications in the repository provide boundary cases. They should be used as adversarial examples when proposing a uniform estimate, particularly the 8-smooth false positive \((224,225)\). The prime-support coefficients in Section 6 provide another quantitative check on candidate assertions. [R-T], [R-E2]

### Priority 5: connect finite verification to a justified tail

A larger finite search is valuable, but it becomes a classification only when an independently proved tail begins no later than its endpoint. Any proposed route should specify the exact tail theorem, its hypotheses, its numerical cutoff, and the finite range that must meet it.

For conditional work, ordinary abc, a numerical bound on an abc constant, and E1.43 should remain distinct inputs. For formal work, the mathematical statement and its English description must be checked as well as compilation. For computations, preserve ranges, algorithms, certificates and failures, not only successful output.

## 11. Reproduction and verification

The accompanying package uses the Python standard library. From its `reproducibility` directory run:

```bash
python local_square_audit.py --limit 1000
python factor_capacity.py
```

Run ordinary Python, without the `-O` option, because the verifiers use assertions to check agreement and exact identities.

The first program independently compares:

- Exact factorial integers, an Eratosthenes prime sieve and Euler's criterion.
- Trial primality, Wilson complementary factorials, explicit square-residue sets and adaptive factorial products modulo \(p^j\).

It verifies primality lists, residues, valuations, unit characters and the complete test profiles. The agreed result is:

| Test applied at every prime \(n<p\le2n\) | Survivors among \(8\le n\le1000\) |
|---|---|
| Square modulo \(p\) | 12, 14, 15, 23 |
| Square modulo \(p^2\) | 12, 15, 23 |
| Square at every power of \(p\) | 12, 15, 23 |

There are 72,576 tested pairs and 268 zero residues. Of the zero residues, 266 have valuation one. The other two are \((12,13)\), with square unit, and \((562,563)\), with nonsquare unit. The full local criterion adds a valid certificate for the latter but does not remove an additional surviving index in this range.

The canonical profile rows have SHA-256:

```text
224101cc29ebb40d52f68d9248393c6ef88c73655edf474709b0b91559e2fc61
```

The capacity program uses exact integer prime-power factors, multiplies them back to \(n!/4\), and uses an integer square root for the threshold. Its implementation and the support-count argument were independently checked. Its table is illustrative; the modular comparison is the computation with two complete independent implementations.

The package also contains the mathematical audit, the computation note, result JSON and a provenance manifest with input hashes. It does not include a new Lean proof of Brocard's conjecture. The remaining conclusion is the precise one: the corrections above are proved, the bounded checks are reproducible, and the general classification remains unresolved.

## Sources

### Primary mathematical and computational sources

- **S1.** H. M. Bui, K. Pratt and A. Zaharescu, *Power savings for counting solutions to polynomial-factorial equations*, Advances in Mathematics 422 (2023), 109021. Theorem 1.1. [Author preprint](https://arxiv.org/pdf/2204.08423); [DOI](https://doi.org/10.1016/j.aim.2023.109021).
- **S2.** B. C. Berndt and W. F. Galway, *On the Brocard–Ramanujan Diophantine Equation n! + 1 = m²*, The Ramanujan Journal 4 (2000), 41–42. Publisher abstract inspected for the reported \(10^9\) computation. [Publisher](https://link.springer.com/article/10.1023/A:1009873805276).
- **S3.** Epstein–Glickman, public computation project, findings reported for January–May 2020. [Project and findings](https://github.com/jhg023/brocard#findings).
- **S4.** A. M. Naciri, *On the Brocard–Ramanujan Equation with 7-Free Integers and Prime Powers*, Integers 25 (2025), A71. Theorem 1. [Journal PDF](https://math.colgate.edu/~integers/z71/z71.pdf); [DOI](https://doi.org/10.5281/zenodo.16881781).
- **S5.** J. B. Rosser and L. Schoenfeld, *Approximate formulas for some functions of prime numbers*, Illinois Journal of Mathematics 6 (1962), 64–94. Equations (2.8), (2.31), and Theorem 9, equation (3.32). [Original-paper scan](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf); [DOI](https://doi.org/10.1215/ijm/1255631807).
- **S6.** C. Axler, *Effective estimates for some functions defined over primes*, Integers 24 (2024), A34. Equations (18)–(19) and the intervening prime-sum estimate. [Journal PDF](https://math.colgate.edu/~integers/y34/y34.pdf).
- **S7.** O. Kihel and F. Luca, *Variants of the Brocard–Ramanujan equation*, Journal de Théorie des Nombres de Bordeaux 20 (2008), 353–363, introduction; discusses Overholt's conditional finiteness result. [Journal PDF](https://numdam.org/item/10.5802/jtnb.631.pdf). M. Overholt, *The Diophantine equation n! + 1 = m²*, Bulletin of the London Mathematical Society 25 (1993), 104. [DOI](https://doi.org/10.1112/blms/25.2.104).
- **S8.** J. Buzek, J. Hasan, J. Liu, M. Naehrig and A. Vigil, *Finding twin smooth integers by solving Pell equations* (2022). [Author preprint](https://arxiv.org/abs/2211.04315).
- **S9.** W. Takeda, *Brocard–Ramanujan problem for polynomials over finite fields*, Finite Fields and Their Applications 110 (2026), 102731. [DOI](https://doi.org/10.1016/j.ffa.2025.102731); [author institution's explanation](https://global.toho-u.ac.jp/research/pr-1580/).

### Repository sources at the inspected revision

[R-P]: https://github.com/glorpware/brocard-problem/blob/560e24a4f789da5a76ce2b73696b039e8d1effcf/branches/P-problem.md
[R-B]: https://github.com/glorpware/brocard-problem/blob/560e24a4f789da5a76ce2b73696b039e8d1effcf/branches/B-modular.md
[R-BW]: https://github.com/glorpware/brocard-problem/blob/560e24a4f789da5a76ce2b73696b039e8d1effcf/branches/B-witness-scales.md
[R-R]: https://github.com/glorpware/brocard-problem/blob/560e24a4f789da5a76ce2b73696b039e8d1effcf/branches/R-prime-prefix-roots.md
[R-E2]: https://github.com/glorpware/brocard-problem/blob/560e24a4f789da5a76ce2b73696b039e8d1effcf/branches/E-two-prime-obstruction.md
[R-E]: https://github.com/glorpware/brocard-problem/blob/560e24a4f789da5a76ce2b73696b039e8d1effcf/branches/E-conditional-abc.md
[R-S]: https://github.com/glorpware/brocard-problem/blob/560e24a4f789da5a76ce2b73696b039e8d1effcf/docs/conditional-synthesis.md
[R-T]: https://github.com/glorpware/brocard-problem/blob/560e24a4f789da5a76ce2b73696b039e8d1effcf/docs/prescribed-smooth-neighbours.md

- **R-P:** [Problem, finite search evidence and certificate design][R-P].
- **R-B:** [Modular methods][R-B].
- **R-BW:** [Witness scales][R-BW].
- **R-R:** [Prime-prefix roots and interval certificates][R-R].
- **R-E2:** [Two-prime prescribed-depth obstruction][R-E2].
- **R-E:** [Conditional abc statements and E1.43][R-E].
- **R-S:** [Conditional synthesis and evidence distinctions][R-S].
- **R-T:** [Prescribed smooth neighbors][R-T].

Repository claims remain at their recorded evidence status unless a proof or computation is explicitly reproduced above. Written derivations in this report are research supplements, with independent AI checking, and no claim of human peer review or new mathematical priority.

[S1]: https://arxiv.org/pdf/2204.08423
[S2]: https://link.springer.com/article/10.1023/A:1009873805276
[S3]: https://github.com/jhg023/brocard#findings
[S4]: https://math.colgate.edu/~integers/z71/z71.pdf
[S5]: https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf
[S6]: https://math.colgate.edu/~integers/y34/y34.pdf
[S7]: https://numdam.org/item/10.5802/jtnb.631.pdf
[S8]: https://arxiv.org/abs/2211.04315
[S9]: https://global.toho-u.ac.jp/research/pr-1580/
