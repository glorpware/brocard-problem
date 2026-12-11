# E7 pure cubic continuation — exact evidence and handoff

Date: 2026-12-11. This is a continuation on the single previously
authorized E7 branch. The reservation commit is 08bab86e07d3d0e9becaeba79fc7b3e46a314794.
Main was 1b9187c444631a7887f18b80a284ffe490832830 throughout the
initial and registration refreshes. The complementary E3.20–E3.24
branch remains separate. No additional branch or merge is requested.

Proof note: branches/E7-pure-cubic-sclass.md. It establishes written
candidate deductions for sextic irreducibility, exact relative
discriminant and S-class parity, full projective 3-division field
and GL2(F3) image, the finite generator certificate, and a genuine
false positive at n=9. No independent proof review tool was available
in this continuation. No external human or AI referee pass is claimed.

## Exact replay

From repository root, using only Python standard library:

    python3 scripts/geometry/cubic_sclass_producer.py > /tmp/E7-cubic-sclass.json
    cmp /tmp/E7-cubic-sclass.json docs/data/E7-cubic-sclass.json
    python3 scripts/geometry/cubic_sclass_verify.py /tmp/E7-cubic-sclass.json > /tmp/E7-cubic-sclass-verification.json
    cmp /tmp/E7-cubic-sclass-verification.json docs/data/E7-cubic-sclass-verification.json

Executed producer and verifier in the current container. Complete outputs
are reproduced as committed artifacts. Expected SHA-256:

| File | SHA-256 |
| --- | --- |
| cubic_sclass_producer.py | ae8b9d26ee3c27cc2cacb100fc468c84abb4181281d4893f5a5d00b0a73fdb26 |
| cubic_sclass_verify.py | 4693e6ced6d21f461f47ea89428a3801a5566046946b2bf006bf18acf0983c19 |
| E7-cubic-sclass.json | 5c1816fc35b035aa2990dcd7727f62133d8402bbfaea909aa8886ecd4e5bb6e9 |
| E7-cubic-sclass-verification.json | 262a9916f8ebc0f3af9953d1fbdb97ef6510ee917af2d1bd91978a0fb38eb766 |

The replay independently reconstructs all prime ideal labels, norms,
prime-ideal residue memberships and rank from the submitted rows.
It does not independently discover those rows. This is a finite
certificate replay, not an independently reviewed class number theorem.
The verifier checked the arithmetic of the explicit n=9 positive
control; the local class-field argument is a written deduction.
The earlier raw scan without the positive witness was inconclusive
at n=9. The witness proves the deficiency is real, rather than a
search failure, subject to the written proof.

Symbolic exact arithmetic in SymPy also checked
R(W)=(W-4H/9)^3+F^2/27 after substituting the Frey coefficients, and
(F+4)^3-27F^2=(F+1)(F-8)^2. No general computer algebra or Lean
verification of the field arguments is claimed.

The current container has no Lean/Lake, PARI/GP, or Sage executable.
No expensive class group software or paid compute was used.
No project-wide build, test suite, or axiom audit is claimed.
The standalone Lean file is explicitly an uncompiled draft. The
external workspace rules were unavailable; repository AGENTS.md
and the actual claim/index source were consulted. Publication uses
the authenticated GitHub connector, not direct git transport.
