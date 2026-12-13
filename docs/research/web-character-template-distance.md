# Dirichlet-character templates for factorial prime-power assignments

## Reservation — 13 December 2026

**Status: AI research in progress; all new mathematical results pending independent review.**
This manuscript does not assert a proof of Brocard's conjecture.

- **Branch:** `research/web-character-template-distance`.
- **Base:** live main `5cd33a380926705e083a3addbebe7515b05ac389`.
- **Only editable repository file:** `docs/research/web-character-template-distance.md`.
- **Primary question:** At a hypothetical Brown index, how much must the exact prime-power assignment in the consecutive factors of \(n!/4\) depart from a fixed real Dirichlet-character pattern on primes?
- **Method:** Prove asymptotics for signed factorial prime-block products using the prime number theorem in fixed arithmetic progressions; identify their linear drift through logarithmic derivatives of Dirichlet \(L\)-functions and Euler products; compare that drift with the exact near-equality of the consecutive factors. Seek elementary nonvanishing proofs and stronger directional restrictions for the characters modulo four and three.
- **Scope:** Pure mathematics. No Lean, research code, experiments, numerical searches, or counterexample searches. No changes to shared indexes or claim records. New statements remain pending review. A published theorem will be cited only after its statement and hypotheses have been inspected.
- **Hypotheses:** The initial target is unconditional, using classical established analytic number theory. Ordinary abc and the project's additional standing hypotheses will not be invoked implicitly. Any later conditional statement must name its assumptions.
- **First gap:** Even a positive linear lower bound for the logarithmic weight of changed blocks need not force many changed primes; a fixed small prime has weight proportional to \(n\). This route must retain the exact gap one or add a genuinely stronger constraint before it can exclude all large indices.
- **Next lemma:** Establish the signed factorial-product limit, including its error term and the correction between \(\chi(p)\) and \(\chi(p)^k\) on prime powers.

## Coordination and guidance read

Read on live main: AGENTS.md, README.md, ai/DIGEST.md, ai/P.md, the PRO integration/source guides, and relevant proof-tree and prime-block assignment notes. The paths ~/workspace/AGENTS.md and ~/workspace/rules/mathematics.md referenced by the repository are unavailable in this execution environment; no content is inferred for them. The user's current pure-mathematics and manuscript-only instructions govern this work.

The eight live PRO branches are ancestors of main and their integrated topic manuscripts were inspected. The five other live research scopes were also inspected: continued-fraction periods (web-A6.109); odd power-free neighboring parts and polynomial models (web-E2.12); quadratic-order class-group exponent (web-factorial-order-exponent); odd factorial-polynomial Kummer groups (web-odd-kummer-rigidity); and Wilson independence/smooth density (wilson-smooth-density-2026-12-13). The present reservation concerns none of those targets.

In particular, the character here prescribes a sign **by the residue class of a prime**, rather than by the parity of its factorial valuation as in A7 and C10. No priority is claimed for the general mean-value method or for the use of Dirichlet \(L\)-functions. Open pull requests: none at the pre-reservation check.

## Elementary starting point

If \(n\ge4\) and \(n!+1=m^2\), then
\[
a=(m-1)/2,\qquad b=(m+1)/2,\qquad ab=n!/4,\qquad b-a=1.
\]
Consequently each complete prime-power block of \(n!/4\) lies in exactly one of \(a,b\), and \(\log(b/a)\to0\) along any unbounded sequence of such solutions. A proposed fixed sign pattern whose signed block sum has a nonzero linear drift cannot itself be that assignment for all sufficiently large indices. The quantitative and directional versions, with precise constants and limitations, are the work reserved here.
