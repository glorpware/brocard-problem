# A6 Pell class-number plateaus: result, evidence, and reproduction

This handoff records the research branch at its published tip. The [evening integration review](evening-integration-2026-12-10.md) gives the subsequent proof reviews, build results and corrections.

**Subsequent expansion:** A6.45–56 are documented in the
[expanded handoff](A6-plateau-expansion-handoff.md). That work adds an
imaginary-mirror sufficient family, exact valuation obstructions at `n=11,15`,
and ramified towers at primes at least five. The results and original
divisibility-only outcomes recorded below are preserved.

## Branch and base

- Repository: `glorpware/brocard-problem`.
- Branch: [`research/a6-pell-class-number-plateaus`](https://github.com/glorpware/brocard-problem/tree/8aad62000781e96b00bcda2db56108b18659f599).
- Base: [`fbbc55d9492c906d889f8704c818c675826cd9e4`](https://github.com/glorpware/brocard-problem/commit/fbbc55d9492c906d889f8704c818c675826cd9e4), the latest `main` fetched at initialization on 2026-12-10.
- Base tree: `981c77d7e21cb856eccab1ed538f9b194f616d54`.

The named remote branch was reserved at the base before research edits. There
were no other remote branches, open pull requests, or open issues in the initial
coordination snapshot. Git transport lacked credentials in this environment;
the authenticated GitHub connector supplied the exact base commit, tree, and
files, and published the resulting Git objects and branch ref. All 25 locally
materialized base files were checked against their Git blob hashes before
integration. Unmaterialized base files are retained unchanged through the base
tree. This work does not update or merge `main`.

## What was established

The [mathematical note](../../branches/A-pell-class-number-plateaus.md) proves
two unconditional sufficient-condition families. With `n! = D s^2`, `D`
squarefree, `u=v2(s)` and `v=v3(s)`:

| Claim | Conditions | Exact plateau and exclusion |
| --- | --- | --- |
| A6.40, derived | The integer Chebyshev cap `K` from A6.37 | `K<n` for `n>=4`; `2^(u-1)>n` for `n>=12`; `3^v>n` for `n>=15`. |
| A6.41, derived | `n>=12`, `D=3 mod 8`, `h+(16D)=h+(4D)` | `r2=2`, `b2=2`, hence `t_(2^u)=2^(u-1)>K`. |
| A6.42, derived | `n>=15`, `D=3 mod 9`, `h+(36D)=h+(4D)` | `r3=3`, `b3=1`, hence `t_(3^v)=3^v>K`, with ramification at 3 explicitly checked. |
| A6.43, computed | The 15 indices and 85 orders listed below | Two independent complete reduced-form enumerations agree. |
| A6.44, refuted | Proposed criterion: `3|D` and initial equality imply `b3=1` | At `n=12`, `D=231`, the triadic sequence is `8,8,24,24`, so `b3=2`. |

The class-number equalities are independently certifiable hypotheses. The
argument does not calculate the fundamental Pell coefficient or regulator first.
It uses the initial equality to identify the first scalar rank, then a congruence
to force the depth. The actual first plateau of A6.39 is at a level `j>=1`.

The base order is `O0=Z[sqrt(D)]`, with discriminant `4D`. Set `f0=2` when
`D=1 mod 4` and `f0=1` otherwise. Tower level `j` has discriminant
`4D p^(2j)` and conductor `f0 p^j` in the maximal order. In particular, the
`n=21` initial comparison is at absolute conductors **2 and 6**.

Both families reach **Pell index one**. Their first scalar rank is already
2 or 3, while the corresponding prime divides `s`. The stronger finite
inequalities exclude every possible positive Pell exponent up to `K`.

### Certified examples and strict finite inequalities

| `n` | `D` | Independently counted initial classes | Order used | Exact `K` | Strict contradiction |
| ---: | ---: | --- | ---: | ---: | --- |
| 13 | 3003 | `h+(4D)=h+(16D)=16` | 16 | 2 | `16>2` |
| 21 | 969969 | `h+(4D)=h+(36D)=64` | 81 | 3 | `81>3` |
| 22 | 176358 | `h+(4D)=h+(36D)=64` | 81 | 3 | `81>3` |
| 29 | 1292646 | `h+(4D)=h+(36D)=32` | 729 | 4 | `729>4` |

Each cap is certified by the exact integer bracket
`T_K(c)^2 <= n!+1 < T_(K+1)(c)^2`, with `c=ceil(sqrt(D+1))`.
No asymptotic threshold is used for these particular exclusions.

At `n=12`, the initial class-number equality still forces rank three, but
the depth is two. The triadic order is **3**, equal to `K=3`, so that tower
alone does not exclude this index. The dyadic or joint test does. This
refutes the weakened depth assertion, not the nonsquareness conclusion.

## Complete evidence and independent methods

The retained certificate is
[`docs/data/A6-plateau-certificates.json`](../data/A6-plateau-certificates.json).
It contains **85 orders and 30,864 reduced states** for exactly:

`4,5,7,8,9,10,11,12,13,14,15,18,21,22,29`.

Its 357,790 bytes have SHA-256:

```text
37eb3c108a52ae81387a8c8f025eaa9a6cd95abb34213ee0ff10009f6c5d38c4
```

The [producer](../../scripts/arithmetic/pell_plateau_certificate.py) enumerates
the half middle coefficient and divisors of `D f^2-b^2`, retaining complete
ordinary continued-fraction cycles. It obtains narrow class numbers by counting
an odd cycle once and an even cycle twice. Its factorial data use Legendre's
formula, and its height brackets use the Chebyshev recurrence.

The [independent verifier](../../scripts/arithmetic/verify_pell_plateau_certificate.py)
enumerates the leading coefficient and full middle coefficient, reconstructs all
successors, and directly counts two-step orbits. It checks factorial data by
direct division and Chebyshev values by a binomial sum. It imports neither the
producer nor a Pell solver. Both methods share classical reduction theory and
the reviewed local-order identities; agreement is a finite arithmetic check,
not an independent formal proof of those background theorems.

The complete independent output, including six rejected corruptions, is retained
in [`A6-plateau-verification.json`](../data/A6-plateau-verification.json).
The [hostile review](A6-plateau-referee.md) passed for the written arguments and
their finite evidence. It is an AI review; no human review is claimed.

The necessary test preserves the known solution indices `4,5,7`. It excludes
`8,9,10,12,13,14,18,21,22,29`. At `11,15`, its joint order is `2<=K=3`, so
the whole-index test remains inconclusive, although it excludes Pell index one.
At `n=10`, orders 2 and 3 each fit below `K=4`, but their lcm 6 does not;
the joint requirement is stronger than either separate test.

## Exact reproduction commands

From an authenticated checkout:

```sh
git fetch origin main research/a6-pell-class-number-plateaus
git switch --detach 8aad62000781e96b00bcda2db56108b18659f599
git rev-parse HEAD
git merge-base HEAD origin/main
```

From the repository root, the evidence scripts require only the Python standard
library:

```sh
python3 -I scripts/arithmetic/pell_plateau_certificate.py --output /tmp/A6-plateau-replay.json
cmp docs/data/A6-plateau-certificates.json /tmp/A6-plateau-replay.json
python3 -I scripts/arithmetic/verify_pell_plateau_certificate.py --check-corruptions > /tmp/A6-plateau-verification.json
cmp docs/data/A6-plateau-verification.json /tmp/A6-plateau-verification.json
python3 -I -O scripts/arithmetic/verify_pell_plateau_certificate.py
sha256sum docs/data/A6-plateau-certificates.json
python3 -m py_compile scripts/arithmetic/pell_plateau_certificate.py scripts/arithmetic/verify_pell_plateau_certificate.py
```

The negative checks reject an omitted state, incorrect class number, incorrect
absolute conductor, reordered cycle, incorrect height cap, and an invalid use
of the ramified depth-one shortcut. Validation remains active under `-O`.

Claim metadata was written through `brocard_tools.database`, retaining the
baseline records and using its evidence/status gates. `INDEX.md` was regenerated
with `brocard_tools.render.render_index`. In a fresh complete checkout, the
usual project tooling can inspect these records:

```sh
python3 scripts/restore_db.py
uv sync
uv run claims show A6.40
uv run claims show A6.41
uv run claims show A6.42
uv run claims show A6.43
uv run claims show A6.44
uv run claims index
```

`restore_db.py` is a fresh-checkout command and intentionally refuses to overwrite
an existing working database. The committed SQL dump remains the source of truth.

## Rules, verification state, and limits

Read before research: `README.md`, `AGENTS.md`, `ai/DIGEST.md`, `ai/A6.md`,
`docs/guides/research-prompts.md`, A6.37–39 in `claims.sql`, and
`branches/A-pell-order-witnesses.md`. The requested ancestor files
`~/workspace/AGENTS.md` and `~/workspace/rules/mathematics.md` were not present;
they were also absent from this repository snapshot. The available repository
rules and their evidence gates in `src/brocard_tools/database.py` were followed.

The certificate generator, independent verifier, exact replay, metadata checks,
and Python compilation were run with Python **3.12.16**. The project declares
Python 3.14 or newer for its complete development environment; that pinned full
environment and the full repository test suite were not available in this
partial API-materialized checkout. The finite scripts use standard-library
features supported by the executed interpreter. No full-project gate is claimed.

The new standalone [PellPlateauRamified.lean](../../lean/PellPlateauRamified.lean)
contains a draft proof of the auxiliary congruence `3+12*a*y^2 = 6 mod 9` when
`a=1 mod 3` and `3` does not divide `y`. It contains no `sorry` or new axiom,
but it is **unbuilt**: neither the pinned Lean 4.24.0 nor Lake executable was
available. It is outside the aggregate imports and does not formalize the
class-number theorem. Its intended standalone command is:

```sh
cd lean
lake env lean PellPlateauRamified.lean
```

No new claim has status `formalized`. The three universal deductions are
`derived` because the written proofs passed the independent hostile review;
the 85-order table is `computed`; the false plateau criterion is `refuted`.
None depends on abc, GRH, or the project's announced research hypotheses.

Still open: proving the initial class-number equalities on an independently
described infinite set of factorial indices, proving a uniform sublinear depth
bound along factorial kernels, and obtaining an unrestricted obstruction to
`n!+1` being a square. Congruences alone do not provide the equalities. Complete
reduced-form enumeration is independent evidence, but is not claimed to be an
asymptotically faster substitute for Pell computation. The examples are within
previously known exclusion ranges; this result does not enlarge those ranges.
