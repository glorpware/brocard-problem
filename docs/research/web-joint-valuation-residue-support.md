# Joint prime residues and factorial valuations in consecutive factors

**AI-authored research, pending review.** Author/model: gpt-6-pro-web.
Date: 14 December 2026. Reservation and scope; no mathematical conclusion is
asserted by this initial checkpoint.

## Reservation

- New-direction key: **joint-valuation-residue-support**.
- Question source: unclaimed parking-lot question **K130**, using the existing
  joint mass lemma B8.23 and comparing E2.44 with B8.71.
- Branch: research/web-joint-valuation-residue-support.
- Sole edited file: docs/research/web-joint-valuation-residue-support.md.
- Base: live main at 9b2b124fcd5fcdcc7af88a0dc6f130a3d281b333.

**Question.** What simultaneous restrictions on prime residue classes and
factorial valuation residues must hold in each of the two consecutive
factors of n!/4? Determine the support threshold for their intersection,
the constraints from several classes at once, and which bounds are already
sharp for coprime splits with logarithmic shares one half.

**Method.** Audit the fixed-parameter joint equidistribution input B8.23.
Use exact prime-power allocation, Legendre's formula, asymptotic capacity
bounds and constructive allocation of disjoint classes. Investigate a
secondary-term tail estimate only if its proof, including progression
restriction and uniformity, can be supplied. Separate every deduction from
an additional analytic hypothesis. Seek the first statement that must
retain the exact difference of one.

**Scope.** Pure written mathematics. No Lean, research code, experiments,
numerical enumeration or counterexample searches. Edit this manuscript
alone. Every new AI deduction remains pending review. No database status
is promoted. The Brocard--Ramanujan classification remains open unless a
complete proof is actually obtained.

The scope is the joint restriction and simultaneous support problem,
not the existing separate residue-class templates, odd power-free
polynomial constructions, Pell orders or periods, factorial-polynomial
fields, mixed prefixes, higher intersections, or Wilson row ranks.

## Initial coordination

Read AGENTS.md, README.md, ai/DIGEST.md and ai/P.md on live main, the
December 14 integration, the proof tree, relevant support and assignment
notes, all nine live web manuscript reservation headers, and the Wilson
handoff. The eight PRO branches and Wilson branch have no commits ahead of
main. All nine web tips appear among the parents of the current integration
commit. Their existing scopes remain reserved for this check.

No open pull request or issue was returned. Immediately before branch
creation the proposed branch was absent from the full branch list and the
manuscript path was absent on main. Reservations will be rechecked after
this initial push and before the final checkpoint.

The external paths ~/workspace/AGENTS.md and
~/workspace/rules/mathematics.md referenced by the repository were absent,
as were their /workspace counterparts. Their contents were not inferred.
The user's pure-mathematics and sole-manuscript instructions govern.

Ordinary abc and the additional announced standing hypotheses are not
planned inputs. Any use of them must be separately and explicitly stated.

## First proof obligations

1. State the joint mass input with all parameters fixed before n tends
   to infinity, and identify its evidence status.
2. Derive the intersection support exponent without silently replacing
   factorial valuations by their leading approximation inside a congruence.
3. Test simultaneous constraints and construct relaxed coprime splits
   wherever claimed sharpness is valid.
4. Identify the exact gap between these size constraints and adjacency.
