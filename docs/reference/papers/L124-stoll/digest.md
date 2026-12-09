L124 | pp 32-35 of 4 | done

# Introductory Number Theory — 18. Legendre's Theorem

## Results
[p. 33]

**18.1. Definition.** Two ternary quadratic forms Q, Q' are equivalent if
(18.1.a) Q'(x,y,z) = λ Q(a_11 x + a_12 y + a_13 z, a_21 x + a_22 y + a_23 z, a_31 x + a_32 y + a_33 z)
with λ ∈ Q^× (nonzero rational) and T = (a_ij)_(1<=i,j<=3) ∈ GL_3(Q).

**18.2. Necessary Conditions for Solubility.** For Q(x,y,z) = a x^2 + b y^2 + c z^2 with abc squarefree, the existence of a nontrivial solution requires:

(1) Not all of a, b and c have the same sign.

(2) If abc is odd, then a, b and c are not equal mod 4.

(3) If a is even (say), then b + c ≡ 0 or a + b + c ≡ 0 (mod 8).

(4) If p | a is odd, then -bc is a quadratic residue mod p.

(5) If p | b is odd, then -ca is a quadratic residue mod p.

(6) If p | c is odd, then -ab is a quadratic residue mod p.

**18.3. Theorem (Legendre).** Let Q(x,y,z) = a x^2 + b y^2 + c z^2 with abc squarefree satisfy the conditions in 18.2. Then there exists a nontrivial solution in integers.

[p. 34]

**18.4. Corollary.** If a x^2 + b y^2 + c z^2 = 0 has a nontrivial solution in integers, then it has one such that

(18.4.a) max{|a| x^2, |b| y^2, |c| z^2} <= 4π^(-2/3) |abc| < 1.865|abc|,

or equivalently,

(18.4.b) |x| <= 2π^(-1/3) sqrt(|bc|), |y| <= 2π^(-1/3) sqrt(|ca|), |z| <= 2π^(-1/3) sqrt(|ab|).

[p. 35]

**18.5. Theorem (Holzer).** If a x^2 + b y^2 + c z^2 = 0 (with abc squarefree) has a nontrivial solution in integers, then it has one such that

(18.5.a) max{|a| x^2, |b| y^2, |c| z^2} <= |abc|,

or equivalently,

(18.5.b) |x| <= sqrt(|bc|), |y| <= sqrt(|ca|), |z| <= sqrt(|ab|).

## Notation
[p. 32]

- Q, Q': ternary quadratic forms (Q also denotes the rational field in GL_3(Q) and Q^×).
- a,b,c: diagonal coefficients; x,y,z: solution coordinates; abc squarefree means squarefree coefficients, pairwise coprime.
- [p. 33] D = |abc|; Λ ⊂ Z^3: lattice; Δ(Λ): covolume; Λ_p: local congruence lattices.
- [p. 34] u_p ∈ Z: local root; S ⊂ R^3: elliptic cylinder; ξ,η,ζ: real coordinates of S.
- [p. 35] α: real scaling parameter in the proof of 18.4.

## Proofs
[p. 32]

### 18.1. Definition and reduction to squarefree diagonal coefficients
[p. 32–33]

- Every non-degenerate ternary quadratic form is equivalent to Q(x,y,z) = a x^2 + b y^2 + c z^2 <= repeated completion of squares by a linear substitution, with scaling if necessary to keep integral coefficients.
- Q has a nontrivial integral (equivalently rational) zero iff Q' does <= invertible rational substitution and nonzero scaling in (18.1.a).
- Assume gcd(a,b,c) = 1 <= divide out the common factor.
- If d^2 | a (say), move d^2 into the x^2 term; obtain an equivalent form with smaller coefficients. Repeat until a,b,c are squarefree.
- If p is prime and p | b,c, then p | x <= gcd(a,b,c) = 1 and Q(x,y,z) = 0 mod p.
- Substitute x -> px and divide Q by p; obtain smaller coefficients. Repeat to make coefficients pairwise coprime.
- Thus assume abc squarefree.

### 18.2. Necessary Conditions for Solubility
[p. 33]

- Conditions (1)–(6) are listed as necessary; the source gives no detailed derivation.
- For odd primes p not dividing abc, there are always nontrivial solutions mod p <= argument analogous to Lemma 15.7. Thus no restriction arises at these primes by this method.
- Testing the conditions requires factoring a,b,c. Finding solutions of diagonal ternary quadratic forms also permits integer factorization; hence this problem is at least as hard as factoring integers. [note: reduction to factoring is asserted, not proved here.]

### 18.3. Theorem (Legendre)
[p. 33–34]

- Set D = |abc|. Construct Λ ⊂ Z^3 with
  (18.3.a) 2D | Q(x,y,z) for all (x,y,z) ∈ Λ, and Δ(Λ) = 2D.
- For every odd p | D construct Λ_p with p | Q(x,y,z) for all (x,y,z) ∈ Λ_p and Δ(Λ_p) = p.
- Construct Λ_2 with 2 or 4 dividing Q on Λ_2 and Δ(Λ_2) = 2 or 4, respectively, according as abc is odd or even.
- Λ = intersection_(p|D) Λ_p is claimed to satisfy (18.3.a) <= the local lattice properties. [note: the printed intersection index p|D omits Λ_2 when D is odd, although Λ_2 is constructed in both cases.]
- [p. 34] For odd prime p | a (similarly for b or c), choose u_p ∈ Z with p | b u_p^2 + c <= (4).
- Set (18.3.b) Λ_p = {(x,y,z) ∈ Z^3 : y ≡ u_p z (mod p)}; p | Q on Λ_p and Δ(Λ_p) = p <= defining congruence.
- If abc is odd, set (18.3.c) Λ_2 = {(x,y,z) ∈ Z^3 : x + y + z ≡ 0 (mod 2)}.
- If a is even (say) and b + c ≡ 0 (mod 4), set (18.3.d) Λ_2 = {(x,y,z) ∈ Z^3 : x ≡ y + z ≡ 0 (mod 2)}.
- If a is even (say) and b + c ≡ 2 (mod 4), set (18.3.e) Λ_2 = {(x,y,z) ∈ Z^3 : x ≡ y ≡ z (mod 2)}.
- These Λ_2 have the required divisibility and covolume in their respective cases <= the defining parity congruences, by direct checking.
- Assume the sign of c differs from that of a and b <= (1), with the exceptional sign placed at c. Take the elliptic cylinder
  (18.3.f) S = {(ξ,η,ζ) ∈ R^3 : |a| ξ^2 + |b| η^2 < 2D and |c| ζ^2 < 2D}.
- (18.3.g) vol(S) = π (2D/sqrt(|ab|)) 2 (sqrt(2D)/sqrt(|c|)) = (4 sqrt(2) π D sqrt(D))/sqrt(D) = 4 sqrt(2) π D > 16D = 8Δ(Λ) <= (18.3.a), (18.3.f).
- There exists nonzero (x,y,z) ∈ Λ ∩ S <= Minkowski's Theorem 16.5 and (18.3.g).
- 2D | Q(x,y,z) <= (18.3.a).
- The source writes |Q(x,y,z)| = (|a|x^2 + |b|y^2) - |c|z^2. [note: the displayed equality lacks absolute value bars around the difference on its right-hand side.]
- |Q(x,y,z)| < 2D <= both nonnegative terms of the difference are < 2D by (18.3.f).
- Q(x,y,z) = 0 <= 2D | Q and |Q| < 2D. This solution is nontrivial.

### 18.4. Corollary
[p. 35]

- max{|a| x^2, |b| y^2, |c| z^2} < 2|abc| for a nontrivial integral solution <= proof of 18.3, (18.3.f).
- The proof still works with αD in place of 2D in S for α > 4π^(-2/3).
- For each α > 4π^(-2/3), some nontrivial solution satisfies max{|a| x^2, |b| y^2, |c| z^2} < α|abc| <= preceding proof with rescaled S.
- One solution satisfies this strict inequality for all α > 4π^(-2/3) <= S contains only finitely many lattice points (restrict α to a decreasing sequence bounded above).
- Hence (18.4.a), and equivalently (18.4.b), follow.
- [note: the statement of 18.4 does not explicitly assume abc squarefree; its proof invokes 18.3 without spelling out the extension to general coefficients.]

### 18.5. Theorem (Holzer)
[p. 35]

Proof outline only in the source:
- Assume a,b > 0 and c < 0 (say) and a given solution has |z| > sqrt(ab).
- Construct another solution with smaller |z|. [note: the source states this step but does not give the construction.]
- A nontrivial solution with smallest |z| must have |z| <= sqrt(ab) <= descent.
- The bounds on x and y then follow <= a x^2 + b y^2 = |c| z^2. This gives (18.5.a)–(18.5.b).

## Computations
[p. 33–35]

No computational experiments, ranges or timings are reported. The lattice-volume calculation is in (18.3.g); the numerical bound 1.865 is retained in (18.4.a).

## Remarks
[p. 32–34]

- Diagonalization may be computationally disadvantageous because the resulting coefficients can be much larger than the original ones.
- The ellipsoid |a|ξ^2 + |b|η^2 + |c|ζ^2 < 2D is too small for the proof of 18.3.
- The proof did not require the existence of solutions mod 4 or mod 8.
- One can always leave out the conditions at one place: powers of 2, one odd prime, or the infinite place (the sign condition). Essentially by quadratic reciprocity, the number of places where the conditions fail is always even.
- Using the mod 4/mod 8 conditions instead, one could construct a lattice of covolume 4D with divisibility by 4D; then the ellipsoid would be large enough, without requiring the sign condition. [note: this alternative construction is not supplied.]
- There is also a proof by descent.

## Cites
[p. 33–34]

No external numbered references are invoked in §18. Internal references:
- Lemma 15.7: analogous argument for nontrivial solutions mod odd primes not dividing abc.
- Theorem 16.5 (Minkowski): a symmetric convex body of volume > 8Δ(Λ) in R^3 contains a nonzero lattice point; applied to S and Λ in 18.3.
