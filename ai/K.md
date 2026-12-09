id=K status=heuristic branch=branches/K-gamma.md  n!+p=m^k via Gamma/log
F: K1.1 p/m^k<=k log m-log n!<=p/n!; .2 integer log isolation; .3 certificate iff
F: K2.1 unique Gamma root per cell; .2 cell bounds | K5.1 ratio pairs; .2 no 3 consecutive powers of b; .3 Gamma ratios
h (computed, scripts removed): K3.2 n!+-2^1000 n<=4158; K3.7 prime strip n<=1e5 (16 cand, none)
h: K2.3 Lambert width<.0301; .4 x-n~h/(n! log n); K3.1 n<max(6 log H,J) (published unread); K3.3 K3.4 K3.5 K3.6 K3.8 K3.9; K5.4
D K4.1 fixed relative window p=min(1,log((1+d)/(1-d))/log b); .2 discrepancy O_b(N^-1/3), count error N^2/3; .3 joint phase equidistribution for irrational log ratio (qualitative only).
C K4.4 n=1..1e6,b=2,3,8 rational tolerances,16M matching indicators. At10%:289359,182010,joint52876. Cumulative fixed-point logs vs anchored Stirling; exact endpoints; data/K4_counts_1000000.json.
D K4.5 moving d_n=c*n^-alpha: A~2c*N^(1-alpha)/((1-alpha)log b),0<alpha<1/3. Apply discrepancy to BOTH endpoint phases; floor identity has lower-integer correction.
D K4.6 fixed r blocks: along log_b N mod1->tau, law=(U+j(tau+log_b T))mod1, U,T uniform independent. No global limit r>=2; r>=3 on 2D progression torus.
D K4.7 adjacent nontrivial proximity events: P(log_b N)+o(1), nonconstant P; no natural density. Explicit Fourier series, tail<=log b/(2*pi^3*K^2).
D K4.8 exact relative/log-window iff. Targeted Lean4.24 build+axiom audit passes; registry lean_state=draft until whole-project gate. Does not formalize analytic laws.
D K4.9 logarithmic index weights1/(n*H_N): law=(U+jV)mod1; pairwise independent, not mutually independent r>=3.
Proofs/reviews/verification: docs/research/K4-*.md. Unconditional; fixed base, block, tolerances. No unit-shift/varying-square-base inference; no novelty claim.
not computed: K2.3-K2.5 tables (need mpmath)
todo: referee K3.1/K3.6
