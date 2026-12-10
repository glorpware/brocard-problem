# Prime witnesses for a factorial square test

An odd prime $p$ certifies that $A_n=n!+1$ is a nonsquare when its Legendre symbol $(A_n/p)$ is $-1$. Every such prime exceeds $n$. Three scales matter. A fixed number of offsets detects a vanishing fraction of indices, with a computable leading term. A logarithmic number has a bounded mean number of witnesses under Dirichlet GRH. A search polynomial in $n$ reaches a witness for every individual nonsolution under the same hypothesis.

The GRH input used below is claim B3.15 (status `conjecture`). It concerns Dirichlet $L$-functions: every zero of every Dirichlet $L$-function in the strip $0<\Re s<1$ has real part $1/2$. B3.10 and B3.11 are conditional on it. The [A10 lower-square continuation](A-chebotarev-window.md) also uses B3.15 explicitly in A10.41, A10.43 and A10.46–A10.48. It would follow from the ERH over number fields stated in the archive released with the December 2026 announcement, by factoring the Dedekind zeta functions of cyclotomic fields. That ERH statement, like [E1.43](E-conditional-abc.md#e143-announced-explicit-rational-abc-inequality), was announced without a published proof and appears in the archive with a proof placeholder. It was not opened in the referee pass of 2026-12-09 and has no claim node yet. [Description page of the archive](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

The pinned grh-lean declaration `LFunction_eq_zero_re` has the statement of B3.15. The source comparison and a deduction for nontrivial squareclasses at a putative solution are recorded in [R1.35](R-grh-shift-rank.md).

### B3.9 Fixed windows

**Plain statement:** For integers $X\ge2$, $D\ge2$ and $X\le n<2X$, count primes $n<p\le n+D$ witnessing $n$. Write $M_D(X)$ for the total count of pairs $(n,p)$ and $W_D(X)$ for the number of distinct witnessed indices. For each **fixed** $D$,

$$
W_D(X)\sim M_D(X)\sim\frac{D-1}{2}\frac{X}{\log X}.
$$

**Proof idea:** For offset $d=p-n$, put $j=d-1$ and $t=j!$. Wilson's theorem gives $n!t\equiv(-1)^{j+1}\pmod p$. Multiplying $A_n$ by the nonzero square $t^2$ reduces the test to the integer $a_j=t(t-(-1)^j)$. At offset one, $a_0=0$. For odd $j\ge1$, $t^2<a_j<(t+1)^2$. For even $j\ge2$, $(t-1)^2<a_j<t^2$. Every active offset therefore gives a nonprincipal quadratic character. Outside the finitely many primes dividing $2a_j$, its value equals $(a_j/p)$. The prime number theorem in fixed arithmetic progressions gives $(1/2+o(1))X/\log X$ witness incidences per active offset. [Wilson identity, B3](../lean/Brocard/Modular/WilsonOffset.lean) · [Prime number theorem in arithmetic progressions, Chapter 11](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf#page=1)

Two distinct offsets differing by a fixed $h>0$ can witness the same index only at a prime pair $p,p+h$. Fix $z>2$. Aside from finitely many small primes, for each prime $2<\ell\le z$ with $\ell\nmid h$ the pair excludes $p\equiv-h\pmod\ell$. By the Chinese remainder theorem and the prime number theorem in fixed progressions, the limiting upper fraction of primes in these pairs is at most the product of $1-1/(\ell-1)$ over those $\ell$. The divergence of the sum of prime reciprocals makes the product tend to zero as $z\to\infty$. Each of the finitely many pairs of offsets therefore contributes $o(X/\log X)$ overlaps. The first two inclusion–exclusion inequalities give the asserted asymptotic for distinct indices. B3.6 already proves density zero at sublogarithmic widths. Here the leading coefficient measures how often a fixed window succeeds. [B3.6](../branches/B-modular.md#b36)

### B3.10 Logarithmic windows under Dirichlet GRH

**Plain statement:** For fixed $c>0$ and $D=\lfloor c\log X\rfloor$, Dirichlet GRH gives

$$
\frac{M_D(X)}{X}\longrightarrow\frac c2,\qquad
\limsup_{X\to\infty}\frac{W_D(X)}X\le\min(1,c/2).
$$

**Proof idea:** The primitive quadratic character belonging to $a_j$ has conductor $q\le4a_j$. Uniformly over the active offsets, $\log(2a_j)=O(D\log(2D))$. Primes dividing $2a_j$ can introduce at most $O(\log(2a_j))$ discrepancies per offset, including primes in the square part removed when forming the primitive character. For nonprincipal characters the GRH estimate for the sum of $\chi(p)$ over primes $p\le x$ is $O(\sqrt{x}\log(qx))$. Apply it at the two endpoints of the translated interval $[X+d,2X+d)$. Its error is $o(X/\log X)$ uniformly over this range of $d$. The ordinary prime number theorem gives $(1+o(1))X/\log X$ primes per interval, uniformly since translating by $d$ changes the count by at most $2d$. Thus half this main term contributes at each active offset. Sum over $d$ and use $W_D(X)\le M_D(X)$. [Montgomery and Vaughan, *Multiplicative Number Theory I*, Theorem 13.7, Eq. (13.21)](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=7)

At $0<c<2$, at least a lower proportion $1-c/2$ of indices pass every prime test in the window. The published factorial-value counting theorem C5.1 implies that actual solutions have density zero, so this lower proportion consists of nonsolutions up to a density-zero set. The result gives no Poisson law or all-index coverage for $c\ge2$. The single-offset GRH estimate controls the mean. An improvement targeting the probability of zero witnesses would need information about overlaps for growing $D$. [Bui, Pratt and Zaharescu, Theorem 1.1](https://doi.org/10.1016/j.aim.2023.109021)

### B3.11 An individual certificate under Dirichlet GRH

**Plain statement:** For $n\ge4$ with nonsquare $A=A_n$, Dirichlet GRH gives an odd prime

$$
n<p\le3(\log A)^2,\qquad (A/p)=-1.
$$

**Proof idea:** The Jacobi character $\chi(r)=(r/A)$ on units modulo $A$ is nonprincipal. Indeed some prime divisor of $A$ has odd exponent, and the Chinese remainder theorem lets one choose a nonresidue there and a residue at every other prime divisor. Bach's proper-subgroup bound supplies a prime $p$ coprime to $A$ outside $\ker\chi$ in the stated range. The coprimality matters, since a divisor of $A$ can give symbol zero. The prime 2 has $\chi(2)=1$ because $A\equiv1\pmod8$. For odd $p$ quadratic reciprocity gives $(A/p)=(p/A)$ since $A\equiv1\pmod4$. Finally, $A\equiv1\pmod p$ at each prime $p\le n$. This yields the desired witness. Stirling's formula gives a search ceiling of order $n^2(\log n)^2$. The implication starts from nonsquareness. To prove the Brocard classification by exhibiting witnesses, one would still need to exhibit one at every outstanding index. [Bach, Theorem 3](https://doi.org/10.1090/S0025-5718-1990-1023756-8) · [Lamzouri, Li and Soundararajan, §1.1](https://www.math.ksu.edu/about/personal/xiannan/papers/QuaResL1ver2Sound.pdf#page=1)

## Finite checks

At width $D=8$, the measured incidences and distinct witnessed indices in three dyadic intervals are as follows. The reference column uses the actual prime count in each interval. Its difference from the incidence count measures finite-range character bias and boundary effects. The difference between the last two columns counts repeat incidences.

| $X$ | Primes in $[X,2X)$ | $7/2$ times prime count | Incidences | Distinct witnessed indices |
| ---: | ---: | ---: | ---: | ---: |
| 10,000 | 1,033 | 3,615.5 | 3,640 | 3,285 |
| 100,000 | 8,392 | 29,372 | 29,422 | 27,151 |
| 1,000,000 | 70,435 | 246,522.5 | 246,502 | 230,313 |

Run `python scripts/modular/window_check.py`. It counts witnesses independently for each offset and deduplicates indices. At $X=10^6$ there are 16,189 repeat incidences. [Window counter](../scripts/modular/window_check.py)

I5.1 concerns the separate interval $10^{15}<n\le10^{15}+10{,}000$. The original search regenerated 10,000 witness rows, fourteen witness primes and 102 Pratt-certificate nodes. An independent replay uses full trial division for the fourteen primes, constructs complementary factorials from $0!$ upwards and tests scaled residues by quadratic reciprocity. Of the input list, an exhaustive subset search finds a minimum cover of twelve. Its prime offsets from $10^{15}$ are 10017, 10029, 10047, 10051, 10083, 10117, 10173, 10197, 10203, 10293, 10387 and 10497. The minimum is relative to the fourteen supplied primes. The interval below $10^{15}+1$ remains outside this replay. [Original generator](../scripts/probability/frontier_search.py) · [Independent verifier](../scripts/modular/frontier_cover.py)

From the repository root, `python3 scripts/modular/frontier_cover.py` runs the independent verifier without input files. The original search writes its three certificate files into the folder it is given:

```sh
out=$(mktemp -d)
python3 scripts/probability/frontier_search.py "$out"
sha256sum "$out/frontier.csv"
```

The SHA-256 of the generated `frontier.csv` is `3e27c8fe54a5519f56f2ca3e502bc651a0194cefcf4986224cd59b685b1a1bdb`. The test `tests/test_computed_claim_scripts.py` reruns the search and confirms each of its 10,000 rows with the independent verifier. These are reproducible finite computations. The analytic deductions above have written proofs and have not been verified in Lean.

**A GRH constraint on the conductor model.** Write $A=d r^2$ with $d$ positive squarefree. At a nonsolution $d>1$ and $d\equiv1\pmod8$. Every odd prime $p\le n$ splits in $\mathbb Q(\sqrt d)$, since $r$ is a unit and $d r^2\equiv1\pmod p$; 2 also splits. Applying the same coprime-prime theorem with modulus $d$ gives an inert prime $n<p\le3(\log d)^2$, hence $d>\exp(\sqrt{n/3})$. This uses Dirichlet GRH alone and presupposes $d>1$. Such an inert prime can divide $r$, in which case its residue test on $A$ returns zero. The earlier bound with modulus $A$ avoids this obstruction. [Exact conductor model](E-factorial-conductors.md)
