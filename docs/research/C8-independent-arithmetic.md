# Independent arithmetic report: signed Brown rows and their intersections

## Scope and notation

This is an unconditional derivation. It uses no form of abc, no unproved announcement, and no assumed bound on the number of Brown indices. The local `AGENTS.md` and `branches/C-analytic.md` were read; the owner-workspace files mentioned by `AGENTS.md` are unavailable in this environment, as stipulated in the task. No other worker's draft was consulted.

Let integers `4 <= N <= U` be fixed, and let a Brown index be an integer `i` in `[N,U]` for which `i!+1=m_i^2`, with `m_i>0`. Write

$$
F=N!/4,\qquad F_i=i!/4,\qquad Q_i=i!/N!,\qquad
a_i=(m_i-1)/2.
$$

Then `a_i` is a positive integer, `a_i(a_i+1)=F_i=F Q_i`, and the two integer roots of `x(x+1)=F_i` are

$$
r_{i,+}=a_i,\qquad r_{i,-}=-a_i-1.
$$

For each prime dividing `F`, let `q_p=p^{v_p(F)}`. The positive, pairwise coprime integers `q_p` multiply to `F`. Since `gcd(r,r+1)=1`, each `q_p` divides exactly one of `r,r+1`. Encode a signed root by a bit at `p`, with bit `0` meaning `q_p|r` and bit `1` meaning `q_p|r+1`. Replacing `r` by `-r-1` complements every bit.

This includes the power of two without any separate exception:

$$
q_2=2^{v_2(N!)-2}\ge2.
$$

In the original odd square root `2r+1`, the corresponding sign is a congruence modulo `2q_2=2^{v_2(N!)-1}`. It is generally false that the sign holds modulo `2^{v_2(N!)}`: at index 4, the positive square root is 5, which is neither 1 nor -1 modulo 8.

The requirement that every index be at least `N` is necessary for this common-core encoding. An interval extending below `N` must use its lower endpoint, or another common factorial divisor, as its core.

## 1. Exact four-cell decomposition

For distinct indices `i<j`, put `a=a_i`, `b=a_j`, and `R=j!/i!>1`. Define the four products of complete prime powers of `F` by

$$
\begin{aligned}
c_{00}&=\gcd(F,a,b),&c_{01}&=\gcd(F,a,b+1),\\
c_{10}&=\gcd(F,a+1,b),&c_{11}&=\gcd(F,a+1,b+1).
\end{aligned}
$$

Here, for example, `c_01` contains exactly those `q_p` assigned to `a` in the first positive row and to `b+1` in the second. Each gcd contains either the whole `q_p` or none of it. Consequently the four `c`'s are pairwise coprime and

$$
c_{00}c_{01}c_{10}c_{11}=F.
$$

The common-assignment and opposite-assignment products are

$$
D=c_{00}c_{11},\qquad E=c_{01}c_{10},\qquad DE=F.
$$

## 2. The independent square-gcd identity

Let `u,v` be any signed roots at indices `i,j`, so

$$
u(u+1)=F_i,\qquad v(v+1)=R F_i.
$$

If `d=gcd(|u|,|v|)`, then `d^2` divides both `u^2` and `v^2`. Subtracting the two equations gives the exact identity

$$
v^2-Ru^2=Ru-v.
$$

Therefore

$$
\boxed{d^2\mid Ru-v.}
$$

The right side is nonzero. Indeed, if `v=Ru`, substitution into the defining equations gives `R(R-1)u^2=0`. But `R>1` and `u(u+1)=F_i>0`, so `u!=0`. Hence

$$
\boxed{\gcd(|u|,|v|)\le\sqrt{|Ru-v|}.}
$$

The same divisibility and bound hold after replacing the gcd by `gcd(F,u,v)`.

All four replacements of either root must be included. Their precise nonzero magnitudes are:

| Signed roots `(u,v)` | Complete-core intersection | `|Ru-v|` |
|---|---:|---:|
| `(a,b)` | `c_00` | `Ra-b` |
| `(a,-b-1)` | `c_01` | `Ra+b+1` |
| `(-a-1,b)` | `c_10` | `R(a+1)+b` |
| `(-a-1,-b-1)` | `c_11` | `R(a+1)-b-1` |

Each displayed magnitude is positive. One transparent verification uses `b(b+1)=R a(a+1)` to rewrite them respectively as

$$
\frac{b(b-a)}{a+1},\qquad
(b+1)\left(1+\frac b{a+1}\right),\qquad
b\left(1+\frac{b+1}{a}\right),\qquad
(b+1)\left(\frac ba-1\right).
$$

Thus there are four separate square-divisibility restrictions, not merely four inequalities:

$$
\begin{aligned}
c_{00}^2&\mid Ra-b,&c_{01}^2&\mid Ra+b+1,\\
c_{10}^2&\mid R(a+1)+b,&c_{11}^2&\mid R(a+1)-b-1.
\end{aligned}
$$

In particular every cell obeys the uniform pair bound

$$
\boxed{c_{st}\le\sqrt{R(a+1)+b}.}
$$

The termwise square-root bound can be attained by actual Brown indices. For `i=4,j=5`, one has `a=2,b=5,R=5`; with signed roots `u=-3,v=-6`,

$$
\gcd(|u|,|v|)^2=9=|Ru-v|.
$$

## 3. Exact endpoint constants for the four cells

Define real endpoint roots, without assuming either endpoint is a Brown index,

$$
A=\frac{\sqrt{N!+1}-1}{2},\qquad
B=\frac{\sqrt{U!+1}-1}{2},\qquad Q=U!/N!.
$$

For any pair of distinct Brown indices in `[N,U]`, `A<=a<b<=B`. Each of the four expressions in the preceding section decreases when `a` increases and increases when `b` increases on this domain. Therefore the following endpoint constants apply uniformly:

$$
\begin{aligned}
c_{00}^2&\le QA-B,\\
c_{01}^2&\le QA+B+1,\\
c_{10}^2&\le Q(A+1)+B,\\
c_{11}^2&\le Q(A+1)-B-1.
\end{aligned}
$$

For `U>N` all four constants are positive. The largest is

$$
T=Q(A+1)+B.
$$

This endpoint choice is stronger than bounding `R` and `a` independently: indeed `R(a+1)=F_j/a`, so increasing the lower index decreases this contribution.

Writing `W=log F`, one obtains the cell restriction

$$
\boxed{\log c_{st}\le\frac14W+\frac12\log(T/\sqrt F).}
$$

An elementary, slightly weaker expression is

$$
T<\sqrt F\left(Q+\sqrt Q+\frac Q{\sqrt F}\right)
\le \sqrt F\thinspace Q\left(2+\frac1{\sqrt F}\right).
$$

Hence

$$
\boxed{\log c_{st}
\le\frac14\log F+\frac12\log Q
+\frac12\log(2+F^{-1/2}).}
$$

The product of all four cells is `F`, so their individual upper bounds also give lower bounds. For example, if `T` is used for every cell, then

$$
\frac F{T^{3/2}}\le c_{st}\le\sqrt T.
$$

The lower bound can be below 1 and then has no force. The separate endpoint constants yield the sharper lower bound obtained by dividing `F` by the square root of the other three constants' product.

## 4. A stronger restriction on the sum of the two matching cells

The square-gcd result controls each of four intersections. For their matching-cell product there is a stronger elementary identity.

Let `r,s` be any two signed roots whose indices are at least `N`. Let `D(r,s)` be the product of `q_p` where their bits agree, and let `E(r,s)` be the product where their bits differ. Then

$$
\boxed{D(r,s)=\gcd(F,|r-s|),\qquad
E(r,s)=\gcd(F,|r+s+1|),\qquad DE=F.}
$$

Proof: on a common-assignment prime power, `r-s` is 0 modulo `q_p` and `r+s+1` is either 1 or -1 modulo `q_p`. On an opposite-assignment prime power the two statements exchange roles. This proves the exact gcd identities, including the dyadic coordinate.

For `i<j` and positive roots `a<b`, let

$$
L=b-a>0,\qquad M=a+b+1>0.
$$

Then

$$
\boxed{D=\gcd(F,L)\le L,\qquad E=\gcd(F,M)\le M,\qquad DE=F.}
$$

Thus

$$
\boxed{\frac F M\le D\le L,\qquad \frac F L\le E\le M.}
$$

Changing exactly one root's global sign exchanges `D` and `E`; changing both preserves them. Consequently every pair of signed rows at distinct indices satisfies

$$
\boxed{D(r,s)\le \frac{m_i+m_j}{2}.}
$$

For matching global signs the sharper cap is `(m_j-m_i)/2`.

The cofactor identity is also exact:

$$
(r-s)(r+s+1)=F(Q_i-Q_j).
$$

Writing `r-s=D x` and `r+s+1=E y` gives `xy=Q_i-Q_j`, together with `gcd(E,x)=gcd(D,y)=1`. For positive roots and `i<j`, the positive cofactors satisfy

$$
\frac L D\frac M E=Q_j-Q_i.
$$

This is a residual integer factorization, not an analytic estimate.

Multiplying the two square-gcd upper bounds for `c_00,c_11` would only give `D<=sqrt(R)L`, since

$$
(Ra-b)(R(a+1)-b-1)=R(b-a)^2.
$$

That is weaker than `D<=L`. Similarly, multiplying the other two cell bounds gives `E<=sqrt(R)M`, weaker than `E<=M`. The quarter-weight cell restrictions and the sharper matching-product restriction should therefore both be retained.

## 5. Uniform signed-overlap bound and weighted formulation

Assume `U>=N+1`, and put

$$
\mathcal B_{N,U}
=\frac{\sqrt{U!+1}+\sqrt{(U-1)!+1}}2.
$$

For distinct integer indices `i<j<=U`, one has `i<=U-1`. Therefore, uniformly over their signs,

$$
\boxed{F/\mathcal B_{N,U}\le D(r,s)\le\mathcal B_{N,U}.}
$$

The use of `U-1` retains the fact that the indices are distinct and improves the coarser bound obtained by using the largest root twice.

Let `w_p=log q_p`, let `W=sum_p w_p=log F`, and encode bits by signs `epsilon_r(p)` in `{+1,-1}`. The weighted correlation is

$$
C(r,s)=\sum_p w_p\epsilon_r(p)\epsilon_s(p)
=2\log D(r,s)-W.
$$

For distinct indices,

$$
\boxed{|C(r,s)|\le\delta_{N,U}
=2\log\mathcal B_{N,U}-\log F.}
$$

The exact error is

$$
\delta_{N,U}
=\log\frac{U!}{N!}
+2\log\left(\sqrt{1+1/U!}+\sqrt{1/U+1/U!}\right).
$$

In particular, with `h=U-N`,

$$
\delta_{N,U}
\le h\log U+2\log(1+U^{-1/2})
+\log(1+1/(U-1)!).
$$

For a particular positive pair the more precise asymmetric interval is

$$
W-2\log M\le C(a,b)\le2\log L-W.
$$

Equivalently its center is `log(L/M)` and its half-width is `log(Q_j-Q_i)`. Replacing exactly one root changes the sign of this correlation.

The weighted formulation uses only exact integer factorization and monotonicity. It supplies a restriction for a subsequent combinatorial packing argument; it does not by itself assert a count of Brown indices.

## 6. Distinctness, antipodes, and boundary cases

1. **Same index, opposite roots.** Their rows are exact complements. Here `D=1`, `E=F`, and `C=-W`. Thus the one-sided overlap upper bound remains valid, but the absolute correlation bound for distinct indices must not be imposed on these antipodal pairs. Their gcd as consecutive-factor roots is 1.

2. **Same signed root twice.** Here `D=F`, `E=1`, and `r-s=0`. The gcd identities still hold using `gcd(F,0)=F`. An inequality that bounds a divisor by a nonzero difference must exclude this repeated row. In the square-gcd route this is precisely the zero right-hand-side case when `R=1`.

3. **Distinct signed roots as integers.** Roots at different indices are distinct because the positive roots strictly increase with the factorial, and positive and negative roots have different signs. The two roots at one index are also distinct. This does not imply that their finite bit encodings are distinct.

4. **Explicit encoding collision.** At core `N=5`, `F=30`, the known Brown indices 5 and 7 have positive roots `a_5=5` and `a_7=35`. Both assign `2,3` to the successor factor and `5` to the root factor. Their rows are identical, with `D=30=a_7-a_5`. Thus injectivity cannot be assumed without a size condition.

5. **Sufficient injectivity condition.** If `mathcal B_{N,U}<F`, equivalently `delta_{N,U}<W`, no two signed rows from different indices can coincide. They cannot be complements either, because changing one sign would create a collision. Together with the exact antipodal pair at each index, all `2r` signed rows for `r` Brown indices are then distinct. Strict inequality is necessary for this argument.

6. **Empty and singleton windows.** For a half-open interval `[N,N+H)`, use `U=N+H-1` when `H>=1`. If `H=0` there are no rows. If `H=1` there is at most one index and only its possible antipodal pair; cross-index bounds are vacuous. The constant involving `U-1` is only needed when `H>=2`.

7. **Small core.** All exact identities remain valid for `N=4`, where `F=6` and the dyadic coordinate is 2. No asymptotic assumption is required. A quantitative packing conclusion may need a stronger numerical inequality such as `delta<W` or a comparison with one coordinate weight; these are extra inequalities to verify, not automatic consequences of the encoding.

## Exact controls performed

An independent integer check recovered the Brown indices 4, 5, 7 in the range 4 through 29 and checked all 16 signed cross-index pairs supported by cores `N=4,5`. It verified the square-divisibilities, nonzero numerators, four-cell products, and exact common/opposite gcd identities. The written proof above is the justification for arbitrary indices; this finite check is only a control.

For example, at core 5 and pair `(5,7)`, the four cells are `(5,1,1,6)` and the four square-divisibility numerators are `(175,246,287,216)`. At core 4 and pair `(4,5)`, they are `(1,2,1,3)` and `(5,16,20,9)`, respectively.

No Lean formalization or successful Lean build is claimed in this report.

## Draft Lean source supplied after the arithmetic report

At the coordinating worker's request, the isolated module
`lean/Brocard/Analytic/FactorialPairGcdR2.lean` was added for claim C8.5. Its single
public theorem is `Brocard.Analytic.factorial_pair_gcd_square`. For integers
`u,v,R,g`, it assumes `u!=0`, `1<R`,
`v*(v+1)=R*(u*(u+1))`, `g|u`, and `g|v`, and concludes
`g^2 | R*u-v` together with `R*u-v != 0`.

The source contains no `sorry`, `admit`, or axiom declaration. This was checked
textually; it is not a substitute for elaboration or an axiom audit. The pinned
Lean 4.24.0 toolchain and Lake are unavailable, so this source remains **draft**.
No registration files or generated imports were edited by this worker.

## Independent replay of the shared finite diagnostics

At the coordinating worker's request, I inspected and replayed
`scripts/arithmetic/check_brown_assignments.py` without editing it. The replay
exited successfully with every assertion enabled. The tested script's SHA-256
was:

`652531131456270b1ab4f44570287d640fe6f48c1bdd679bf6c746016936cc37`.

I also constructed an independent checker, using exact integer arithmetic and
different enumerations. The outcomes agree:

| Diagnostic | Exact finite scope | Supplied replay | Independent reconstruction | Failures |
|---|---|---:|---:|---:|
| Complete-core assignments | Every modulus 2 through 128; signed integers -64 through 64 with nonzero positive consecutive product divisible by the core; unordered pairs with distinct products | 26,786 pairs | 26,786 pairs | 0 |
| Square-gcd ratios | Positive roots 1 through 200, `a<b`, with `a(a+1)` dividing `b(b+1)` | 651 ratios | 651 ratios | 0 |
| Signed square-gcd checks | All four root signs for each eligible ratio | 2,604 pairs | 2,604 pairs | 0 |
| Exact factorial margins | Every integer N from 64 through 100,000 inclusive | 99,937 cases | 99,937 cases | 0 |
| Pure-square root-count trap | Primes 2,3,5,7 and exponents 1 through 6 | 24 congruences | 24 congruences | 0 |
| Dyadic unit-root-count trap | Moduli `2^e`, exponents 3 through 12 | 10 congruences | 10 congruences | 0 |

### Independent assignment construction

Instead of factoring a modulus into prime powers and testing every consecutive
product for divisibility, I enumerated its unitary divisors `d`, with
`e=M/d` and `gcd(d,e)=1`. For each such pair I constructed the unique CRT residue
`r=0 mod d`, `r=-1 mod e`, then lifted that residue into `[-64,64]`, excluding
`-1,0`. The assigned core factors are exactly `d=gcd(M,r)` and
`e=gcd(M,r+1)`. This constructed 476 residue instances and 1,464 lifted root
instances across the 127 moduli.

For two rows `(d_u,e_u)` and `(d_v,e_v)`, I reconstructed their assignment
products as

$$
D=\gcd(d_u,d_v)\gcd(e_u,e_v),\qquad
E=\gcd(d_u,e_v)\gcd(e_u,d_v).
$$

I excluded exactly the equal-product involution `v=-u-1`, then checked the
two direct gcd identities and `DE=M`. A separate gcd-based root selector
matched each CRT root set. Finally, I reconstructed the supplied direct
enumeration and compared both the sorted pair stream and the per-modulus
counts. Their hashes agree exactly:

- Sorted `(M,u,v)` stream, encoded as comma-separated decimal triples with a
  newline after each triple:
  `149c8e0706522fba74e4f4816d2d1e4a66e0378a9b03019a6dfaedc2ff26e140`.
- Per-modulus count vector, encoded with Python `json.dumps(..., separators=(',', ':'))`:
  `4a374e62785e747a05a6fe4e71037c4eee1706d16cf2e53132f0fa98b1fd036f`.

Thus the assignment comparison checks the same individual pairs, not only the
same aggregate count.

### Other independent methods

For the square-gcd ratios, I enumerated `a` and integral ratios `R>=2`, then
tested whether `1+4R*a(a+1)` was an exact integer square to recover `b`. This
replaces the supplied enumeration over all pairs `(a,b)`. It found 651 ratios
and checked all 2,604 signed pairs, including the exact equality at `(-3,-6)`.
The ordered ratio-list SHA-256, using compact JSON, was
`960e2783deab43c9a8a07ed28bc7d1b24320db3b707c5b16025bdcf3b43dd214`.

For the factorial margin, I accumulated `v_2(k)` over the individual factors
`k=1,...,N`, rather than summing `floor(N/2^j)`. I checked the bit-count identity
and the same two integer inequalities. The minimum of
`4*(v_2(N!)-2)-3N` on the tested range was 47, attained at N=67 and N=71.
The minimum of `3N-80`, which is 20 times the second rational margin, was 112
at N=64. These minima describe the finite tested interval only.

For the polynomial `P(x)=(2x-1)^2(3x+1)`, I computed valuations of the two
integer linear factors separately and used

$$
v_p(P(x))=2v_p(2x-1)+v_p(3x+1).
$$

The root distances were evaluated as `v_p(2x-1)-v_p(2)` and
`v_p(3x+1)-v_p(3)`, without using rational-number objects or the supplied
rational-valuation function. Nonintegral local roots were excluded explicitly
at p=2 and p=3. With `b=v_p(30)`, I checked the root-proximity inequality for
each integer `x` in `[-500,500]` with `v_p(P(x))>6b`. The counts agree:

| Prime | b | Depth threshold | High-valuation cases in both implementations | Failures |
|---|---:|---:|---:|---:|
| 2 | 1 | greater than 6 | 8 | 0 |
| 3 | 1 | greater than 6 | 12 | 0 |
| 5 | 1 | greater than 6 | 8 | 0 |
| 7 | 0 | greater than 0 | 286 | 0 |

The p=7 sample is a control away from the listed bad primes 2,3,5. I also
constructed the pure-square congruence roots as multiples of
`p^ceil(e/2)`, and the four dyadic unit roots explicitly as
`1,-1,1+2^(e-1),-1+2^(e-1)` modulo `2^e`; exhaustive residue sets agreed.

Inspection found no discrepancy in these scopes. Valuation inputs in the
polynomial test are nonzero because neither linear factor has an integer
root. The assignment loop's removal of `-1,0` gives exactly the required
nonzero positive consecutive products among integer roots.

This is finite test evidence supporting the implementation of the stated
identities and examples. It is not a new mathematical claim, does not establish
the margin inequalities outside the tested range, and does not extend any
search for Brown or Brocard solutions. No shared source or register was edited
during this replay.
