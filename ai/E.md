id=E status=heuristic branch=branches/E-geometry.md
E1.1 formalized: abc => finitely many Brocard indices (also L11 Prop 1, L18 Thm 1.5). Lean: AbcBound is an explicit argument; see ai/E1.1.md.
E1.2 formalized: normalized triple from F=n!, X=m^k, g=gcd(F,X). E1.3 formalized: ∀η>0 ∃N ∀n≥N ∀m≥1 ∀k≥2, |X−F|≥F^(1−1/k−η) under abc.
E1.4 formalized from .3: fixed k, log(min gap)/log F → 1−1/k. E1.5 formalized from .3: both adjacent squares eventually nearest perfect powers; L120 asks for all n≥8.
Ordinary abc gives no numerical N. Each E1.x digest points to the proof and evidence. E3.1–3: exact conductor and checked identities. E4 see A6.3.
E1.6 derived: F=x^k±y^k, x,y>0, k≥5 => n<max(363058741,125 log K(1/999)) under abc. Valuation residues + Dusart L152. Two independent referees (ChatGPT, Claude) passed.
E1.7 derived: even k≥4, positive sums only 2!=1^k+1^k. L30 introduction; 6! excluded mod 3. Unconditional.
E1.8 derived: largest kth-power divisor G_k^k, C_k=F/G_k^k. log C_k/n→log k. The E1.6 scalar inequality admits C_k at k=3,4.
E1.9 derived: cubic ±, g=gcd bases, h=G_3/g. Unconditionally liminf log h/n≥log(3)/6. Under abc limsup≤1−log(3)/3 along solutions n→∞.
E1.10 derived: for n≥7000000 every cubic representation has g<G_3 exp(−n/10) unconditionally. Six valuation bands, L50 Cor 1.7. Each claim has a digest. No Lean declarations for .6–10.
E1.11–17: quantitative abc thresholds, thirty-index windows and exact minima. E-geometry.md.
E1.18–21 derived: binary forms with factorial divisibility. Positive defect gives uniform finiteness under abc; at zero defect height exceeds every fixed power of n!. The four-square boundary occurs unconditionally on y²=x³−36x. See branches/E-factorial-binary-forms.md.
E1.43 conjecture, standing hyp (announced Dec 2026, no published proof): c≤K_j·rad(abc)^(1+1/(j+1)), K_j=2^2^2^(12j+90). Used by E1.22,.28,.29,.33,.34,.39,.40, T1.9,.16,.17 (j named in each).
E1.22 F: under .43 j=0, n<2^(2^90−88). E1.23: slope-two target C≤10^141698. E1.24 F, .27: simple-prime log mass (abc). E1.25: v₂,v₃ force a prime >(1.24245−o(1))n (abc); .26 F; .28 explicit under .43. E-conditional-abc.md, E-two-prime-obstruction.md.
E3.4: factorial orders, narrow class numbers. E3.5,.6 h (GRH; await referee). E-factorial-orders.md.
E1.29–41: sharp cutoff, quadratic lifts, partial valuations (.29,.33,.34,.39,.40 under .43); constants at 110000 and 10^9 (.30, no hyp). .36,.38: separate numerical hyps. h, await referee: .35 (Baker), .37, .42. E1.44 conjecture: c<rad(abc)². E1.45 h: .44 ⇒ n≤148 ⇒ classification with P4. docs/reducing-the-upper-bound.md.

E6: all primitive fixed-curve coupled tuples and exact R_n. Continuation .7–11: explicit heights, exact minima, effective 2/3 onset, permanent 211 deficit, data to100000, and CM height exponent5/6. ai/E6.md. No abc or GRH; complete elliptic proofs remain derived.

E7: integral Frey no odd cyclic isogenies; full class=2-component. ai/E7.md.

E7.5–10: pure cubic S-class obstruction and Frey full mod3 image (written, h); finite exact relation certificates n8..12 (computed); n9 genuine false positive. ai/E7.md.
