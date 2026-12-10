id=C status=heuristic branch=branches/C-analytic.md
C1,C3,C4 topics only. C2 Størmer/Lehmer: fixed prime set; fails for growing primes.
C5.1 published: Bui–Pratt–Zaharescu Thm 1.1, Rem 1.4, #n≤N with s n!=P(x) ≪ N^(33/34) or N^(12√2−16+ε), fixed deg(P)≥2, s≠0.
C5.2 h: n!=x^r(x+1) finite for fixed r≥2. C5.3 h: at capacity r(r−1), simple factors have large non-r-divisible part.
C5.4 derived: I=[u,u+H)⊂[N,2N), K=N/log N, M=floor(N^θ), 1/1000≤θ<17−12√2. Count ≪ min(H,1+H^(2/3)K^(1/3)/M) for H≤floor K, ≪H/M otherwise. Uniform density ≪(log N)^(-1/3) for H≥N^(31/34). BPZ Prop 3.2, C5.5.
C5.5 formalized: at most T endpoints per ordered pair of positive even offsets <h gives |S|≤4 ceil(H/h)+h²T.
C5.6 derived: across all n the only gap-2 solution pair is (5,7); no gap-4 pair. Explicit small quadratic units for d=2,4. Bugeaud–Laurent Thm 4 at p=2, (μ,ν)=(15,10), bounds the independent case; elementary local lifting for dependent units. C5.7 and C5.8 give congruences and strict real margin at 10^9. P2.1 covers small starts (published scan). Independent AI review.
C5.7 formalized: roots at n,n+d independently ≡±1 mod 2^k if 2^(k+1)|n!.
C5.8 formalized: ℓ=log(n+4); 10000ℓ(ℓ+.35)(ℓ−5.7)²<.99n for every real n≥10^9.

C6.1–4 derived: signed complete prime-power assignments, aligned-coordinate packing, and B(X)=O((1+log X)^3) unconditionally. Window N>=64, integer 0<=H<=N/(10 log(2N)): at most 4 log N indices. Scalar window constraints permit infinite cubic-logarithmic growth. Independent AI hostile review; no formalization of the count. C6.5 is unbuilt/draft Lean integer kernel. See ai/C6.md and branches/C-brown-index-count.md.
C7.1–3 derived: fixed P in Z[x], deg>=2, s!=0 integral: O_{P,s}((1+log X)^3) eligible indices. Root multiplicities and fixed bad-prime losses retained in a Vandermonde argument; pure linear powers treated separately. Fixed rational P,s and rational x reduce to this theorem. Independent AI review; constants not coefficient-uniform. See ai/C7.md and branches/C-polynomial-factorial-count.md.
