# Polynomial units for consecutive factors

**Precise connection.** Two Brown indices $n,n+d$ give $y^2-Rx^2=1-R$ with $R=(n+1)\cdots(n+d)$. An identity $A^2-RB^2=1$ can furnish a small unit at an integer, as at [distances two and four](../ai/C5.6.md). A small unit can contradict the [regulator bound](C-multiplier-regulator.md). The obstruction here limits which gaps that strategy can address.

AI research and independent AI review. Only R4.29 has a Lean declaration.

### R4.29 · Why the two colors agree

**Plain statement:** Let p be odd with 2p ≤ d < 3p and give indices 0 through d−1 colors tᵢ modulo two. Suppose adjacent colors agree at odd starting indices and |S| tᵢ + ∑_{j ∈ S} tⱼ has one value across all residue classes S modulo p and all i in S. Then all colors agree, provided that when d = 2p we also have t₀ = t_q for some p < q < d.

**Proof idea:** Every residue class has two or three elements. A triple has a single color and forces the common value to vanish. On a pair the two colors sum to that value. Thus stepping by $p$ always adds the same constant. Each even-start adjacency in the first $p$ positions becomes an odd-start adjacency after this step, so the first $p$ colors agree. If no triple occurs, the additional equality across the two halves forces the same constant to vanish.

**Lean:** `Brocard.FactorialPell.coloring_constant` in [PellColoring.lean](../lean/Brocard/Models/PellColoring.lean).

[Details](../docs/research/2026-12-12-polynomial-units.md).

### R4.30 · All lengths and polynomial substitutions

**Plain statement:** For $P_d(X)=\prod_{i=0}^{d-1}(X-i)$, a nonconstant complex polynomial unit of norm one for $\sqrt{P_d}$ exists exactly when $d=2,4$. Every even $d\ge6$ remains impossible after polynomial substitution and removal of square factors.

**Proof idea:** Odd lengths fail by degree, while $2X-1$ and $X^2-3X+1$ give the small examples with second coordinates 2 and 1. Leading terms at infinity determine a rational normalized pair, whose square gives a rational unit of norm one. Choose a rational unit of least positive degree and color each root by the sign of its first coordinate. A constant coloring gives a unit of half that degree. The real signs of the differences and their valuations at one suitable prime give R4.29, with a second prime at the endpoint. Finally the product over all preimages of a substitution is a unit downstairs, and all factors grow on the same branch at infinity.

This generalizes [R4.20](../ai/R4.20.md). It says nothing about a small unit that occurs at just one integer.

[Details](../docs/research/2026-12-12-polynomial-units.md).

### R4.31 · The five vertices for distance three

**Plain statement:** For rational c,b,λ with λ≠0 put t=c+λ(T−b)². The squarefree part of t³−t has a nonconstant polynomial Pell unit over the complex numbers exactly for c=0,±1,±2. At gap five, dropping the second or fourth factor leaves a non-Pellian quartic.

**Proof idea:** At $0,\pm1$ one drops a square factor. At $\pm2$ one adjoins a square factor to complete a run of four. For every other vertex a unit would descend by reflection to $Y^2=(t-c)(t^3-t)$ with a pole at infinity. Its two infinities map to opposite points $(0,\pm c)$ on $y^2=(x-1)(x^2-c^2)$ and their difference would have finite order. In an integral model, doubling once or twice gives a negative 2-adic valuation of the first coordinate. Each subsequent doubling decreases it, which precludes finite order.

**Limit.** These complex units need not have rational coefficients for a prescribed $\lambda$. The integer square cases are treated in [C5.51](C-multiplier-regulator.md).

[Details](../docs/research/2026-12-12-polynomial-units.md).
