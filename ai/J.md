id=J status=heuristic branch=branches/J-generalized.md  n!+A=m^k, |m|>=2
F: J1.1 neg exponent->m=±1; .2 n!!=m^k | J2.1 valuation_lock; .2 n<q(t+1); .3 a^k shift
F: J3.1 exponent_cover; .2 h^2|n!; .3 quartic cert
F: J4.1 prime shift n<2p; .2 q|m->n<2q; .3 r!=1 mod p; .4 reflected; .5 p^(e-1)=1
F: J5.1 q|r-1; .2 LTE once; .3 cube gap; .4 .5 mass bounds; .6 Barfield
computed: J4.8 Wilson<=1e6. h (computed, scripts removed): J3.6 sieve 8..27182; .8 |A|<=200 n<=399; .9 T mass; J4.7 p<=1000 (n<=6); J5.8 n<=30; J6.2
h: J3.4 2|m^k-n!|>n (k>=3) needs J3.5 published unread + review; J3.7; J4.9; J4.10; J5.7; J5.10
conj J4.11 prime values
todo: read the J3.4 sources L53 L72 and the relevant parts of L30 L86, referee J3.4
E1.6 derived: abc excludes k≥5 at large n for both signs. E1.7 settles even-degree sums for k≥4. E1.9–10 constrain g=gcd(x,y) for both cubic signs, including g<G exp(−n/10) for n≥7000000 unconditionally, G³ largest cube divisor. See ai/E.md.
J2.4 derived: exact local kth-power criterion in Z. J7.1–6 derived under abc: composite versus powerful shift scales, prime support and growing k; see ai/J7.md.
J8: fixed-k gcd/gap region; exact-gcd constructions unconditional, converse abc. Radical-budget minimum exponent (k-1)/(k-1+rho), 0<rho<=1. See ai/J8.md; .1-.2 Lean formalized, .3-.6 reviewed derivations, .7 dual exact computation.
J8.8–14 continuation: exact interval gcd counts/product TV, abc moment transition, Dickman limit, radical-budget counts. Written proofs await independent review; .14 computed. See branches/J-gcd-gap-counting.md.
J8.15–19: exact smooth-part mass polytope; sharp radical projections; local good-index density and bounded gaps, density-one extension via stated external theorem. See branches/J-gcd-gap-smooth-mass.md. Written proofs h; .18 computed.
J8.20–26: ordinary-abc rough base squarefreeness and isolated critical gap square; unconditional quadratic interior and all-index counts; full joint radical region under EXTRA bounded-degree Vojta. See branches/J-gcd-gap-rough-squarefree.md. .26 computed, proofs await review.
