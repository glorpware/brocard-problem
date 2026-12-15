# E1.22–E1.24, E1.27 and E1.43 — Factorial heights and radicals

### E1.43 Announced explicit rational abc inequality

**Plain statement:** For every integer $j\ge0$ and all coprime positive integers $u,v,w$ with $u+v=w$,

$$
w\le K_j\operatorname{rad}(uvw)^{1+1/(j+1)},\qquad
 K_j=2^{2^{2^{12j+90}}}.
$$

This is a hypothesis of the project. It is not proved here or anywhere in print. Levent Alpöge announced it in December 2026 and released a Lean archive that states it with the proof replaced by the placeholder `sorry`. The owner decided that the project assumes it, as it assumes ordinary abc. Its status in the claims database is `conjecture`. Every result below that uses it is conditional on it, and says which parameter $j$ it uses.

**Source.** The statement is in `AbcInequalityRationals.lean` of the released archive. [Original statement archive](https://alpo.ge/statements_only.tar.gz) · [Announcement](https://x.com/__alpoge__/status/2130080183470411888) · [Description page, file 4 (its Section V)](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

**What was opened.** The referee pass of 2026-12-09 opened only the description page (“Alpöge's 41 Lean files described”, Draft 0.5, 7 December 2026), through an automated summary of its first 100,000 of 107,062 characters. The displayed formula was confirmed there under file 4. That page says of itself that an AI model wrote it and two others audited it, that the archive contains statements only, that the files were not compiled, and that nothing on it is evidence that the statements are true. The archive itself and the announcement post were not opened in that pass. The archive hash and the line numbers quoted under E1.22 were recorded on 2026-12-08, when E1.22 was written, and have not been rechecked.

**Lean form.** The repository does not import the archive. `Brocard.RationalSlopeTwo K` states the $j=0$ inequality for a given constant $K$, and the theorems of E1.22 take `RationalSlopeTwo (2 ^ (2 ^ (2 ^ 90)))` as an explicit hypothesis. [AnnouncedAbcCutoff.lean](../lean/Brocard/Geometry/AnnouncedAbcCutoff.lean)

**Claims that depend on it.**

| Claim | Parameter | What it supplies |
|---|---|---|
| E1.22 | $j=0$ | the last-index bound $n<2^{T-88}$ |
| [A4.16](A-assignment-lists.md) | $j=1$, $j=0$ and general $j$ | pair, triple and partial collision bounds |
| [A4.17, A4.23](A-assignment-lists.md) | all $j$ for A4.17, $j=0$ for A4.23 | growing parameter and four-word obstructions |
| [E1.28](E-two-prime-obstruction.md#e128-explicit-cutoffs-from-two-or-ten-fixed-primes) | $j=8$; $j=0$ | cutoffs from two, or ten, fixed prime valuations |
| [E1.29](E-abc-cutoffs.md#e129-how-closely-can-the-adjacent-abc-triple-locate-the-last-index) | $j=0$ | the two-sided location of the cutoff |
| [E1.33, E1.34](E-abc-polynomial-lifts.md) | $j=0$ | cutoffs for roots with small radical and for the three quadratic lifts |
| [E1.39, E1.40](E-abc-cutoffs.md) | $j=0$; $j=8$ and $j=0$ | cutoffs from part of the factorial valuations |
| [T1.9](T-depth-pell.md) | $j=0$ | the explicit bounds $9M$ and $4M$ only; the eventual statements use ordinary abc |
| [T1.16](T-depth-sparse.md) | $j=0$ | the part without a height bound |
| [T1.17](T-depth-allocation.md) | $j=4$ | the same-side bound $17\log_2K_4$ |

E1.23, E1.30 and E1.41 quote $K_0$ for comparison, and R3.24 quotes the endpoint of E1.22 to count certificates. Their own statements do not depend on E1.43.

**Other statements of the same archive.** The branch files also quote constants from the archive's plane-curve Mordell estimate (E1.37), its effective subspace theorem and all-fields abc inequality (E1.42), and its fixed-degree abc and Szpiro statements (“Which constant matters” below). These are announced statements with proof placeholders, on the same footing as E1.43. They are quoted only to compare constants: each comparison concludes that the quoted statement, even if assumed, does not improve a bound here. No claim takes one of them as a hypothesis. Their exact wording was not opened in the referee pass of 2026-12-09.

### E1.22 An explicit last-index bound

**Plain statement:** Put $T=2^{90}$ and $M=2^T$. Conditional on E1.43 at $j=0$ (an announced inequality with no published proof, assumed in this project), every Brocard index satisfies

$$
n < \frac{2M+2}{T-99} < 2^{T-88}.
$$

Thus, under E1.43, there is a finite algorithm for listing all solutions. The interval beyond the existing verification remains far too large for exhaustive search. Ordinary abc had already given qualitative finiteness, and the repository supplies the conditional Lean proof E1.1.

**Source and normalization.** The original archive retrieved on 2026-12-08 has SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. Its `AbcInequalityRationals.lean` has SHA-256 `3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`. Lines 15–18, 28–30 and 40 define, for coprime positive $u+v=w$ and every integer $j\ge0$,

$$
w\le K_j\operatorname{rad}(uvw)^{1+1/(j+1)},\qquad
 K_j=2^{2^{2^{12j+90}}}.
$$

Line 49 asserts the proposition with a `sorry` placeholder. All 41 theorem files in this archive have a corresponding placeholder. The mathematical hypothesis used here is exactly the displayed inequality, which is E1.43. [Statement, sources and what was opened](#e143-announced-explicit-rational-abc-inequality)

**Proof idea:** For $n\ge4$, a solution has odd $m>1$. Set $a=(m-1)/2$ and $b=a+1$. Then $4ab=n!$, and $\operatorname{rad}(ab)\le P(n)=\prod_{p\le n}p\le4^n$. Apply E1.43 with $j=0$ to $1+a=b$, giving $b\le 2^M P(n)^2$. Consequently $n!=4ab<4b^2\le 2^{2M+8n+2}$. The integral bound $\log(n!)\ge n\log n-n+1$ gives $n!\ge(n/4)^n$, hence

$$
n(\log_2n-10)<2M+2.
$$

If $n\ge2^{T-89}=2M/T$, this implies $n<(2M+2)/(T-99)$. For smaller $n$ the same bound holds immediately. The last dyadic bound follows by comparing with $4M/T=2^{T-88}$ using $T>200$. The cases $n<4$ satisfy the bound directly. Using $j=0$ on $1+n!=m^2$ instead introduces the unknown radical of $m$, and the resulting upper estimate $m^2\le K_0(P(n)m)^2$ cancels the entire left-side $m^2$.

**Lean:** `Brocard.solution_mul_lt_of_announced_rational_abc` checks the sharper bound after clearing its denominator. The same file checks the dyadic bound in `Brocard.solution_lt_of_announced_rational_abc`. Each takes the rational inequality as an explicit hypothesis. [AnnouncedAbcCutoff.lean](../lean/Brocard/Geometry/AnnouncedAbcCutoff.lean)

**Which constant matters.** This paragraph compares constants of other statements in the same archive. They are announced statements with proof placeholders, none is used as a hypothesis by any claim here, and the constants quoted were not opened in the referee pass of 2026-12-09. On $\mathbb Q$, the slope-two all-fields statement in `AbcInequalityRelative.lean` (lines 54–55) gives additive log-height error $2^{4096^{864}}=2^{2^{10368}}$ already at its smallest parameter. The slope-one version in lines 56–57 has an additive error $2^{2^{131072}}$ at its smallest parameter. Both exceed the rational error $(\log 2)2^{2^{90}}$ used above. The fixed-degree version in `AbcInequalityFields.lean` likewise has larger error already at degree one. In both `SzpiroConjecture.lean` and `SzpiroConjectureSharp.lean`, the rational bound for a globally minimal curve starts with $K_{j+5}$ in `sizeRoot`, hence with $K_5=2^{2^{2^{150}}}$ or larger. The sharp number-field version at degree one has additive error at least $7\cdot 2^{2^{(4!)^{160}42^2}}+72$. The phrase “optimal to first order” specifies an asymptotic coefficient. These displayed constants leave the finite numerical gap open when applied in these ways. [Original definitions](https://alpo.ge/statements_only.tar.gz) · [Description page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

### E1.23 The numerical target at exponent two

**Plain statement:** Suppose that $a+1\le C\operatorname{rad}(a(a+1))^2$ for each Brocard pair on the unchecked tail. It would suffice to establish $C\le10^{141698}$ to classify every solution using P4. This restricted, multiplicative estimate is a research target. The constant $K_0$ of E1.43 greatly exceeds it, so E1.43 does not supply it. For comparison, the repository's Lean-verified E1.16 uses exponent $3/2$ and $10^{163347}$. Different exponents have different constants.

**Proof idea:** Write $Q_4(n)=n!/(4P(n)^4)$. A solution forces $Q_4(n)<C^2$, by the previous argument with $C$ in place of $2^M$. For $n\ge100001$, every block $n+1,\ldots,n+210$ contains at most $\varphi(210)=48$ primes, since it represents each residue class modulo 210 once and all its members exceed 7. Thus

$$
\frac{Q_4(n+210)}{Q_4(n)}
 \ \ge\ \frac{(n+1)^{210}}{(n+210)^{192}}
 \ >\ \frac{(n+1)^{18}}{2^{192}} > 1.
$$

It suffices to compare 210 consecutive rational values. Exact factorial and primorial computations give the unique minimum on $100001\le n\le100210$ at $100003$, where
$10^{283396}<Q_4(100003)<10^{283398}$. The same minimum holds on the entire tail by block growth. The exponent $141698$ is the largest whole decimal exponent validated by this comparison at the P4 frontier. Stronger arithmetic information or a larger verified frontier changes the comparison. The computation uses integer ratios only. Across a composite step $Q_4$ is multiplied by $n$, and at a new prime it is divided by $n^3$. The companion calculation checks these steps independently by interval products and checks the final numerator and denominator using Legendre's formula.

[Run the exact window comparison](../scripts/geometry/abc_primorial_threshold.py)

### E1.24 Prime divisors occurring once in a factorial plus one

**Plain statement:** Put $F=n!$, $L=F+1$ and $P_n=\prod_{p\le n}p$. Write $L=UV$, where $U$ is the product of the primes occurring **exactly once** in $L$, and $V$ contains the full powers of all primes occurring two or more times. The empty product is one. Under ordinary integer abc, as $n\to\infty$,

$$
\frac{\log U}{\log L}\longrightarrow 1,\qquad
\frac{\log V}{\log L}\longrightarrow 0.
$$

In particular, writing $L=d r^2$ with $d$ squarefree gives $\log d/\log L\to1$. This controls every sufficiently large index. It permits a few large prime factors to account for most of the size.

**Proof idea:** For each $\varepsilon>0$, apply ordinary abc to $1+F=L$. The endpoints are coprime, so

$$
\operatorname{rad}(L)\ge
\frac{(L/K_\varepsilon)^{1/(1+\varepsilon)}}{P_n}.
$$

For each $p^e\parallel V$, $e\ge2$ gives $e\le2(e-1)$. Multiplication gives $V\le(L/\operatorname{rad}(L))^2$. Thus

$$
V\le K_\varepsilon^{2/(1+\varepsilon)} P_n^2 L^{2\varepsilon/(1+\varepsilon)}.
$$

Use $\log P_n\le n\log4=o(\log L)$ and keep $\varepsilon$ fixed while taking the limit superior. Then let $\varepsilon$ decrease to zero. Finally $U=L/V$ and $U\mid d\mid L$. This last divisibility accounts for prime powers of odd exponent greater than one.

**Lean:** `Brocard.tendsto_log_simplePrimeProduct_factorial_add_one_of_abc` and the companion limit for the repeated-prime part check the two displayed mass limits. The cofactor theorem in the same module covers any decomposition $L=d r^2$. The written prime-location refinement also uses the prime number theorem. [FactorialRadicalMass.lean](../lean/Brocard/Geometry/FactorialRadicalMass.lean)

### E1.27 Simple primes above factorial logarithmic height

**Plain statement:** Fix $0<\lambda<1$. Under ordinary abc,

$$
\liminf_{n\to\infty}\frac{1}{\log L}
\sum_{\substack{p\parallel L\cr p>\lambda\log L}}\log p\ \ge\ 1-\lambda .
$$

**Proof idea:** E1.24 supplies $(1-o(1))\log L$ in simple-prime weight. By the prime number theorem, primes up to $\lambda\log L$ can contribute at most $\vartheta(\lambda\log L)=(\lambda+o(1))\log L$. Subtraction proves the assertion. In particular the largest prime occurring exactly once has lower limit at least one when divided by $\log L\sim n\log n$ (for large $n$ such a prime exists). At a Brown index $U=1$. Finding an explicit $N_0$ of practical size such that $U(n)>1$ at every $n\ge N_0$ is a weaker target than making the entire asymptotic effective with small constants. A single simple prime divisor yields a certificate modulo $p^2$.

### The quality required of a fourth solution (H5.3)

For a solution $n\ge4$ let $a=(m-1)/2$, $b=a+1$. Its abc quality is $q=\log b/\log\operatorname{rad}(ab)$. Since $\operatorname{rad}(ab)=P_n$ and $b>\sqrt{F}/2$,

$$
q>\frac{\log(n!)/2-\log 2}{\vartheta(n)}>
\frac{\log n-1-(2\log2-1)/n}{2.0000015}\qquad(n\ge4).
$$

The last inequality uses $\log(n!)\ge n\log n-n+1$ and Platt–Trudgian’s global upper bound for $\vartheta$. Its right side increases with $n$. It exceeds $5.256$ at $10^5$ and $9.861$ at $10^9$. The former range has a Lean certificate (P4), and the latter a published search (P2.1). Thus even a bound $q\le 9$ restricted to the as-yet-unexcluded factorial pairs would close the published range. No conjecture about the quality of **every** abc triple at exponent nine is needed for this implication. Qualitative abc gives an unknown finite exceptional set, and locating the factorial triples in that set is precisely the remaining issue. [Platt–Trudgian, Corollary 2](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/2016.Platt.pdf#page=2) · [Berndt–Galway (2000)](https://doi.org/10.1023/A:1009873805276)
