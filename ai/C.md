id=C status=heuristic branch=branches/C-analytic.md
C1,C3,C4 topics only. C2 Størmer/Lehmer: fixed prime set; fails for growing primes.
C5.1 published: Bui–Pratt–Zaharescu Thm 1.1, Rem 1.4, #n≤N with s n!=P(x) ≪ N^(33/34) or N^(12√2−16+ε), fixed deg(P)≥2, s≠0.
C5.2 h: n!=x^r(x+1) finite for fixed r≥2. C5.3 h: at capacity r(r−1), simple factors have large non-r-divisible part.
C5.4 derived: I=[u,u+H)⊂[N,2N), K=N/log N, M=floor(N^θ), 1/1000≤θ<17−12√2. Count ≪ min(H,1+H^(2/3)K^(1/3)/M) for H≤floor K, ≪H/M otherwise. Uniform density ≪(log N)^(-1/3) for H≥N^(31/34). BPZ Prop 3.2, C5.5.
C5.5 formalized: at most T endpoints per ordered pair of positive even offsets <h gives |S|≤4 ceil(H/h)+h²T.
C5.6 derived: across all n the only gap-2 solution pair is (5,7); no gap-4 pair. Explicit small quadratic units for d=2,4. Bugeaud–Laurent Thm 4 at p=2, (μ,ν)=(15,10), bounds the independent case; elementary local lifting for dependent units. C5.7 and C5.8 give congruences and strict real margin at 10^9. P2.1 covers small starts (published scan). Independent AI review.
C5.7 formalized: roots at n,n+d independently ≡±1 mod 2^k if 2^(k+1)|n!.
C5.8 formalized: ℓ=log(n+4); 10000ℓ(ℓ+.35)(ℓ−5.7)²<.99n for every real n≥10^9.
C5.9 derived: no adjacent Brown indices starting at n≥10^18. Dyadic logarithms with a regulator-dependent height product. See ai/C5.9.md.
C5.10 derived: p=7 gives unconditional cutoff 10^15; with reported search P2 the only adjacent indices would be 4,5. See ai/C5.10.md.
C5.11 formalized: uniform real logarithmic margin <.93√n for n≥10^15, used by C5.10.
C5.12 formalized: v(v+1)=Ru(u+1), R>1, u≠0 ⇒ gcd(u,v)²≤R|u|+|v|.
C5.13 formalized: K sign rows aligned at weight w with pair correlations ≤E<w obey K(w−E)≤M−E, M total weight.
C5.14 derived: at most 4 log N Brown indices in [N,N+H] for N≥64, H log(2N)≤N/10. Dyadic summation gives B(X)≪(1+log X)³, all indices.
C5.15 formalized: agreement moduli divide pair differences of the distinct integers; diameter U gives correlation bound 2 log U−M in C5.13.
C5.16 formalized: signed neighboring factors align at the full 2-block of N!/4, with diameter ≤4√(N!/4) exp(H log(2N)/2) and dyadic log weight ≥N/4.
C5.17 formalized: B(X)≤10000(Nat.log2 X+2)³ for every X∈ℕ, from the 8 log N local bound when H log(2N)≤N/16, C5.15–16 and C5.19.
C5.18 derived: all fixed P∈ℚ[T], deg P≥2, s∈ℚ× satisfy #{n≤X:P(x)=s n!, x∈ℤ}≪_{P,s}(log(2X))³ via a Vandermonde determinant and one fixed prime.
C5.19 formalized: for arbitrary predicates the local 8 log N bound on these windows implies ≤10000(k+1)³ indices through 2^k. Details in ai/C5.12.md–ai/C5.19.md.
