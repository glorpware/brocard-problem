id=H status=heuristic branch=branches/H-variants.md  A=x²-n!
F: H1.1 offset_square_mod(p<=n); .2 kernel_square_mod_multiple(3t<=n); .3 reduced_box_injective; .4 normalize_quadratic_window; .5 six; .9 ten; .14 coefficient<=11/9; .15; .16 box_contradiction; .17 index_cap
h: .6 window[-n²,n²]; .8 119/100 (n=10); .11 n!-floor²>=11n²/9; .12 nonsquare up>=5n² (uses L71); .18 n^{4√e}
h (computed, scripts removed): .7 .10 .13 (n<=2047); .19 all solutions |A|<=5000 (533 rows)
H2 F: .1 4H+t²=m² iff factor pair; .2 t²4n(n-1)<=n!; .3 lift. h: .4 max K(q²-1),K(q²)>=q; .5 .6 .7
H3 F: .1 k=2 none, .2 k=4 identity, .3 k=6 only a=2, .4 k=8 none; .9 scaled brackets, .10 k12 none, .11 k10 none, .12 k16 none. D: .7 a<2^(5k)k^(k+1), .19 denominator refinement. C: .8 eight lengths (tail proved, prefix computed), .18 finite prefixes, .20 k18 none (reduction proved, exceptions computed), .21 k18 exceptions. D: .22 .23 .26 multistep bounds and projection. C: .24 .25 .27 k22,26,30,36,40,44,48 none. h: .5 k3, .6 Faltings. ai/H3.md
H4 F: .1 lag4, .2 r>=2m, .3 not both q²-1,q², .4 7/14, .5-.7 sign identities. h: .8
H5 F: .1 primes, .2 perturbed roots. derived .3 abc quality; h: .4 empty blocks, .5 gap>n, .6
H6 h .1 bounds; .2 J(n) n<=25 (computed, scripts removed)
todo: referee .6 .11 .12; read L71 L67
H5.7 D K(m±1)>(log(n)-1-log(2)/n)/2.03248; each normalized/unnormalized factor needs exponent>=10 at n>=1e9. P2.1 published prefix => three known pairs when either m±1 is10-free. No abc or P2 dependency; optional17-free discussion separately assumes P2. H-bounded-exponents.md.
