# Independent AI referee: N4 factor assignments and CRT obstruction

Date: 2026-12-10. Reviewer: the separate `crt_referee` agent, ChatGPT
GPT-6 Astra Pro. This is an independent mathematical review by an AI agent,
not a human review or a Lean verification. The reviewer did not author the
research manuscript, edit the claims database, or implement the finite scan.

Base examined: `fbbc55d9492c906d889f8704c818c675826cd9e4`.
The repository `AGENTS.md`, `README.md`, `ai/DIGEST.md`, relevant claim records
restored from `claims.sql`, and N4's structural CRT manuscript were read.
The workspace-level instruction files referenced by `AGENTS.md` were not
available in this environment; this limitation was reported to the lead agent.

## Verdicts and scope

| Claim | Verdict | Scope of the independent pass |
| --- | --- | --- |
| N4.38 | **Passed** | The elementary two-way CRT reconstruction, strict threshold, both completions, unitary filter, and exact-gap caveat. This does not certify N4.25's character reduction or N4.39's analytic valuation-mass input. |
| N4.46 | **Passed** | Square structure of unitary free-block cofactors, the sharp dyadic least-square bound, the proper-split consequence under dyadic dominance, and the counterexamples showing why the endpoint and unitary filter cannot be removed. |
| N4.47 | **Passed** | The explicitly refined single-free-block assignment class at every index `n=9^k+2`, `k>=1`; the genuinely free 3-block calculation and its size rejection. |
| N4.48 | **Passed** | The positive empty-core refinement retaining only free blocks at primes in `{3,5,7}`, for every `n>=256`; uniqueness of the trivial dyadic-congruence survivor. |

None of these passes establishes that all assignments are excluded at every
index in either family. All four deductions are unconditional: ordinary abc
and the project's additional announced hypotheses are not used. No assertion
of mathematical novelty is part of this review.

## N4.38: elementary CRT proof audit

The abstract hypotheses are positive integers `A,B,V,m`, pairwise coprimality
of `A,B,V`, `m | AB`, `m^2>V`, and `s` equal to `1` or `-1`. Put
`m_A=gcd(A,m)` and `m_B=m/m_A`. Then `m_A | A`, `m_B | B`, and
`gcd(m_A,m_B)=1`. For `uv=V`, the gap congruence `Au-Bv=s (mod m)`
is equivalent to the two residue systems in N4.38:

| Variable | Modulo `m_A` | Modulo `m_B` |
| --- | --- | --- |
| `u` | `-s B V` | `s A^{-1}` |
| `v` | `-s B^{-1}` | `s A V` |

The signs and inverses are correct. A constituent modulus equal to 1 imposes
no condition. The CRT residues satisfy `r_u r_v=V (mod m)` and are units.

The strict threshold gives `min(u,v)<=sqrt(V)<m`. Thus one actual cofactor
equals its canonical residue. Conversely, if a tested residue `r_u` is a
positive unitary divisor of `V`, set `u=r_u`, `v=V/r_u`. Since `u` is a
unit modulo `m`, the product congruence forces `v=r_v (mod m)`, recovering
the required gap congruence. The argument for `r_v` is symmetric.
The additional cutoff `r^2<=V` selects a possible smaller cofactor.
Therefore testing both residues is complete and sufficient for the
congruence, with at most two complete assignments. It does not replace
testing the exact signed equality `Au-BV/u=s`.

### Strict endpoint and two-completion controls

The condition `m^2>V>=1` forces the total modulus `m>=2`; only its
constituent moduli can be 1. With `gcd(m,V)=1`, equality `m^2=V` is possible
only at `m=V=1`. At that boundary both canonical residues are 0, and a
positive-residue filter loses the sole assignment `u=v=1`. For example,
`A=B=V=m=1` has a vacuous gap congruence for either sign. This is an abstract
boundary control, not a factorial factorization.

Two distinct completions are necessary even with actual factorial blocks.
At `n=6`, the positive empty character core has

```
A=1, B=20, V=9, m=4, s=+1.
```

The even-exponent 3-block is free. Both residues equal 1, and the candidates
are `u=1` and `u=9`. They give `(D,E)=(1,180)` and `(9,20)`.
Their gaps are 1 modulo 4, but neither equals 1. This verifies why strict
modulus dominance and square free blocks alone do not leave just one
assignment. It is the factorial exception already visible in N4.40.

Without dominance, even keeping square free blocks does not rescue the
two-residue rule:

```
A=1, B=4, V=225=3^2*5^2, m=4, s=+1.
```

The true unitary congruence assignments are `u=1,9,25,225`, while the
canonical residues `(1,1)` produce only `u=1,225`. This is a synthetic
algebraic control, not a factorial index.

## N4.46: squares, dyadic size, and necessary qualifications

Every free block has even exponent. Therefore the free product `V` is an
odd square. A unitary divisor `u` contains either the whole even exponent
at a prime or none of it, so `u` and its complement `v` are odd squares.
The unitary hypothesis is essential to this deduction.

For `e>=3`, write `M=2^e`. The least square greater than 1 congruent to 1
modulo `M` is `(M/2-1)^2`. Indeed, for an odd root `t>1`,
`gcd(t-1,t+1)=2`; exactly one of these two even numbers has 2-adic
valuation 1. From `2^e | (t-1)(t+1)`, the other is divisible by
`2^(e-1)`. Thus `t=+1` or `-1 (mod 2^(e-1))`, implying
`t>=2^(e-1)-1`. This lower bound is attained.

In the positive empty core `A=1`, the even factor contains `M`, and the
gap congruence requires `u=1 (mod M)`. Consequently

```
V < (M/2-1)^2  =>  u=1
```

for every complete assignment, regardless of which additional fixed blocks
the chosen CRT prefix contains.

There is a separate useful conclusion under the weaker condition `V<M^2`.
If `u>1` and `v>1`, the square bound gives

```
V=u*v >= 9*(M/2-1)^2 > M^2,
```

a contradiction. The last inequality holds for all `M>=8`, since
`9*(M/2-1)^2-M^2=5*M^2/4-9*M+9` is 17 at `M=8` and increases thereafter.
Thus only `u=1`, or the endpoint `v=1` with `V=1 (mod M)`, can survive.

### The endpoint cannot be removed

Take

```
A=1, B=m=16, V=49, s=+1.
```

Here `e=4>=3` and `V<m^2`. Both residues are 1 and both assignments
`u=1` and `u=49` survive the congruence. The second is exactly the endpoint
`v=1`. Its signed gap is `49-16=33`, congruent to 1 modulo 16 but not equal
to 1. This is a synthetic algebraic example.

### Divisibility and unitarity are different tests

Dyadic dominance does not imply that every discarded small residue fails
the literal divisibility predicate. For example,

```
A=1, B=m=256, V=29241=171^2=3^4*19^2, s=+1.
r_v=57, V/r_v=513.
```

Here `V<m^2`, `57^2<=V`, and `57 | V`, but
`gcd(57,513)=57`. Positivity, size, and divisibility all pass; the unitary
gcd test rejects the second residue. It splits complete prime-power blocks
and is not a valid assignment. This synthetic example prevents interpreting
the square/dyadic theorem as a universal proof of `V % r != 0`.

## N4.47: a genuinely infinite family with one unresolved free block

For `n=9^k+2`, `k>=1`, put

```
a=v_3(n!)=(9^k-1)/2=(n-3)/2.
```

The exponent `a` is even. To check that this is genuinely a free block in
the original core, let `U(n)=n!/3^v_3(n!)`. Removing multiples of 3 gives

```
U(n) = (-1)^floor(n/3) * (n mod 3)! * U(floor(n/3))  (mod 3).
```

Iteration yields `U(n)=(-1)^a` times the product of the factorials of
the base-three digits. The digits of `9^k+2` are a leading 1, zeros, and
a final 2, so `U(n)=-1 (mod 3)`. Since `4=1 (mod 3)`,
`-H/3^a=1 (mod 3)`, giving the required zero diagonal for the
even-exponent 3-column. Its off-diagonal column coefficients vanish
because its exponent is even.

Now refine the positive empty core by fixing **all other free blocks to
`E`**. For this refinement, `A=1`, `V=3^a`, `B=H/V`, and the only unitary
cofactors are `u=1,V`. Take `m=2^e`, `e=v_2(n!)-2`.
For `k>=2`, `n>=83`, and

```
e >= floor(n/2)+floor(n/4)+floor(n/8)-2
  >= 7*n/8-5
   > 4*(n-3)/5 = 8*a/5.
```

The strict difference is `(3*n-104)/40>0`. From `3^5<2^8`, it follows
that `V=3^a<2^(8*a/5)<m`. The residues are `(1,V)`, so the second
fails `r_v^2<=V`. At `k=1`, `n=11`, the exact values are
`e=6,V=81,m=64`; the residues are `(1,17)` and `17^2>81`.

This establishes the literal size rejection for the entire independently
defined infinite family, in the stated single-block refinement. It says
nothing about other allocations of the additional free blocks.

## N4.48: every index at least 256 with a fixed small-prime refinement

Let `S_n=F_n intersect {3,5,7}`, where `F_n` is the actual N4 free set.
Start from the positive empty core and fix every free block outside
`S_n` to `E`. Put `V=product_{p in S_n} p^v_p(n!)`.
This distinction matters: the proof uses actual free even-exponent blocks,
not arbitrary blocks at primes 3, 5, and 7.

Legendre's valuation bound gives

```
V^24 <= (3^12 * 5^6 * 7^4)^n < 2^(45*n).
3^12 * 5^6 * 7^4 = 19,937,341,265,625
2^45              = 35,184,372,088,832.
```

For `2^j<=n<2^(j+1)`, `j>=8`, the elementary induction
`2^(j-4)>=j+5` implies

```
s_2(n) <= j+1 <= 2^(j-4)-4 <= n/16-4.
e-1 = n-s_2(n)-3 >= 15*n/16+1.
```

Thus `V<2^(15*n/8)<(2^(e-1)-1)^2`. The square bound from N4.46
forces `u=1`. This proves that the trivial assignment is the **unique
dyadic-congruence survivor**, not merely the unique candidate after exact
gap testing. If `V=1`, the only divisor is already `u=1`; the statement
and all inequalities remain valid. Also `e>=3` follows from the same bound.

The result holds for every `n>=256`, but only in the specified refinement.
The family in N4.47 supplies infinitely many indices where this refinement
contains the genuinely free 3-block, so it is not merely an empty-free-set
assertion. There is no exclusion of the whole original empty core or of
other signed cores.

## Checks actually run by this reviewer

These are finite supporting checks. The universal claims above rest on the
written proofs, not on extrapolation from these experiments.

1. An independent inline Python enumeration checked every pairwise-coprime
   `A,B in [1,20]`, `V in [1,30]`, every divisor `m | AB` with `m^2>V`,
   and both signs. The two-residue filter agreed with direct enumeration
   of unitary divisors in all **32,156 signed cases**. There were **1,260**
   two-completion cases and **12,320** cases with `m<=V`.
2. The sharp least-square bound was checked exhaustively for `e=3..13`.
3. An independent enumeration checked the dyadic proper-split assertion
   for `e=3..12`, totaling **16,352 unitary square-factor cases**.
4. Exact family checks for `k=1,2,3,4` gave indices `11,83,731,6563` and
   `(a,e)=(4,6),(40,77),(364,722),(3280,6554)`. In each case `m^2>V`
   and the second residue failed the size cutoff; `V<m` held from `k=2`.
5. The factorial `n=6`, synthetic `V=225`, degenerate `m=V=1`, and
   nonunitary `V=29241` examples were directly enumerated. The `m=16,V=49`
   endpoint example was checked by its displayed exact arithmetic.

The inline checks were executed during the review. Their transient command
text is not a separate durable test suite. Reproducible research checks are
provided separately by the branch's scripts and computation records.

This reviewer did not run the full N4.40 scan, the project test suite,
Lean compilation, or an axiom audit, and makes no claim that those gates
passed. The known solutions and complete finite rejection accounting are
the responsibility of the separate computational audit. No human
verification has been performed.

## Final manuscript transcription check

After the author wrote `branches/N4-factor-assignment-obstruction.md`, the
reviewer read the complete manuscript and rechecked N4.46--N4.48 against the
reviewed statements and proofs. No mathematical transcription error was
found. In particular, the exact integer constant, the exceptional `n=11`
case, the distinction between an original core and a refinement, the
unitary hypothesis, and the surviving endpoint are stated correctly.
This check does not expand the mathematical or computational scope of the
passes recorded above.
