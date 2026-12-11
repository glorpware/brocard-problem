# Independent hostile review: the rank-one complement

**Reviewer:** OpenAI ChatGPT sibling research agent
`/root/sparse_prime_support`, independent of the rank-one author
`/root/identify_smooth_question`.
**Date:** 10 December 2026.
**Outcome:** pass for the precisely scoped written statements and exact
finite classification below. This is an AI review, not a human review or
a Lean verification.

## Material reviewed

The reviewer read the complete draft `rank_one_proof.md` supplied by the
author and the complete program
[`scripts/arithmetic/sparse_support_rank_one.py`](../../scripts/arithmetic/sparse_support_rank_one.py).
The reviewed bytes had SHA-256 digests:

| Material | SHA-256 |
|---|---|
| Written proof draft | `ea3826bedc94893c07799dca69d5c0e82fc6c8dc6403322f75e4c196c4239e49` |
| Exact producer/reference program | `c72074b401351c90eb05d8556fc290f6af5a7c748028bb3c1f938969bd1a0a52` |

The proof draft is identified by content rather than by a promise that an
unread future revision is covered. Purely editorial integration into the
branch note does not alter this review's mathematical scope.

## Statements accepted

1. If `n >= 4`, `2 <= u <= n` is an integer, `r >= 1`, and
   `X = u^r + delta > 0` is `n`-smooth for `delta` equal to `-1` or `1`,
   then `r < n^2`. The base `u` may be composite.
2. Under those assumptions, if a prime `p` divides `X`, then
   `p^v_p(X) < n^(2p)`.
3. If additionally `u` is prime and
   `v_p(X) >= v_p(n!/4)`, the complete possible index sets are
   `{4,...,9}` for `p=2`, `{4,...,8}` for `p=3`, and `{4,...,14}` for
   `p=5`. The listed upper endpoints are attained. This classification
   combines the written infinite tails with the exact finite computation;
   it is not a deduction from finite testing alone.

## Adversarial proof checks

### Local equality

For odd `q | X`, the order `d = ord_q(u)` divides `2r` and `q-1`.
Consequently neither `d` nor `2(q-1)/d` is divisible by `q`. Applying
odd-prime LTE twice therefore gives the equality actually used:

\[
v_q(u^{2r}-1)
=v_q(u^d-1)+v_q(r)
=v_q(u^{2(q-1)}-1)+v_q(r).
\]

This holds whether `q` divides `u^r-1` or `u^r+1`; replacing `X` by
the larger divisibility expression is only an upper bound on `v_q(X)`.
For `q=2`, `u` is odd and `u^2` is one modulo eight. The corresponding
LTE formula is
`v_2((u^2)^r-1)=v_2(u^2-1)+v_2(r)`, valid for odd as well as even
positive `r`. No odd-prime formula is improperly reused at two.

### Summing valuations and the exponent ceiling

The strict inequality
`q^v_q(X) < u^(2(q-1)) q^v_q(r)` follows because the prime-power part
of the positive integer `u^(2(q-1))-1` is at most that integer, which is
strictly smaller than `u^(2(q-1))`. Multiplication over the distinct
prime divisors of `X` uses

\[
\prod_{q\mid X}q^{v_q(r)}\le r,
\]

not a separate factor `r` for every prime. This is essential to the
sharper ceiling. The case `X=1` is handled before that multiplication.
No primality assumption on `u` is needed: every prime dividing `X`
is coprime to `u`.

After assuming `r >= n^2` for contradiction, the exponent
`r-2S_n` is positive by `2S_n <= n(n-1)`. Only then does the proof
replace `u` by two. The integer ratio `2^(r-2S_n)/r` is increasing
for `r >= 2`; its consecutive quotient is `2r/(r+1)>1`.
The small cases `n=4,5,6,7` have `2S_n=6,14,14,26` and positive
endpoint margins. For `n>=8`, `2^n>2n^2` propagates because
`(1+1/n)^2<2`. These checks discharge all `n>=4`.

No result is asserted for `r=0`, negative exponents, `u=1`, or `n<4`.
All finite enumeration loops start at positive exponent one and index four.

### Infinite index tails

The local bound follows directly from the already checked strict estimate
and `u<=n`, `r<n^2`. The required target at two is
`v_2(n!)-2`; the targets at three and five are `v_p(n!)`.

The endpoint blocks are `24,25` for two, `48,49,50` for three, and
`125,...,129` for five. The exact integer comparisons in the replay
verify `p^v_p(n!/4) > n^(2p)` at every endpoint. The valuation increases
by at least one when the index increases by `p`. The ratio
`((n+p)/n)^(2p)` decreases with `n`, and is less than `p` at each
starting endpoint. Propagation therefore works separately in every
residue class modulo `p`, covering every index in the infinite tail.
The exact propagation margins are:

| p | Starting index | `p*N^(2p) - (N+p)^(2p)` |
|---|---:|---:|
| 2 | 24 | 206576 |
| 3 | 48 | 19095483591 |
| 5 | 125 | 3278027954587392578125 |

## Exact computation replay

The reviewer personally ran:

```sh
python3 scripts/arithmetic/sparse_support_rank_one.py --method both
```

The process exited with code zero and returned `agreement: true`.
The complete JSON output has SHA-256
`316b993729a9cd482fbb80738790997ed33410659c051712010091f2bc4a3908`.

| Prescribed prime | Complete finite index domain | Exponents examined by primary | Exponents examined by reference | Accepted tuples | Accepted indices |
|---|---|---:|---:|---:|---|
| 2 | 4–23 | 629 | 30,219 | 27 | 4–9 |
| 3 | 4–47 | 264 | 412,216 | 16 | 4–8 |
| 5 | 4–124 | 1,455 | 15,762,262 | 43 | 4–14 |

The reviewer inspected the necessary exponent-step filter in the primary
method. For odd `p`, the conditions `ord_p(u) | 2r` and the LTE valuation
condition give exactly the stated necessary multiple of
`ord_p(u)/gcd(ord_p(u),2)` and a power of `p`. Those factors are coprime.
At two the filter uses `v_2(u^2-1)`. In both cases the program still checks
the original signed integer, so the weaker divisibility condition creates
no false positive. A zero target is treated as no valuation restriction;
a positive target correctly excludes base `p`.

The reference method does not use that filter: it visits every exponent
`1<=r<n^2`, testing the residue by a modular multiplication recurrence.
It computes the target from `factorial(n)//4`, uses trial-division primes,
and tests smoothness by repeated gcd with the primorial. The primary
method instead uses Legendre's formula, a sieve, and prime-by-prime
division. The implementations share Python integer arithmetic, a basic
valuation helper, reporting, and positive controls; their search pruning,
target construction, prime generation and smoothness decisions are
different. No assertion of independent hardware or interpreters is made.

The reviewer also wrote and ran a separate direct integer check of the
local equality for every applicable triple in
`2<=u<=40`, `1<=r<=80`, and primes `q<=51`. All 13,603 applicable
identities agreed. This is an extra regression check, not a substitute
for the LTE argument. The three propagation margins above were also
recomputed independently with integer arithmetic.

The endpoint witnesses were checked directly:

| Prescribed prime | n | Y | X | Target valuation |
|---|---:|---:|---:|---:|
| 2 | 9 | `7^4=2401` | 2400 | 5 |
| 3 | 8 | `5^3=125` | 126 | 2 |
| 5 | 14 | `7^2=49` | 50 | 2 |

## Required qualifications

The accepted tuples are smooth neighbors carrying one prescribed
factorial valuation. Their product is not required to be `n!/4`.
In particular, the index-nine witness does not give a new solution of
the factorial equation. For a Brocard solution, the result applies to
the member opposite the factor carrying the prescribed prime-power
block; it does not automatically exclude every prime-power member
regardless of allocation.

The rank-one result is distinct from a theorem for a variable number of
support primes. No result of the independently claimed moving-prime
smooth-support branch was reviewed here. No Lean build or axiom audit
was performed as part of this review. The words “expected” and
“to be confirmed” in the reviewed draft's finite-classification table
can now be replaced by the verified replay result, with the source
and range retained.

## Final integration confirmation

On 10 December 2026 the same reviewer read the complete integrated
[`branches/T-prime-power-single-depth.md`](../../branches/T-prime-power-single-depth.md)
and compared it with the reviewed proof. The integration adds the
T5.1–T5.3 claim headings, plain statements and proof summaries, evidence
and review links, the recorded replay counts and hashes, a durable data
link, and the reproduction command. T5.3 explicitly states the global
one-depth classification already accepted in item 3 of this review.
The LTE argument, exponent ceiling, endpoint blocks, propagation proof,
finite domains, witnesses, and allocation limitations are unchanged.

The reviewer confirms that the integrated statements fall within the
accepted scope. The final program and committed data have exactly the
same hashes as the program and complete output personally replayed
above, so no additional computation replay was needed. The final
reviewed file hashes are:

| File | SHA-256 |
|---|---|
| `branches/T-prime-power-single-depth.md` | `a10e0718a6ac2803060eac10326e1ff1c82c835e6ca6a390127fc713e1963688` |
| `scripts/arithmetic/sparse_support_rank_one.py` | `c72074b401351c90eb05d8556fc290f6af5a7c748028bb3c1f938969bd1a0a52` |
| `docs/data/sparse-support-rank-one.json` | `316b993729a9cd482fbb80738790997ed33410659c051712010091f2bc4a3908` |

The parent researcher identified publication commit
`9b89926fdbd1f2defc42c94fe94d586e651d3b1e` as the integration context.
This confirmation concerns the file contents above; it is not a separate
remote-push verification. The review remains an informal AI proof
review with exact finite computation, not a Lean proof or a human review.

### Claim-label migration confirmation

The provisional labels were subsequently migrated to avoid a concurrent
registration conflict: `T5.1` became **T1.24**, `T5.2` became **T1.25**,
and `T5.3` became **T1.26**. The reviewer verified mechanically that
reversing exactly these three replacements in the current branch note
reproduces the previously reviewed SHA-256
`a10e0718a6ac2803060eac10326e1ff1c82c835e6ca6a390127fc713e1963688`.
The current note has SHA-256
`a82ed2448554d9d617aa296a4aeaa2c963275076ce4a9dee6cfa75b337a4ee70`.
The program and committed data hashes remain unchanged. Therefore this
review applies to T1.24–T1.26 with precisely the same scope; no mathematical
change or new computation is involved. Earlier T5 labels in this review
are retained only as the historical identifiers of the reviewed versions.
