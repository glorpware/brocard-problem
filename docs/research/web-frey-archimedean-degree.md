# Archimedean periods and modular degree of a factorial Frey curve

## Reservation and evidence status

- Date: 14 December 2026.
- Author/model: gpt-6-pro-web (AI).
- Branch: research/web-frey-archimedean-degree.
- Base: live main at [b8e880e8832e69f9c555d469284b6b92043a58f6](https://github.com/glorpware/brocard-problem/commit/b8e880e8832e69f9c555d469284b6b92043a58f6).
- Owned file: docs/research/web-frey-archimedean-degree.md only.
- Primary question: new direction, **archimedean periods and modular-degree cost**.
- Status: **AI mathematical work pending independent review**. This commit reserves a question and method; it is not a completed proof.

## Precise question and model

Suppose positive integers \(n,m\) satisfy \(n!+1=m^2\), with \(n\ge8\).
Put \(a=(m-1)/2\), \(b=a+1\), \(N=ab=n!/4\), and choose the even signed root
\(A=a\) if \(a\) is even, and \(A=-b\) otherwise. The semistable factorial Frey curve is
\[
E_A:y^2=x(x-A)(x+1).
\]
Its conductor is \(P_n=\prod_{p\le n}p\). The already established model and conductor calculation are inputs from E3.2 and E3.20, not claimed anew.

Determine its period-lattice area for a global minimal invariant differential, with explicit bounds and a precise degeneration asymptotic. Use the modular-parametrization pullback identity and the first Fourier coefficient of the normalized newform to deduce a lower bound for the degree of a modular parametrization
\[
X_0(P_n)\longrightarrow E_A.
\]
The provisional target is a lower bound of order \(\sqrt{n!}/\log(n!)\), with every normalization and Manin-constant issue explicit. Determine exactly which independent upper-degree estimate would turn the result into an exclusion.

A related issue within scope is how the archimedean contribution compensates for changes of finite discriminant under a fixed-degree rational isogeny. If developed, distinguish Faltings height from finite minimal discriminant and state its normalization.

## Method and boundaries

1. Express the two real-rectangular periods through complete elliptic integrals, accounting for the minimal differential and either sign of A.
2. Prove elementary uniform upper and lower bounds for the period area and its asymptotic constant.
3. Verify modularity, the pullback formula, the precise Petersson norm convention, and the known status of the needed Manin constant.
4. Integrate the first Fourier coefficient over an embedded cusp strip to obtain a uniform analytic lower bound.
5. Isolate the exact gap between a degree-growth theorem and classification of Brown indices.

This reserves archimedean area and modular degree, not the rational isogeny graph, finite-discriminant envelope, odd division images, Selmer groups, rank, Tate-Shafarevich groups, Pell orders, prime-assignment support, or factorial-polynomial fields. The newly appearing research/web-frey-two-selmer-growth reservation owns the Selmer direction and will not be duplicated.

## Coordination record

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md at live main. The parent workspace files referenced by AGENTS.md were not available in this environment. The user's pure-mathematics and manuscript-only instructions govern the work.

Inspected all 20 research branches in the initial inventory and their topic notes through parallel read-only audits. Rechecked live branches and open PRs before reservation. A new Selmer-growth reservation appeared during selection and was read in full; the initial candidate was abandoned before creating any branch. No modular-degree/archimedean reservation was present in the final check. There were no open PRs.

Neighboring main notes inspected include E-factorial-conductors, E-frey-two-isogeny-optimality, E-frey-isogeny-towers, E-frey-odd-neutrality and the PRO-06 automorphic manuscript. They concern other invariants or methods.

## Hypotheses, first gap and next lemma

The intended degree bound is unconditional given a hypothetical Brown solution; ordinary abc and the announced standing hypotheses are not needed. Any extra upper bound on modular degree would be a separate stated hypothesis.

First proof obligation: establish the exact minimal-differential period area and the direction of the modular-degree identity. Next lemma: an explicit complete-elliptic-integral area estimate, uniform in both signed models.

Even a proved large degree does not contradict the existence of an elliptic quotient. No independent upper degree bound sufficient for classification is presently asserted. No new Brown index or numerical range is excluded.

No Lean, research code, mathematical experiment, numerical enumeration or counterexample search will be used. Only this manuscript will be edited; shared indexes and the claims database remain with the integrator.
