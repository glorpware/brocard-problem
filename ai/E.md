id=E status=heuristic branch=branches/E-geometry.md
E1.1 published: abc => finitely many Brocard indices (L11 Prop 1, L18 Thm 1.5). Lean: AbcBound is an explicit argument; see ai/E1.1.md.
E1.2 derived: normalized triple from F=n!, X=m^k, g=gcd(F,X). E1.3 derived: ∀η>0 ∃N ∀n≥N ∀m≥1 ∀k≥2, |X−F|≥F^(1−1/k−η) under abc.
E1.4 derived from .3: fixed k, log(min gap)/log F → 1−1/k. E1.5 derived from .3: both adjacent squares eventually nearest perfect powers; L120 asks for all n≥8.
No numerical N. Each E1.x digest points to the proof and evidence. E3 speculation (Frey curves); E4 see A6.3.
E1.6 heuristic: F=x^k±y^k, x,y>0, k≥5 => n<max(363058741,125 log K(1/999)) under abc. Normalize T=F/gcd(x,y)^k; defect (999/1000−2/k)log T−log rad T≤a log K; valuation residues+Dusart L152 give >n/125. Two exact coefficient checks; referee/Lean unavailable. See ai/E1.6.md. No dependency on J5.7.
