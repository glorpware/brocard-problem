L113 | pp 1-3 of 3 | done

# The congruence ((p-1)/2)! ≡ ±1 (mod p)

[p. 1] JSTOR cover; Mordell's note occupies pp. 2-3 of the PDF (printed pp. 145-146).

## Results

[p. 2] Let p be an odd prime. Wilson's theorem gives (p-1)! + 1 ≡ 0 (mod p).
- (W.1) If p ≡ 1 (mod 4), (((p-1)/2)!)^2 + 1 ≡ 0 (mod p).
- (W.2) If p ≡ 3 (mod 4), (((p-1)/2)!)^2 - 1 ≡ 0 (mod p).

(1) ((p-1)/2)! ≡ (-1)^a (mod p), where a = 0 or 1, for p ≡ 3 (mod 4).

**Theorem.** If p is a prime ≡ 3 (mod 4) and p > 3, then in (1)

(2) a ≡ (1+h(-p))/2 (mod 2),

where h(-p) is the class number of the quadratic field k{sqrt(-p)}.

## Notation

[p. 2] E = ((p-1)/2)!; r_1, r_2, ... are the R quadratic residues of p less than p/2; n_1, n_2, ... are the N quadratic nonresidues less than p/2; r'_1, r'_2, ... are the quadratic residues greater than p/2 (representatives in 1,...,p-1).

[p. 3] g is a primitive root of p; δ is the coefficient in the class-number formula (3.b).

## Proofs

[p. 2] **Preliminary congruences (W.1), (W.2), (1).**
- (W.1) and (W.2) <= Wilson's theorem and p-r ≡ -r (mod p).
- (1) <= (W.2), factoring E^2-1 modulo the prime p.

[p. 2] **Theorem (2).**
- r'_1 = p-n_1, r'_2 = p-n_2, ... <= p ≡ 3 (mod 4).

(3) E = r_1 r_2 ... n_1 n_2 ... ≡ (-1)^N r_1 r_2 ... r'_1 r'_2 ... ≡ (-1)^N (mod p) if p > 3.

[p. 3]
- (3.a) (-1)^N E ≡ g^(2+4+...+(p-1)) = g^((p^2-1)/4) = (g^((p+1)/2))^((p+1)/2) ≡ 1 (mod p) <= g primitive root; p ≡ 3 (mod 4).
- [note: The factored power in (3.a) has two p+1 factors as printed; its exponent is not (p^2-1)/4. The preceding exponent (p^2-1)/4 is divisible by p-1 when p ≡ 3 (mod 4), so the conclusion ≡ 1 (mod p) does follow from that preceding expression.]
- R+N = (p-1)/2 <= partition into residues and nonresidues.
- (3.b) R-N = δ h(-p), with δ = 1 if p ≡ 7 (mod 8), δ = 3 if p ≡ 3 (mod 8), p > 3 <= class-number formula [*].
- 2N = (p-1)/2 - δ h(-p) <= R+N, (3.b).
- If p ≡ 7 (mod 8), 2N ≡ 3-h(-p) (mod 4) => N ≡ (-1-h(-p))/2 (mod 2).
- If p ≡ 3 (mod 8), 2N ≡ 1-3h(-p) (mod 4) => N ≡ (1+h(-p))/2 (mod 2).
- Both give N ≡ (1+h(-p))/2 (mod 2).
- (2) <= (1), (3) and the parity of N.

## Computations

[p. 2-3] None.

## Remarks

[p. 2-3] No open questions or suggested improvements.

## Cites

[p. 2] Wilson's theorem: (W.1), (W.2).

[p. 3] [*] L. Holzer 1959, Zahlentheorie II, pp. 91-93; H. Hasse 1950, Vorlesungen über Zahlentheorie, pp. 386-390: class-number formula (3.b).
