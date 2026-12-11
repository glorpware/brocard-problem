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
