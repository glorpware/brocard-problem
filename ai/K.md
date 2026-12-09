id=K status=heuristic branch=branches/K-gamma.md  n!+p=m^k via Gamma/log
F: K1.1 p/m^k<=k log m-log n!<=p/n!; .2 integer log isolation; .3 certificate iff
F: K2.1 unique Gamma root per cell; .2 cell bounds | K5.1 ratio pairs; .2 no 3 consecutive powers of b; .3 Gamma ratios
h (computed, scripts removed): K3.2 n!+-2^1000 n<=4158; K3.7 prime strip n<=1e5 (16 cand, none)
h: K2.3 Lambert width<.0301; .4 x-n~h/(n! log n); K3.1 n<max(6 log H,J) (published unread); K3.3 K3.4 K3.5 K3.6 K3.8 K3.9; K5.4
D K4.1 p=min(1,log((1+d)/(1-d))/log b); .2 discrepancy O_b(N^-1/3); .3 two bases independent for irrational log ratio.
C K4.4 n<=1e6,b=2,3,8 tolerances,16M indicators; 3 methods agree (2 Decimal-log interval + integer-only scripts/gamma/k4_integer.py). At10%:289359,182010,joint52876; docs/data/k4-counts-1000000.json.
D K4.5 d_n=c*n^-alpha: A~2c*N^(1-alpha)/((1-alpha)log b),0<alpha<1/3; moving endpoint proof.
D K4.6 fixed blocks along log_b N mod1->tau: (U+j(tau+log_b T))mod1. No global limit r>=2; r>=3 progression torus.
D K4.7 adjacent frequency=P(log_b N)+o(1), nonconstant for nontrivial windows; Fourier tail<=log b/(2*pi^3*K^2).
D K4.9 weights1/n: progression Haar (U+jV); pairwise independent, not mutually independent r>=3.
D K4.10 uniform adjacent rectangles: E_N=N^-1/3(log(2N))^2/3; mixed frequencies include initial |k|/|h+k| term.
D K4.11 d_N=c*N^-alpha fixed THROUGHOUT each horizon,0<alpha<1/6: A_N~N*P_N. Cluster A_N/N^(1-2alpha)=[4c^2/(L(b-1)),4bc^2/(L(b-1))],L=log b. Jump has triangular transition; not a theorem for d_n.
D K4.12 any finite real bases: Haar on subtorus of integer relations among 1/log b_i. Pairwise independence insufficient; no 2,3,5 assertion.
D K4.13 independent INTEGER bases: explicit finite bound, discrepancy O(1/log N), uniform windows. Bound is trivial (=1) for bases 2,3 up to N=1e13.
D K4.14 CONDITIONAL on |h1/L1+h2/L2|>=c*||h||^-kappa,kappa>=1: D=O(N^-1/(kappa+2)*log(2N)^4/(kappa+2)). Not established for 2,3.
D K4.15 weights n^-s: s<1 rotating progression laws, T density (1-s)t^-s; s=1 Haar; s>1 exact atomic law.
D K4.16 ANY s_N->1: progression Haar; fixed-character error O(|s-1|+1/log N), target1_{A=B=0},uniform s in[3/4,5/4].
C K4.17 n<=1e6 starts, includes factorial1e6+1;16M pair indicators, same 3 methods agree. At10%:base2=77276,base3=28819; docs/data/k4-pairs-1000000.json.
F K4.8 window iff; K4.18 reciprocal-log resonance (helper identity for .12). Full build 2026-12-09, standard axioms.
Proofs: docs/research/K4-*.md; refereed 2026-12-09 (fresh Claude agent, in claims db). Fixed bases/blocks; .14 hypothesis explicit; no abc used, novelty or Brocard exclusion claimed.
not computed: K2.3-K2.5 tables (need mpmath)
todo: referee K3.1/K3.6
