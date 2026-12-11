# Simultaneous factorial power classes via Runge expansion

Continuation of the explicit Padé branch, 2026-12-11. D3.29–32 are unconditional written proof candidates, not independently reviewed; D3.33 is finite computed evidence. No abc input and no Lean build. The prior Padé height hypothesis D3.25 is still open.

### D3.29 Uniform simultaneous power-class obstruction at infinity (heuristic)

Plain statement: Let r>=2, F,L>=1 be integers, A_i distinct positive divisors of L, 0<=e_i<r, and k=sum e_i>0 divisible by r. If F>4(4r^2 L)^k, the positive products prod(F A_i)^e_i and prod(1+F A_i)^e_i cannot both be perfect rth powers. Unconditional explicit Runge-type written proof, including nonzero rational remainder and composite r.

[Full proof, scope and evidence](../docs/research/D3-power-class-runge.md#1-uniform-power-product-obstruction-d329).

### D3.30 Joint factorial and shifted factorial power-class rank (heuristic)

Plain statement: For prime r let G_r be positive rational classes modulo rth powers. For t distinct n_i in [N,N+H], L=(N+H)!/N!, if N!>4(4r^2 L)^((r-1)t), the augmented vectors (1,[n_i!],[n_i!+1]) are independent over F_r. In particular a t-element set of Brocard indices has t-1 independent factorial-ratio squareclasses under this bound. For t=H+1, the rank sigma_r of shifted factorial classes is at least H-rho_r, where rho_r is the rank of the H ordinary increments, hence at least max(0,S-pi(H)), with S the number of H-smooth increments.

[Full proof, scope and evidence](../docs/research/D3-power-class-runge.md#2-joint-rank-and-a-rank-lower-bound-for-shifted-factorials-d330).

### D3.31 Mean shifted power-class rank on square-root windows (heuristic)

Plain statement: For fixed prime r and 0<c<1/sqrt(r-1), the D3.30 full-window bound holds eventually and uniformly for 1<=H<=c sqrt(N). With X tending to infinity, H=floor(c sqrt(X)), M=floor(X/H), the sum of sigma_r(X+jH,H) over 0<=j<M is at least (1-log 2+o(1))X. For each fixed 0<=a<1-log 2 at least ((1-log 2-a)/(1-a)-o(1)) of these blocks have rank >=aH. This is a mean rank bound, not joint independence across blocks.

[Full proof, scope and evidence](../docs/research/D3-power-class-runge.md#3-a-square-root-window-scale-and-mean-rank-d331).

### D3.32 Four-index square-product exclusion with equal increment classes (heuristic)

Plain statement: For every integer D>=1,a>=32 let u=D a^2,v=D(a+1)^2. The product of j!+1 over j=u-1,u,v-1,v is not a square, although the product of the four unshifted factorials is a square. Thus these four indices cannot all be Brocard indices; D can grow arbitrarily. No exclusion of an individual index is asserted.

[Full proof, scope and evidence](../docs/research/D3-power-class-runge.md#4-a-concrete-four-index-exclusion-uniform-in-d-d332).

### D3.33 Exact simultaneous power-class regression certificates (computed)

Plain statement: 7758 coefficient configurations with r=2,3,4, L=6,12,24,36, t=2,3,4 distinct divisors and all positive exponents below r summing to a multiple of r: independent binomial convolution and rth-power coefficient recursion agree, with integral scaled coefficients and nonzero omitted term through degree k. In 704 leading-power cases the shifted product is directly verified not to be a power at the first integer above the cutoff. Two exact factorization and GF2 rank methods agree for four windows; N=100000,H=250 yields increment rank 243. 54 explicit family parameter cases verify endpoint arithmetic. Finite tests, not independent review or a direct shifted-rank computation.

[Full proof, scope and evidence](../docs/research/D3-power-class-runge.md#5-evidence-literature-and-self-audit).

## Final continuation: separation and the precise rank barrier

The new written proofs D3.34–37 are pending independent review; D3.38 records finite computations and a fresh replay of D3.33. No Lean build or claim of unconditional finiteness.

### D3.34 Separated power-product cutoff with leading-root denominator cancellation (heuristic)

Plain statement: Let r>=2, F,L positive integers, F>2, 1=A1<...<At divisors of L with successive ratios >=8r+1, 1<=e_i<r, k=sum e_i divisible by r, s=k/r>=1. If 6F>=(r^2 L)^s then prod(F A_i)^e_i and prod(1+F A_i)^e_i cannot both be perfect rth powers. Uniform coefficient dominance and alternating tail give strict nonzero remainder; if prod A_i^e_i=a^r, then a divides L^s and the common denominator is (r^2 L)^s/a. Includes composite r.

[Full proof, scope and evidence](../docs/research/D3-separated-power-classes.md).

### D3.35 Improved factorial-window joint power-class independence (heuristic)

Plain statement: For prime r, N>=8r, H>=1 and t distinct indices n_i in [N,N+H], L=(N+H)!/N!, the condition 6N!>=(r^2 L)^floor((r-1)t/r) gives independence of (1,[n_i!],[n_i!+1]) modulo rth powers. If a prime (N+H)/2<p<=N exists, the initial coordinate 1 can be omitted. For t=H+1 this implies sigma_r>=H-rho_r and the smooth-increment/mean rank bounds from D3.30–31 throughout the enlarged range H<=c sqrt(N), fixed c<sqrt(r/(r-1)), eventually uniformly. Mean constant unchanged. For fixed t with positive s_max=floor((r-1)t/r), also H<=cN for fixed c<1/s_max eventually. No numerical onset or isolated-index exclusion.

[Full proof, scope and evidence](../docs/research/D3-separated-power-classes.md).

### D3.36 Uniform four-index square-product exclusion from a equals seven (heuristic)

Plain statement: For all integers D>=1,a>=7, put u=D a^2,v=D(a+1)^2. The product of j!+1 at j=u-1,u,v-1,v is nonsquare, though the product of those unshifted factorials is square. The proof uses 6(u-1)!>16(v!/(u-1)!)^2 and D3.34; uniform in D. Strengthens D3.32 (a>=32); no optimality claim.

[Full proof, scope and evidence](../docs/research/D3-separated-power-classes.md).

### D3.37 Sharp synthetic barrier for joint power-class rank (heuristic)

Plain statement: For a prime r, finite columns v_i in any F_r-vector space, positive integer T and subset S, there exist pairwise coprime integers C_i>1 all congruent 1 mod T, with C_i an rth power exactly for i in S and independent pairs (v_i,[C_i]), iff the v_i indexed by S are independent. Recursively use C_i=(TP+1)^r on S and (TP)^r+1 off S, P the product of earlier C_j. Consequently the projection bound rank([C_i])>=t-rank(v_i) is attainable, and every singleton S with v_i nonzero is permitted in this abstract model even with fixed congruences. These are synthetic values, not actual shifted factorials; their heights and exact gcd identities are not imposed.

[Full proof, scope and evidence](../docs/research/D3-separated-power-classes.md).

### D3.38 Exact separated-coefficient, cutoff, rank and prior replay checks (computed)

Plain statement: 2145 parameter configurations with r=2..6, t=2..4, geometric and factorial ladders and all positive exponents below r summing to a multiple of r: 16860 exact binomial/differential coefficient identities; 358 leading-power cases with denominator cancellation and strict rational rth-power bracketing at F=max(3,ceil((r^2 L)^s/6)). Four dual GF2 rank windows verify the new cutoff while the old sufficient cutoff fails; at N=100000,H=420 increment rank375 gives lower bound45 for shifted rank. 84 new four-index family and 54 prior endpoint checks; 64 synthetic square sets agree with rank criterion. Prior D3.33 totals and four window records independently replayed. A=(3,4,8,24), r=2, all e_i=1 has square leading product and b3=0,b4=-25/663552; separation cannot be dropped from the coefficient-dominance proof. No proof from finite sampling or direct shifted-factorial rank determination.

[Full proof, scope and evidence](../docs/research/D3-separated-power-classes.md).
