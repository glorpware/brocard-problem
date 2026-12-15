# Third batch of Lean structural drafts — 14 December 2026

> **[Integration, 15 December](2026-12-15-six-branches.md).**
> The original status notes below describe the source branch.
> The [claim guide](../../branches/W-structural-drafts.md) identifies
> all nine arguments and the uncompiled declarations. The sequel gives
> [the sharp eight-term result](../../branches/W-eight-successors.md)
> and [arbitrary spans](../../branches/W-long-successors.md).

## Status and scope

This continues [the second batch](2026-12-14-lean-structural-drafts-2.md)
on `feat/lean-structural-lemmas`, from commit
`6ae06b1613400b46d0afac4036da6b2982753dc4`. The original main base remains
`b8e880e8832e69f9c555d469284b6b92043a58f6`.

This batch adds **29 public theorem scripts, three private supporting
proofs, and two definitions**. Across the nine modules added in this
conversation, the totals are **82 public theorems, six private supporting
theorems, and five definitions**. These are source declarations, not a
count of newly kernel-verified results.

The user's instruction not to compile remains in force. All additions are
**uncompiled drafts**, outside the generated library imports and registered
axiom-audit inputs. No claim status is promoted. All mathematical statements
in this batch are unconditional and retain their explicit elementary
hypotheses.

| Module | Public theorems | Private helpers | Definitions |
| --- | ---: | ---: | ---: |
| [PrimePowerLeastRoots.lean](../../lean/drafts/PrimePowerLeastRoots.lean) | 11 | 1 | 0 |
| [FactorialSuccessorIncidence.lean](../../lean/drafts/FactorialSuccessorIncidence.lean) | 10 | 2 | 1 |
| [RadiusChainCompatibility.lean](../../lean/drafts/RadiusChainCompatibility.lean) | 8 | 0 | 1 |

## 1. Exact least roots at prime powers

Namespace: `Brocard.RootTransport.PrimePowerDraft`.

Let p be prime, e>0, and q=p^e. The existing least positive root r(q) of
q dividing x(x+1) and its height h(q) satisfy

> r(q)=q-1, h(q)=q-1, and C(q)=q(q-1),

where C is the consecutive-product completion from the second batch.

The upper bound on r(q) is supplied by x=q-1. Conversely, the coprimality
of x and x+1 and the existing
[prime-power partition theorem](../../lean/Brocard/Arithmetic/PrimePowerPartition.lean)
put the entire block q on one side. A positive candidate x<q-1 is
therefore impossible.

The exponent-zero case is handled separately. At modulus one,
r(1)=1 and h(1)=2; the q-1 formulas do not apply.

Further statements give:

- For a>0, the first root modulo qa is q-1 exactly when a divides q-1.
- If q divides M and M>0, then r(M)>=q-1 and C(M)>=q(q-1).
- If q divides M and 0<M<q(q-1), then M is not an exact consecutive product.
- For every natural exponent e, p^e is an exact consecutive product if
  and only if p=2 and e=1.
- If n>=4 and n!=4p^e, then the existing `Brocard.IsSolution n m`
  cannot hold.

For the prime-power classification, a consecutive product has height one.
The exact height formula forces q=2. Strict growth of powers of a prime
forces e=1 and then p=2. The e=0 branch instead contradicts h(1)=2.
For the last Brocard consequence, the consecutive-factor equivalence would
make the factorial quarter equal to 2, hence n!=8, whereas n>=4 gives
n!>=24.

Public declarations: `first_one`, `height_one`,
`first_prime_power`, `height_prime_power`,
`completion_prime_power`, `first_scaled_prime_power_iff`,
`prime_power_sub_one_le_first`, `prime_power_completion_le`,
`prime_power_consecutive_iff`, `exclude_from_prime_power_block`,
and `no_solution_with_prime_power_quarter`.
The private helper is `two_le_prime_power`.

These are exact formulas and sufficient size obstructions. The source does
not assert that the size obstruction is met at every outstanding Brocard
index.

## 2. Incidence bounds and products of gcd overlaps

Namespace: `Brocard.FactorialSuccessorIncidenceDraft`.

For a fixed natural divisor d>1, define the finite set

> successorHits(d,a,L)={n in [a,a+L): d divides n!+1}.

The seven-term theorem from the second batch implies that this set has at
most two elements whenever L=7. Three distinct elements would give three
factorial successors with common divisor d, forcing d=1.

Splitting a length-7q interval into q seven-term blocks yields

> #successorHits(d,a,7q) <= 2q.

Covering an arbitrary half-open interval by its ceiling number of such
blocks gives

> #successorHits(d,a,L) <= 2 floor((L+6)/7)
> = 2 ceil(L/7).

This includes L=0. The proof is symbolic and uses finite-set inclusion,
the cardinality bound for a union, and induction; it does not enumerate
factorials or search for witnesses. The bound concerns one fixed divisor,
not the number of all Brocard solutions with varying roots.

For the second family of results, fix i and a finite set s of other
indices, all in one seven-term window. Put
g_j=gcd(i!+1,j!+1). Any common divisor of g_j and g_k also divides the
three successors at i,j,k. The seven-term theorem therefore makes the
family (g_j) pairwise coprime. Consequently,

> product over j in s of g_j divides i!+1.

An induction combines the individual divisibilities using coprimality
at each step. The product is at most i!+1; more generally, if b<=g_j for
every j in s, then

> b^(#s) <= i!+1.

The fixed index i can lie anywhere in the window. The assumptions that
s excludes i and that all its elements lie in that window are explicit.
The empty family is included.

The definition is `successorHits`. Public declarations are
`common_divisor_eq_one_of_window`, `window_hits_card_le_two`,
`mem_successorHits`, `seven_successor_hits_card_le_two`,
`successor_hits_blocks_bound`, `successor_hits_interval_bound`,
`overlaps_pairwise_coprime`, `overlap_product_dvd`,
`overlap_product_le`, and `overlap_power_bound`.
Private helpers are `successorHits_mono_length` and
`coprime_family_prod_dvd`.

## 3. Compatibility along chains of reflected radii

Namespace: `Brocard.PrimeJets.Draft.RadiusChainCompatibility`.

Let M_(r,d) be the odd product between r and r+d, as in the first batch.
Define the signed block defect

> E_(r,d)(epsilon,eta)=M_(r,d)^2-epsilon*eta*4^d.

The odd products satisfy the exact composition rule

> M_(r,d+e)=M_(r,d) M_(r+d,e).

Writing B=M_(r+d,e), the defect composition identity is

> E_(r,d+e)(epsilon,theta)
> = B^2 E_(r,d)(epsilon,eta)
> + epsilon*eta*4^d E_(r+d,e)(eta,theta),

provided eta^2=1. Expanding the two sides leaves precisely a multiple of
eta^2-1. Thus, for any integer modulus q, divisibility of the two adjacent
defects implies divisibility of the combined defect.

At an odd prime power p^j, also assuming epsilon^2=1, the coefficient
epsilon*eta*4^d is a unit. Once the first adjacent defect vanishes,
the combined defect vanishes if and only if the second adjacent defect
does. Together with the signed-radius criterion from the second batch,
this gives an exact certificate for three radii: after an initial hit,
the two adjacent block tests are equivalent to the next two hits. The
final parameter theta need not have square one for these equivalences.

The remaining statements use the first batch's exclusion of radius gaps
one and two at square depth. For one fixed effective sign epsilon with
epsilon^2=1, increasing hits r<s satisfying p>2s+1 obey r+3<=s.
Three such hits have total span at least six. More generally, if rho is
strictly increasing, its first k+1 radii are hits modulo p^2, and
p>2 rho(k)+1, then

> rho(0)+3k <= rho(k).

The final result is proved by induction, charging a gap of at least three
at every step. The fixed-sign, prime, depth, and endpoint-size hypotheses
are retained; this is not an unconditional spacing claim for arbitrary
factorial indices.

The definition is `blockDefect`. Public declarations are `oddBlock_add`,
`block_defect_compose`, `block_defect_dvd_compose`,
`block_defect_dvd_compose_iff`, `three_radius_iff`,
`same_sign_square_gap`, `three_same_sign_square_span`, and
`same_sign_chain_span`.

## 4. Review and remaining verification

Independent static review of all three modules found no definite
mathematical or Lean-source defect. This is a source assessment, not
successful elaboration or kernel verification.

The proof arguments were reviewed for the exponent-zero boundary,
positivity, natural subtraction, all six orderings of three indices,
empty finite families, zero-length intervals, the intermediate-sign
condition, and the prime-size restriction in chain spacing.

Pinned source interfaces were checked in Lean `v4.24.0` and Mathlib
`f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. These include
`Finset.two_lt_card`, `Finset.card_union_le`, `Nat.Coprime.prod_right`,
`Nat.Coprime.mul_dvd_of_dvd_of_dvd`, `Finset.prod_le_prod'`, and the
strict comparison of natural powers. Source-only checks cover declaration
counts, imports, dependency cycles, proof placeholders, added axioms,
unsafe declarations, native decision procedures, whitespace, and conflict
markers.

No Lean, Lake, build, kernel-check, or axiom-audit command was run, and no
dependency was installed. Source review is not successful elaboration or
kernel verification. Those remain necessary before any claim promotion
or inclusion in generated imports.

The following uncompiled prerequisites must be available in any later
authorized toolchain check:

| New module | Earlier draft dependency |
| --- | --- |
| `PrimePowerLeastRoots.lean` | `LeastRootCompletion.lean` |
| `FactorialSuccessorIncidence.lean` | `FactorialSuccessorWindows.lean` and its prerequisites |
| `RadiusChainCompatibility.lean` | `SignedRadiusCompatibility.lean` and its prerequisites |

No global exclusion of additional Brocard indices is claimed.
