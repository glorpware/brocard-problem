L109 | pp 1-19 of 19 | done

# Gauss and Jacobi sums on finite fields and Z/mZ

## Results
[p. 1] Characters of finite fields (including the trivial one) are extended by 0 at 0.

- Theorem 2.2 (pp. 1-2). Gauss sums on F_q never vanish: (1) G(1_q) = -1; (2) for every nontrivial multiplicative character χ on F_q, |G(χ)| = sqrt(q).
- Corollary 2.3 (p. 2). For q an odd prime power and η the quadratic character of F_q^×, G(η)^2 = η(-1)q. Thus G(η) = ±sqrt(q) if -1 is a square in F_q, and ±i sqrt(q) otherwise.
- Theorem 2.4 (p. 3). For multiplicative characters χ_1, χ_2 on F_q, if χ_1χ_2 is nontrivial, G(χ_1)G(χ_2) = J(χ_1,χ_2)G(χ_1χ_2).
- Corollary 2.5 (p. 3). When χ_1, χ_2, χ_1χ_2 are all nontrivial, |J(χ_1,χ_2)| = sqrt(q).
- Theorem 2.6 (p. 4). Let χ be a nontrivial multiplicative character on F_q. Then (1) J(1_q,1_q) = q-2; (2) J(χ,1_q) = J(1_q,χ) = -1; (3) J(χ,bar(χ)) = -χ(-1).
- Theorem 2.8 (p. 4). For every multiplicative character χ on F_q, G(χ)G(bar(χ)) != J(χ,bar(χ))G(χ bar(χ)).
- Lemma 3.8 (p. 6). For χ mod m primitive and m' a proper factor of m, some b,c relatively prime to m satisfy b ≡ c (mod m') and χ(b) != χ(c).
- Lemma 3.10 (p. 6). If χ is a primitive Dirichlet character mod m, G_k(χ) = bar(χ)(k)G(χ) for all k in Z.
- Theorem 3.12 (p. 7). If χ is a primitive Dirichlet character mod m, |G(χ)| = sqrt(m).
- Corollary 3.14 (p. 8). For m >= 3 and η a primitive quadratic Dirichlet character mod m, G(η)^2 = η(-1)m.
- Theorem 3.15 (p. 8). If Dirichlet characters χ_1,χ_2 mod m have primitive product, G(χ_1)G(χ_2) = J(χ_1,χ_2)G(χ_1χ_2).
- Corollary 3.16 (p. 9). If χ_1,χ_2,χ_1χ_2 are all primitive Dirichlet characters mod m, |J(χ_1,χ_2)| = sqrt(m).
- Theorem 3.17 (pp. 9-10). Let χ be a primitive character mod m. Then (1) J(1_m,1_m) = m prod_(p|m)(1-2/p), over prime factors p of m; (2) J(χ,1_m) = J(1_m,χ) = µ(m); (3) J(χ,bar(χ)) = χ(-1)µ(m).
- Theorem 3.18 (p. 11). If χ mod m is primitive, G(χ)G(bar(χ)) != J(χ,bar(χ))G(χ bar(χ)). [note: as printed; m=1 is not excluded, although both sides are 1 there.]
- Theorem 4.1 (pp. 11-12). For a finite commutative ring R and additive character ψ:R -> S^1, set ψ_r(x) = ψ(rx) for r in R. (1) Every ψ_r is additive. (2) Equivalent: (i) ψ_r is trivial only when r=0; (ii) every additive character of R is ψ_r for a unique r in R.
- Theorem 4.4 (p. 12). For finite commutative rings R,R', R×R' has a self-dual additive character iff R and R' do.
- Lemma 4.14 (p. 13). For finite commutative R and any ideal I, the reduction R^× -> (R/I)^× is surjective.
- Lemma 4.15 (p. 14). If χ is primitive on R, then for every nonzero ideal I of R there are b,c in R^× with b ≡ c (mod I) and χ(b) != χ(c).
- Lemma 4.16 (p. 14). If χ is a primitive multiplicative character on R, G_r(χ) = bar(χ)(r)G(χ) for all r in R.
- Theorem 4.17 (p. 15). If χ is a primitive multiplicative character on R, |G(χ)| = sqrt(|R|).
- Theorem 4.19 (p. 15). If χ_1,χ_2 are multiplicative characters on R whose product χ_1χ_2 is primitive, G(χ_1)G(χ_2) = J(χ_1,χ_2)G(χ_1χ_2).
- Corollary 4.20 (p. 17). If χ_1,χ_2 are multiplicative characters on R with χ_1,χ_2,χ_1χ_2 all primitive, |J(χ_1,χ_2)| = sqrt(|R|).
- Theorem 4.21 (p. 17). Let χ be a primitive multiplicative character on R with self-dual additive character ψ. Viewing χ as a function on R, hat(χ)(ψ_r) = χ(-1)G(χ)bar(χ)(r) for all r in R.
- Theorem 4.22 (p. 17). Let χ_1,χ_2 be multiplicative characters on R whose product is primitive. Viewing them as functions on R, (χ_1 * χ_2)(r) = J(χ_1,χ_2)(χ_1χ_2)(r) for all r in R.

In Section 4 after Remark 4.6 the ambient finite commutative ring R is assumed to have a fixed self-dual additive character ψ. The zero ring is allowed.

## Notation
[p. 1]
- F_q: field of q elements, characteristic p, q a power of p; Tr:F_q -> F_p = Z/pZ is the trace; ζ_p = exp(2πi/p). More generally ζ_m = exp(2πi/m).
- χ: character of a unit group, extended to the full ring by 0 at nonunits, including for trivial characters 1_q,1_m,1_R. Thus χ(ab)=χ(a)χ(b). ψ: character of the additive group, ψ(a+b)=ψ(a)ψ(b). S^1: complex unit circle.
- bar(z): complex conjugate; bar(χ)(a) = bar(χ(a)), equal to χ(a)^(-1) at units and 0 at nonunits. hat(A): character group of a finite abelian group A; hat(f): Fourier transform, as defined on p. 17 below.
- η: quadratic multiplicative character (order 2); φ(m): Euler totient; µ(m): Möbius function; (a|p): Legendre symbol. (k,m): gcd. R^×: units of R.
- (1.a) Sum of a nontrivial character over its finite abelian group is 0; for the trivial character it is the group order.
- G, J, G_k, G_r, J_c, ψ_r: definitions below. All sums in a ring are over its elements unless restricted; mod m sums are over residue classes. J is symmetric by a -> 1-a.

## Proofs
[p. 1]

### 1. Introduction
[p. 1]
Multiplicative characters are characters of F_q^× or (Z/mZ)^× extended by 0 as above; additive characters act on the underlying additive groups. Standing fact (1.a).

### 2. Gauss and Jacobi sums on finite fields
[p. 1]

**Definition 2.1.** Let F_q have characteristic p. For a multiplicative character χ, G(χ) = sum_(a in F_q) χ(a)exp(2πi Tr(a)/p) = sum_(a in F_q) χ(a)ζ_p^Tr(a). Here ζ_p = exp(2πi/p) and Tr:F_q -> F_p = Z/pZ. For two multiplicative characters χ_1,χ_2 on F_q, J(χ_1,χ_2) = sum_(a in F_q) χ_1(a)χ_2(1-a) = sum_(a,b in F_q; a+b=1) χ_1(a)χ_2(b).
- G can be summed over a != 0, J over a != 0,1. Footnote 2: with the alternative convention 1_q(0)=1, χ bar(χ) != 1_q at 0 for χ != 1_q.

**Theorem 2.2.** [pp. 1-2] Statement in Results.
- (1) G(1_q) = sum_(a != 0) ζ_p^Tr(a) = sum_(a in F_q) ζ_p^Tr(a)-1 = -1 <= nontrivial additive character, (1.a). Footnote 3: under 1_q(0)=1 instead G(1_q)=0, as in [3, Prop. 8.2.1].
- (2) |G(χ)|^2 = G(χ)bar(G(χ)) = sum_(b != 0) sum_(a != 0) χ(a/b)ζ_p^Tr(a-b) <= expand (proof from [6, Lemma 6.1]).
- Replace a by ab, separate a=1: |G(χ)|^2 = q-1 + sum_(a != 0,1) χ(a)(sum_(b in F_q) ζ_p^Tr(b(a-1))-1).
- For a != 1 the inner full sum is 0 <= a-1 != 0, nontrivial additive character, (1.a).
- |G(χ)|^2 = q-1-sum_(a != 0,1)χ(a) = q-1-(sum_(a != 0)χ(a)-1) = q-1-(0-1)=q <= (1.a).

[p. 2] A quadratic character takes values ±1 on the unit group and is not identically 1. F_q^× and its character group are cyclic of order q-1: there is exactly one quadratic character for odd q, none for even q.

**Corollary 2.3.** [pp. 2-3] Statement in Results.
- Theorem 2.2(2): G(χ)bar(G(χ))=q for every nontrivial χ.

(2.1) bar(G(χ)) = sum_(a != 0) bar(χ)(a)ζ_p^(-Tr(a)) = sum_(a != 0) bar(χ)(-a)ζ_p^Tr(a) = χ(-1)sum_(a != 0) bar(χ)(a)ζ_p^Tr(a) = χ(-1)G(bar(χ)).

- (2.1) uses χ(-1)=±1=bar(χ)(-1); hence G(bar(χ))=χ(-1)bar(G(χ)).

(2.2) G(χ)G(bar(χ)) = G(χ)χ(-1)bar(G(χ)) = χ(-1)q.

- η=bar(η) => G(η)^2=η(-1)q by (2.2).
- ker η has order (q-1)/2, hence is the squares in F_q^× by cyclicity. η(-1)=1 or -1 according as -1 is or is not a square; take square roots.

**Theorem 2.4.** [p. 3] Statement in Results.
- Expand G(χ_1)G(χ_2)=sum_(a != 0) χ_1(a)sum_(b != 0)χ_2(b)ζ_p^Tr(a+b).
- Replace b by b-a in inner sum; extend b != a to all b using χ_2(0)=0.
- Split b=0 and b != 0: G(χ_1)G(χ_2)=sum_(b != 0) ζ_p^Tr(b)sum_(a != 0) χ_1(a)χ_2(b-a) + χ_2(-1)sum_(a != 0)(χ_1χ_2)(a).
- Last sum vanishes <= nontrivial χ_1χ_2, (1.a).
- (2.4.a) For b != 0, c=a/b gives sum_(a != 0)χ_1(a)χ_2(b-a)=(χ_1χ_2)(b)sum_(c != 0)χ_1(c)χ_2(1-c)=(χ_1χ_2)(b)J(χ_1,χ_2).
- Insert (2.4.a) to obtain the asserted product.

**Corollary 2.5.** [pp. 3-4] Statement in Results.
- J(χ_1,χ_2)=G(χ_1)G(χ_2)/G(χ_1χ_2) <= Theorem 2.4 and nonvanishing.
- All three Gauss sums have modulus sqrt(q) <= Theorem 2.2(2).

**Theorem 2.6.** [p. 4] Statement in Results.
- (1) J(1_q,1_q)=sum_(a != 0,1)1=q-2.
- (2) By symmetry J(χ,1_q)=J(1_q,χ)=sum_(a != 0,1)χ(a)=sum_(a != 0)χ(a)-1=-1 <= (1.a).
- (3) J(χ,bar(χ))=sum_(a != 0,1)χ(a/(1-a)).
- b=a/(1-a), inverse a=b/(1+b), bijects F_q-{0,1} with F_q-{0,-1}.
- J(χ,bar(χ))=sum_(b != 0,-1)χ(b)=sum_(b != 0)χ(b)-χ(-1)=-χ(-1) <= (1.a).
- Consequences: q=2, χ_1=χ_2=1_q is the only vanishing Jacobi sum on a finite field; |J(1_q,1_q)|=sqrt(q) only at q=4.

**Remark 2.7.** [p. 4] If 1_q(0)=1, (1) and (2) change to J(1_q,1_q)=q and J(χ,1_q)=0.

**Theorem 2.8.** [p. 4] Statement in Results.
- χ=1_q: G(χ)G(bar(χ))=G(1_q)^2=(-1)^2=1 <= Theorem 2.2(1); J(χ,bar(χ))G(χ bar(χ))=-(q-2) != 1 <= Theorem 2.6(1).
- χ != 1_q: G(χ)G(bar(χ))=χ(-1)q by (2.1) as cited in the paper [note: the displayed identity is (2.2)]; J(χ,bar(χ))G(χ bar(χ))=-χ(-1)G(1_q)=χ(-1) <= Theorems 2.2(1), 2.6(3). Unequal since q>1.

### 3. Gauss and Jacobi sums on the integers mod m
[p. 4] For m >= 1 multiplicative characters on Z/mZ are Dirichlet characters mod m.

**Definition 3.1.** [pp. 4-5] For a Dirichlet character χ mod m, G(χ)=sum_(a mod m)χ(a)exp(2πia/m)=sum_(a mod m)χ(a)ζ_m^a, where ζ_m=exp(2πi/m). For two Dirichlet characters χ_1,χ_2 mod m, J(χ_1,χ_2)=sum_(a mod m)χ_1(a)χ_2(1-a).
- Characters vanish on nonunits, so G and J can be summed over (a,m)=1. For m=p prime these agree with Definition 2.1.
- m=1: Z/1Z is the zero ring, 0=1 is a unit; its unit group is trivial. 1_1(a mod 1)=1 for every a in Z. 1_m(0)=0 for m>=2 but 1_1(0)=1.

**Example 3.2.** [p. 5] G(1_m)=sum_((a,m)=1)ζ_m^a=µ(m), hence 0 if m is not squarefree. Identity stated without proof.

**Definition 3.3.** [p. 5] χ mod m is imprimitive if some proper factor m' of m and Dirichlet character χ' mod m' satisfy χ(a mod m)=χ'(a mod m') for all a in (Z/mZ)^×; otherwise primitive.

**Example 3.4.** [p. 5] All four mod 8 characters vanish at even integers; G(χ)=sum_((a,8)=1)χ(a)exp(2πia/8)=sum_((a,8)=1)χ(a)exp(πia/4).

| χ(a) | a=1 | 3 | 5 | 7 | G(χ) |
| --- | --- | --- | --- | --- | --- |
| 1_8 | 1 | 1 | 1 | 1 | 0 |
| χ_8 | 1 | -1 | 1 | -1 | 0 |
| χ'_8 | 1 | -1 | -1 | 1 | sqrt(8) |
| χ''_8 | 1 | 1 | -1 | -1 | sqrt(8)i |

1_8,χ_8 are imprimitive (both factor mod 4); χ'_8,χ''_8 are primitive (neither factors mod 4).

**Example 3.5.** [p. 5] For prime p every nontrivial Dirichlet character mod p is primitive, 1_p is imprimitive.

**Example 3.6.** [p. 5] For m>=2, 1_m is imprimitive; 1_1 is primitive.

**Example 3.7.** [p. 6] No primitive character mod 10: reduction (Z/10Z)^× -> (Z/5Z)^× is an isomorphism, so every character mod 10 comes from mod 5. More generally no primitive Dirichlet character mod m iff m=2N for odd N (stated without proof).

**Lemma 3.8.** [p. 6] Statement in Results.
- Suppose all units b,c congruent mod m' have χ(b)=χ(c); in particular χ(b)=χ(1)=1 on the kernel K of (Z/mZ)^× -> (Z/m'Z)^×.
- Reduction is onto <= Chinese remainder theorem.
- aK -> χ(a mod m) induces a homomorphism (Z/mZ)^×/K -> S^1, hence χ' on (Z/m'Z)^× with χ'(a mod m')=χ(a mod m) whenever (a,m)=1.
- Contradicts primitivity.

**Definition 3.9.** [p. 6] For a Dirichlet character χ mod m and k in Z/mZ, G_k(χ):=sum_(a mod m)χ(a)exp(2πika/m)=sum_((a,m)=1)χ(a)ζ_m^(ka).
- G=G_1; k need not be a unit; replacing ζ_m by all mth roots of unity yields precisely these sums.

**Lemma 3.10.** [pp. 6-7] Statement in Results.
- m=1: χ=1_1, G_k=1=bar(χ)(k)G.
- m>=2, Case 1: (k,m)=1. b=ka is bijective on Z/mZ and χ(a)=bar(χ)(k)χ(b). Thus G_k(χ)=sum_(b mod m)bar(χ)(k)χ(b)ζ_m^b=bar(χ)(k)G(χ). No primitivity needed.
- Case 2: (k,m)>1, χ(k)=0. Order of ζ_m^k is m'=m/(k,m), a proper divisor m'|m, m'<m.
- Lemma 3.8 gives units b,c with b ≡ c (mod m'), χ(b)!=χ(c).
- Replace a by ab, resp. ac:

(3.1) G_k(χ)=sum_(a mod m)χ(ab)ζ_m^(kab)=χ(b)sum_(a mod m)χ(a)ζ_m^(kab).

(3.2) G_k(χ)=χ(c)sum_(a mod m)χ(a)ζ_m^(kac).

- ζ_m^(kb)=ζ_m^(kc) <= order m' and b ≡ c (mod m').

(3.3) sum_(a mod m)χ(a)ζ_m^(kab)=sum_(a mod m)χ(a)ζ_m^(kac).

- χ(b)!=χ(c) => common sum in (3.3) is 0 by (3.1),(3.2), hence G_k(χ)=0.

**Example 3.11.** [p. 7] For imprimitive χ_8 of Example 3.4, G_2(χ_8)=4i, whereas bar(χ_8)(2)G(χ_8)=0; the identity fails.

**Theorem 3.12.** [p. 7] Statement in Results.
- m=1 immediate. For m>=2 expand |G(χ)|^2 = sum_((b,m)=1) sum_(a mod m) χ(a)bar(χ)(b)ζ_m^(a-b).
- a -> ab and χ(b)bar(χ)(b)=1 => |G(χ)|^2=sum_((b,m)=1)sum_(a mod m)χ(a)ζ_m^(ab)ζ_m^(-b)=sum_((b,m)=1)G_b(χ)ζ_m^(-b).
- For (b,m)>1, G_b(χ)=0 <= Lemma 3.10, so include all b.
- |G(χ)|^2=sum_(a mod m)χ(a)sum_(b mod m)ζ_m^(b(a-1)).
- Inner sum 0 unless a ≡ 1 (mod m) (ζ_m of order m), then m <= (1.a). Thus |G(χ)|^2=χ(1)m=m.

**Remark 3.13.** [p. 7] For imprimitive χ mod m, G(χ) may be 0 (Example 3.4) or nonzero, but always |G(χ)|<sqrt(m). Thus χ primitive iff |G(χ)|=sqrt(m). Inequality for imprimitive χ stated without proof.

[p. 8] A quadratic Dirichlet character is ±1-valued on units, not identically 1. Character group has order φ(m), even for m>=3, so such characters exist for m>=3 but need not be primitive; there may be several (mod 8: three, two primitive and one imprimitive).

**Corollary 3.14.** [p. 8] Statement in Results.
- Same proof as Corollary 2.3 with Theorem 3.12 replacing Theorem 2.2(2).
- η(-1)=±1, but η(-1)=1 does not force -1 to be a square mod m: χ'_8(-1)=1 in Example 3.4 and -1 is not a square mod 8.

**Theorem 3.15.** [pp. 8-9] Statement in Results.
- m=1 both sides 1; take m>=2. No primitivity of either factor separately required; [2, p. 49] states this version without proof.
- (3.15.a) J_c(χ_1,χ_2):=sum_(a mod m)χ_1(a)χ_2(c-a)=sum_(a,b mod m; a+b=c)χ_1(a)χ_2(b)=sum_(a,b in (Z/mZ)^×; a+b=c)χ_1(a)χ_2(b), c in Z/mZ. J=J_1.
- Expand and group by a+b=c: G(χ_1)G(χ_2)=sum_(a,b mod m)χ_1(a)χ_2(b)ζ_m^(a+b)=sum_(c mod m)J_c(χ_1,χ_2)ζ_m^c.
- For (c,m)=1, changes a -> ac,b -> bc give J_c=(χ_1χ_2)(c)J, so sum_((c,m)=1)J_c ζ_m^c=JG(χ_1χ_2).
- Need sum_((c,m)>1)J_c ζ_m^c=0; show each J_c=0. Use unrestricted a,b as in (3.15.a), since nonunit terms vanish.
- Case 1: c=0. J_0=sum_(a mod m)χ_1(a)χ_2(-a)=χ_2(-1)sum_((a,m)=1)(χ_1χ_2)(a)=0 <= primitive product nontrivial for m>=2, (1.a).
- Case 2: c != 0 mod m, (c,m)>1. Then 1<(c,m)<m. Set m'=m/(c,m)<m.
- Lemma 3.8 for χ_1χ_2 yields units u,v with u ≡ v (mod m'), (χ_1χ_2)(u)!=(χ_1χ_2)(v).
- cm'=(c/(c,m))m => cu ≡ cv (mod m).
- Change a -> au,b -> bu in J_cu, and similarly for v:

(3.4) J_cu(χ_1,χ_2)=sum_(a,b mod m; au+bu=cu)χ_1(au)χ_2(bu)=(χ_1χ_2)(u)J_c(χ_1,χ_2).

(3.5) J_cv(χ_1,χ_2)=(χ_1χ_2)(v)J_c(χ_1,χ_2).

- Equal left sides and unequal coefficients imply J_c=0.

**Corollary 3.16.** [p. 9] Statement in Results.
- J(χ_1,χ_2)=G(χ_1)G(χ_2)/G(χ_1χ_2) <= Theorems 3.15,3.12; each modulus sqrt(m) by 3.12.

**Theorem 3.17.** [pp. 9-11] Statement in Results.
- m=1: all identities 1=1, with empty product over primes equal to 1.
- m>=2: m=prod_(i=1..r) p_i^e_i, distinct primes, e_i>=1. Chinese remainder theorem (CRT) gives Z/mZ ≅ prod_i Z/p_i^e_i Z.
- (1) J(1_m,1_m)=|{a mod m: a,a-1 units}| <= definition.
- CRT factors this count into counts for p_i^e_i. Nonunits mod p_i^e_i reduce to 0 mod p_i, so exclude a_i ≡ 0 or 1 mod p_i: count p_i^e_i-2p_i^(e_i-1)=p_i^e_i(1-2/p_i).
- Multiply over i => m prod_(p|m)(1-2/p).
- (2) By symmetry compute J(χ,1_m)=sum_(a,a-1 units)χ(a). CRT decomposes χ into product of χ_i on (Z/p_i^e_i Z)^×, so J(χ,1_m)=prod_i sum_(a_i,a_i-1 units mod p_i^e_i)χ_i(a_i).
- (3.17.a) The ith sum = sum_(a_i unit)χ_i(a_i) - sum_(a_i ≡ 1 mod p_i)χ_i(a_i). Excluded residues are 0 and 1 mod p_i; those ≡0 contribute 0.
- χ primitive implies every χ_i primitive (paper asks reader why), hence nontrivial; first sum in (3.17.a) is 0.
- e_i=1: second sum χ_i(1)=1. e_i>=2: χ_i is nontrivial on the subgroup of classes a_i ≡ 1 mod p_i, otherwise lifts from mod p_i, contrary to primitivity; second sum is 0 <= (1.a).
- (3.17.b) Factor = -1 if e_i=1 and 0 if e_i>=2; product = (-1)^r when all e_i=1, else 0, i.e. µ(m).
- (3) CRT: J(χ,bar(χ))=prod_i J(χ_i,bar(χ_i)), each χ_i primitive. Suffices J(χ_i,bar(χ_i))=χ_i(-1)µ(p_i^e_i).
- e_i=1: J=-χ_i(-1) by Theorem 2.6(3) on F_(p_i).
- e_i>=2: J(χ_i,bar(χ_i))=sum_((a,p_i)=1; a mod p_i^e_i)χ_i(a)bar(χ_i)(1-a)=sum_(a unit; a not ≡1 mod p_i)χ_i(a/(1-a)).
- As in Theorem 2.6(3), a -> b=a/(1-a) bijects units a not ≡1 mod p_i with units b not ≡-1 mod p_i.
- J=sum_(b unit; b not ≡-1 mod p_i)χ_i(b)=χ_i(-1)sum_(b unit; b not ≡1 mod p_i)χ_i(b)=χ_i(-1)sum_(b unit)χ_i(b)-χ_i(-1)sum_(b ≡1 mod p_i)χ_i(b)=0 <= same two sums as (3.17.a) for e_i>=2.
- Multiply prime-power identities to give (3).

**Theorem 3.18.** [p. 11] Statement in Results.
- bar(G(χ))=sum_(a mod m)bar(χ)(a)ζ_m^(-a)=sum_(a mod m)bar(χ)(-a)ζ_m^a=χ(-1)G(bar(χ)), since χ(-1)=±1=bar(χ)(-1).
- Hence G(bar(χ))=χ(-1)bar(G(χ)).

(3.6) G(χ)G(bar(χ))=G(χ)χ(-1)bar(G(χ))=χ(-1)|G(χ)|^2=χ(-1)m.

- J(χ,bar(χ))G(χ bar(χ))=χ(-1)µ(m)G(1_m)=χ(-1)µ(m)^2=χ(-1)|µ(m)| <= Example 3.2 and Theorem 3.17(3).
- RHS 0 or ±1, hence not χ(-1)m as claimed. [note: conclusion needs m>1; for m=1 Example 3.6 gives primitive 1_1 and Theorem 3.17 and Definition 3.1 give both sides 1. Statement and argument retained as printed.]

### 4. Gauss and Jacobi sums on finite commutative rings
[p. 11] This section partly based on [5, Sect. 5].

**Theorem 4.1.** [pp. 11-12] Statement in Results.
- (1) ψ_r is additive directly from ψ(r(x+y))=ψ(rx)ψ(ry).
- (2) ψ_r ψ_s=ψ_(r+s) so r -> ψ_r is a group homomorphism R -> hat(R).
- (i) means injective, (ii) means bijective; |hat(R)|=|R|, finite => equivalent.
- Definition (unnumbered): ψ self-dual iff R -> hat(R), r -> ψ_r is an isomorphism, equivalently (i) or (ii). Lamprecht [4, p. 154] calls such ψ echt.

**Example 4.2.** [p. 12] R=F_q of characteristic p; ψ(a)=exp(2πi Tr(a)/p) is self-dual.
- ψ_r trivial => Tr(ra)=0 for all a => Tr(rF_q)=0.
- If r!=0 then rF_q=F_q and Tr(F_q)={0}, impossible since trace onto F_p. Thus r=0, apply Theorem 4.1.

**Example 4.3.** [p. 12] R=Z/mZ, m>=2, ψ(a)=exp(2πia/m) self-dual.
- ψ_r trivial => 1=ψ_r(1)=exp(2πir/m) => r=0 mod m; Theorem 4.1.

**Theorem 4.4.** [p. 12] Statement in Results.
- If ψ,ψ' self-dual on R,R', ϕ(x,x')=ψ(x)ψ'(x') additive on R×R'.
- Suppose ϕ_(r,r') trivial: ψ(rx)ψ(r'x')=1 for all x,x' as printed. Set x'=0: paper writes ψ(rx)=0 for all x, hence r=0 by self-duality; similarly r'=0, so ϕ self-dual. [note: missing prime on second ψ and 0 in place of 1 in source.]
- Conversely self-dual ϕ on R×R' factors by the character product property: ϕ(x,x')=ψ(x)ψ(x') as printed, with ψ and ψ' on respective rings.
- If ψ(rx)=0 for all x (as printed), then ϕ_(r,0)(x,x')=ψ(rx)ψ'(0)=1 for all x,x', so (r,0)=(0,0) => ψ self-dual. Similarly ψ'. [note: missing prime and value 0 instead of 1 also occur in converse.]

**Remark 4.5.** [p. 12] Every finite commutative ring is a direct product of local rings, so R admits a self-dual additive character iff its local factors do, by Theorem 4.4.

**Remark 4.6.** [pp. 12-13] R=F_p[u,v]/(u,v)^2={a+bu+cv: a,b,c in F_p, u^2=uv=v^2=0} has no self-dual additive character.
- For any additive ψ:R -> S^1, values are pth roots, ψ(ax)=ψ(x)^a for a in F_p,x in R.
- With r=Bu+Cv, ψ_r(a+bu+cv)=ψ((Bu+Cv)(a+bu+cv))=ψ(a(Bu+Cv))=(ψ(u)^B ψ(v)^C)^a.
- Seek B,C in F_p not both 0, ψ(u)^B ψ(v)^C=1.
- If ψ(u)=1 choose B=1,C=0 (r=u).
- Otherwise ψ(u) has order p, ψ(v)=ψ(u)^k for k in F_p. Choose B=-k,C=1 (r=-ku+v).
- Nonzero r and trivial ψ_r in either case contradict self-duality.

[p. 13] Henceforth R finite commutative with a fixed self-dual ψ; all multiplicative characters, including the trivial one, extended by 0 at nonunits.

**Definition 4.7.** [p. 13] For a multiplicative character χ on R, G(χ)=sum_(a in R)χ(a)ψ(a); for two multiplicative characters χ_1,χ_2 on R, J(χ_1,χ_2)=sum_(a in R)χ_1(a)χ_2(1-a).
- G implicitly depends on ψ. Both sums can be restricted to a in R^×.

**Definition 4.8.** [p. 13] χ on R is imprimitive if some nonzero ideal I of R satisfies: whenever a,b in R^× and a ≡ b (mod I), χ(a)=χ(b). Otherwise χ is primitive.

**Example 4.9.** [p. 13] For R!=0, 1_R imprimitive using I=R, so primitive characters are nontrivial.

**Example 4.10.** [p. 13] On the zero ring the trivial multiplicative character is primitive.

**Example 4.11.** [p. 13] For R=F_q the sole nonzero ideal is R, so imprimitive means trivial; primitive means nontrivial.

**Example 4.12.** [p. 13] For R=Z/mZ, m>=1, ideals m'Z/mZ with m'|m; primitive multiplicative character equivalent to primitive Dirichlet character mod m.

**Definition 4.13.** [p. 13] For multiplicative χ on R and r in R, G_r(χ)=sum_(a in R)χ(a)ψ_r(a)=sum_(a in R)χ(a)ψ(ra)=sum_(a in R^×)χ(a)ψ(ra).
- As ψ_r exhaust the additive characters, these are all Gauss sums with ψ replaced by another additive character.

**Lemma 4.14.** [pp. 13-14] Statement in Results.
- R=0 immediate; otherwise R ≅ R_1×...×R_k for local rings R_j. Every ideal corresponds to I_1×...×I_k; suffices surjectivity R_j^× -> (R_j/I_j)^× for each j.
- I_j=R_j immediate; else I_j subset M_j (unique maximal ideal).
- For a in (R_j/I_j)^×, ab ≡ 1 (mod I_j) for some b in R_j. Then ab in 1+I_j, disjoint from M_j; all nonunits in M_j => 1+I_j subset R_j^×.
- ab a unit => a a unit, giving lift.
- Footnote 6: in special case R=Z/p^n Z, prime p and n>=2, reduction of units mod p^n to units mod p^(n') is onto for 1<=n'<n, since a unit has p not dividing a.

**Lemma 4.15.** [p. 14] Statement in Results.
- Suppose for some nonzero I, congruent units have equal χ. Then χ(b)=χ(1)=1 on the kernel K of R^× -> (R/I)^×, onto by Lemma 4.14.
- χ factors through R^×/K via aK -> χ(a), giving χ' on (R/I)^× with χ'(a mod I)=χ(a) for every a in R^×.
- Contradicts primitivity (same argument as Lemma 3.8).

**Lemma 4.16.** [pp. 14-15] Statement in Results.
- R=0 both sides 1; take R!=0.
- Case 1: r in R^×: bijection a -> ra and χ(a)=bar(χ)(r)χ(ra), exactly Lemma 3.10 Case 1.
- Case 2: r not in R^×. If r=0 then G_0(χ)=sum_(a in R^×)χ(a)=0 <= primitive nontrivial by Example 4.9. Now r!=0.
- Multiplication f:R -> R, x -> rx not surjective (r nonunit), so not injective. Some s!=0 satisfies rs=0. I=Rs!=0, rI={0}.
- Lemma 4.15 supplies b,c in R^×, b ≡ c (mod I), χ(b)!=χ(c).
- Substitute a -> ab, resp. ac:

(4.1) G_r(χ)=sum_(a in R)χ(ab)ψ(rab)=χ(b)sum_(a in R)χ(a)ψ(rab).

(4.2) G_r(χ)=χ(c)sum_(a in R)χ(a)ψ(rac).

- rI={0} => rb=rc => ψ(rab)=ψ(rac) for every a.

(4.3) sum_(a in R)χ(a)ψ(rab)=sum_(a in R)χ(a)ψ(rac).

- (4.1),(4.2),(4.3), unequal χ(b),χ(c) => common sum 0 and G_r=0.

**Theorem 4.17.** [p. 15] Statement in Results.
- R=0: χ=1_R is 1 on R, G(χ)=1. Now R!=0.
- |G(χ)|^2=sum_(a,b in R)χ(a)bar(χ)(b)ψ(a)ψ(-b)=sum_(b in R^×)sum_(a in R)χ(a/b)ψ(a)ψ(-b).
- Substitute a -> ab: |G(χ)|^2=sum_(b in R^×)sum_(a in R)χ(a)ψ(ab)ψ(-b)=sum_(b in R^×)G_b(χ)ψ(-b).
- Lemma 4.16 gives G_b=0 for nonunit b, hence extend to sum_(b in R)G_b(χ)ψ(-b).
- Expand as sum_(b in R)sum_(a mod m)χ(a)ψ(ab)ψ(-b)=sum_(a in R)χ(a)sum_(b in R)ψ((a-1)b). [note: source prints a mod m in intermediate sum, despite arbitrary R.]
- a!=1 => b -> ψ((a-1)b) nontrivial by self-duality, so inner sum 0; a=1 => |R| by (1.a).
- |G(χ)|^2=χ(1)|R|=|R|.

**Remark 4.18.** [p. 15] bar(G(χ))=sum_(a in R)bar(χ)(a)ψ(-a)=χ(-1)G(bar(χ)), so G(χ)bar(G(χ))=|R| for primitive χ iff G(χ)G(bar(χ))=χ(-1)|R| (special cases (2.2),(3.6)). For a primitive quadratic character η of R^×, G(η)^2=η(-1)|R|.

**Theorem 4.19.** [pp. 15-17] Statement in Results.
- R=0: both sides 1. R!=0: expand G(χ_1)G(χ_2)=sum_(a,b in R)χ_1(a)χ_2(b)ψ(a+b).
- (4.19.a) For c in R, J_c(χ_1,χ_2):=sum_(a in R)χ_1(a)χ_2(c-a)=sum_(a,b in R; a+b=c)χ_1(a)χ_2(b)=sum_(a,b in R^×; a+b=c)χ_1(a)χ_2(b).
- (4.19.b) G(χ_1)G(χ_2)=sum_(c in R)J_c(χ_1,χ_2)ψ(c) <= group by a+b=c.
- For c in R^×, a -> ac,b -> bc yields J_c=(χ_1χ_2)(c)J.
- Source writes sum_(c in R^×)J_c ζ_m^c=J sum_(c in R^×)(χ_1χ_2)(c)ψ(c)=JG(χ_1χ_2). [note: ζ_m^c instead of ψ(c) on first sum as printed, although R arbitrary.]
- Suffices J_c=0 when c not in R^×. Use unrestricted sum in (4.19.a).
- Case 1: c=0. J_0=sum_(a in R)χ_1(a)χ_2(-a)=χ_2(-1)sum_(a in R^×)(χ_1χ_2)(a)=0 <= primitive product nontrivial (Example 4.9), (1.a).
- Case 2: c!=0, c not in R^×. Nonzero ideal I with cI={0} exists as in Lemma 4.16 Case 2.
- Lemma 4.15 gives units u,v with u ≡ v (mod I), (χ_1χ_2)(u)!=(χ_1χ_2)(v). cI={0} => cu=cv.
- In J_cu substitute a -> au,b -> bu; likewise with v:

(4.4) J_cu(χ_1,χ_2)=sum_(a,b in R; au+bu=cu)χ_1(au)χ_2(bu)=(χ_1χ_2)(u)J_c(χ_1,χ_2).

(4.5) J_cv(χ_1,χ_2)=(χ_1χ_2)(v)J_c(χ_1,χ_2).

- cu=cv and unequal coefficients imply J_c=0 by (4.4),(4.5).

**Corollary 4.20.** [p. 17] Statement in Results.
- J(χ_1,χ_2)=G(χ_1)G(χ_2)/G(χ_1χ_2) <= Theorem 4.19; each modulus sqrt(|R|) by Theorem 4.17.

[p. 17] Fourier analysis. Let A finite abelian, written additively, with character group hat(A). For f:A -> C, Fourier transform hat(f):hat(A) -> C; for f_1,f_2:A -> C, convolution f_1*f_2:A -> C:

(4.21.a) hat(f)(χ)=sum_(a in A) f(a)bar(χ)(a).

(4.22.a) (f_1*f_2)(x)=sum_(a in A)f_1(a)f_2(x-a).

**Theorem 4.21.** [p. 17] Statement in Results.
- hat(χ)(ψ_r)=sum_(a in R)χ(a)bar(ψ_r)(a)=sum_(a in R)χ(a)ψ(-ra)=χ(-1)sum_(a in R)χ(a)ψ(ra)=χ(-1)G_r(χ).
- G_r(χ)=G(χ)bar(χ)(r) for all r by Lemma 4.16.

**Theorem 4.22.** [p. 17] Statement in Results.
- (χ_1*χ_2)(r)=sum_(a in R)χ_1(a)χ_2(r-a)=J_r(χ_1,χ_2) <= (4.22.a),(4.19.a).
- For units r, J_r=J(χ_1,χ_2)(χ_1χ_2)(r); for nonunits, J_r=0 by primitivity of product; both proved in Theorem 4.19.
- (χ_1χ_2)(r)=0 on nonunits, so formula holds for all r.

### Appendix A. Analogies with Integrals
[p. 17]
- Γ(s)=int_0^inf x^(s-1)e^(-x) dx=int_0^inf x^s e^(-x) dx/x; B(s,t)=int_0^1 x^(s-1)(1-x)^(t-1) dx for real s,t>0.
- p. 18 says the integrals make sense for complex s,t with positive imaginary parts. [note: printed imaginary, not real.]
- Standard analytic identities (stated, not proved):

(A.1) Γ(s)Γ(1-s)=π/sin(πs), 0<s<1.

(A.2) Γ(2s)=(2^(2s-1)/sqrt(π))Γ(s)Γ(s+1/2).

(A.3) Γ(ns)=(n^(ns-1/2)/(2π)^((n-1)/2))Γ(s)Γ(s+1/n)Γ(s+2/n)...Γ(s+(n-1)/n), n in Z_+.

- (A.2) is n=2 of (A.3). Footnote 7: extending Γ(s) to real line or complex plane via integration by parts extends reflection formula outside (0,1).
- Analogy: multiplicative χ(ab)=χ(a)χ(b) with (xy)^(s-1)=x^(s-1)y^(s-1) (or x^s); additive ψ(a+b)=ψ(a)ψ(b) with e^(-(x+y))=e^(-x)e^(-y); J summand χ_1(a)χ_2(1-a) with beta integrand. For primitive χ_1χ_2, J=G(χ_1)G(χ_2)/G(χ_1χ_2) resembles B(s,t)=Γ(s)Γ(t)/Γ(s+t).
- Reflection analogue: G(χ)G(bar(χ))=χ(-1)|R| for primitive χ (Remark 4.18). At s=1/2, Γ(1/2)^2=π by (A.1), and Γ(1/2)>0:

(A.4) Γ(1/2)=sqrt(π).

- Multiplicative x -> sqrt(x) squares to x -> x; analogue η quadratic (η^2=1_R, η!=1_R). Primitive η => G(η)^2=η(-1)|R| (Remark 4.18), hence G(η)=±sqrt(η(-1)|R|). Sign can change with choice of self-dual ψ.
- For R=F_p, p odd prime, η(a)=(a|p), η(-1)=(-1|p)=(-1)^((p-1)/2), ψ(a)=exp(2πia/p). Thus G(η)=sum_(a mod p)(a|p)exp(2πia/p) is ±sqrt(p) for p ≡1 (mod 4), ±i sqrt(p) for p ≡3 (mod 4). Gauss's sign evaluation (stated, not proved):
- (A.4.a) sum_(a mod p)(a|p)exp(2πia/p) = sqrt(p) for p ≡1 (mod 4), i sqrt(p) for p ≡3 (mod 4).
- [p. 19] For q=p^f odd prime power, η(a)=(N_(F_q/F_p)(a)|p). With ψ(a)=exp(2πi Tr_(F_q/F_p)(a)/p), apply Hasse–Davenport lifting [3, Theorem 1, p. 162]:
- (A.4.b) -G(η)=-sum_(a in F_q)(N_(F_q/F_p)(a)|p)exp(2πi Tr_(F_q/F_p)(a)/p)=(-sum_(a mod p)(a|p)exp(2πia/p))^f; by (A.4.a), this equals (-1)^f sqrt(q) if p ≡1 (mod 4), (-1)^f i^f sqrt(q) if p ≡3 (mod 4).
- Duplication analogue for q odd prime power, η its unique quadratic character, χ nontrivial multiplicative on F_q:

(A.5) G(χ^2)=(χ(2)^2/G(η))G(χ)G(χη).

- G(η) plays the role of sqrt(π) in (A.2). Footnote 8: χ=η => χη=η^2 and both sides of (A.5) equal G(1_q), since η(4)=1.
- Multiplication analogue: if n|(q-1), there is a character λ of order n; all characters of order dividing n are λ^j, j=0,...,n-1. Generalizing (A.5) to G(χ^n):

(A.6) G(χ^n)=(χ(n)^n/prod_(j=1..n-1)G(λ^j)) prod_(j=0..n-1)G(χλ^j).

- Hasse–Davenport product relation [1, Sect. 11.3]; proof uses Stickelberger's congruence for Gauss sums over finite fields (not proved here). Including j=0 in denominator requires multiplying RHS by -1 since G(1_q)=-1. Footnote 9: when χ=λ both sides are G(1_q).

## Computations
[p. 5] Example 3.4: exact four Gauss sums modulo 8, computed by the four-term formula and table above. No timings stated.
[p. 7] Example 3.11: G_2(χ_8)=4i by finite sum (right side of Lemma 3.10 vanishes for this imprimitive character).
[p. 18] Gauss conjectured the positive sign in both prime congruence classes of (A.4.a) from numerical data; paper gives no range, algorithm or computational time (four years refers to obtaining a proof, not a run).

## Remarks
[p. 19] Author knows no generalization of (A.5) to other finite commutative rings, which may have multiple (primitive) quadratic characters. Likewise no known generalization to the author of (A.6) to other finite commutative rings; even composite-modulus Z/mZ appears tricky because G(1_m)=µ(m), often zero.

## Cites
[p. 2] [6] Washington 1996, Lemma 6.1: proof method for Theorem 2.2(2).
[p. 2] [3] Ireland and Rosen 1990, Prop. 8.2.1: alternate convention G(1_q)=0; p. 19, Theorem 1 p. 162: Hasse–Davenport lifting.
[p. 8] [2] Iwaniec and Kowalski 2004, p. 49: Theorem 3.15 without separate primitivity of a factor (statement without proof).
[p. 11] [5] Nica 2021, Sect. 5: part of Section 4.
[p. 12] [4] Lamprecht 1953, p. 154: self-dual additive character terminology.
[p. 19] [1] Berndt, Evans and Williams 1998, Sect. 11.3: Hasse–Davenport product relation (A.6).
