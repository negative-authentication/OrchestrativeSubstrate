# NAEAP-001 — Final Form (with external locks)

**Status:** scoped 001A NON-VACUOUS under both locks; 001B/001C PENDING typed warrant model.
**Provenance:** Thread A (source-relative authorization, `gpt-a-round-2-cross-critique.md`), Thread B (001A/B/C split + adversarial table F01–F08, `gpt-b-response.md`), gem-4 ruling (typing of certificate + three-state semantics, `gem-4-round-3-adjudication.md`), Grok round-3 lock specification (`responses/grok-1-round-3-verdict.md`, Q1).

## Invariant (scoped 001A)

For a pure projection C that introduces neither new world evidence nor new derivations:

$$J(C(A),\Gamma) \subseteq J(A,\Gamma)$$

where J(·, Γ) is the set of claims justified under pre-declared acceptance criteria Γ.

## The two external locks (fixed in advance, outside the claim tuple)

### Lock (a) — Closed evidence signature

Each evidence record D is registered with a content-addressed signature:

$$S(D) = H(D_{\text{norm}} \,\|\, \text{declared dependency list} \,\|\, \text{weights})$$

(H = SHA-256 over the normalized record). The invariant requires **S(C(D)) = S(D)**: the transformation is forbidden to alter, re-weight, or prune the signed evidence.

- *Closes Grok's path (i), exemption re-labeling:* there is no exemption class. A derivation carrying its own certificate is not a silent pass-through of 001A — it is a **new registration event** with its own signature, separately auditable. Amplification can no longer hide as "certificate introduction."
- *Closes path (iii), dependency-packing into the tuple:* claims are typed q = (p, δ) only. Evidence dependencies E and scope Γ live in the **signature and the pre-declared scale**, not in claim identity — so set-inclusion is a constraint on the projection, not true by construction.

### Lock (b) — Pre-declared warrant scale

The warrant scale is a fixed, versioned mapping declared **before** any projection:

$$W: \text{claim class} \times \text{evidence class} \to \text{partial order}$$

Γ may only *select thresholds within* the pre-declared scale; it may never re-parameterize the scale itself.

- *Closes path (ii), post-hoc Γ tightening:* a previously sub-threshold claim cannot be made to satisfy the ordered relation by redefining acceptance criteria after the fact. Scale changes require a new version, visible in the audit trail.
- *Typing per gem-4:* W is a partial order. Non-ordered pairs → verdict **INCONCLUSIVE**, never silently "amplification passed" or "failed" (three-state semantics merged with CTX-DISC-001 fixture).

## Verdict semantics under the locks

| Observation | Verdict |
|---|---|
| S(C(D)) = S(D) and J(C(A),Γ) ⊆ J(A,Γ) | PASS |
| S(C(D)) ≠ S(D) | **SIGNATURE_VIOLATION** — projection event flagged, not adjudicated |
| S unchanged, set-inclusion holds | PASS |
| S unchanged, set-inclusion violated | **AMPLIFICATION** — genuine counterexample to 001A |
| W incomparable for some q | INCONCLUSIVE (neither direction) |

## Explicitly out of scope (retained open)

- **001B** (warrant non-amplification W(q\|C(D)) ⪯ W(q\|D)): remains PENDING a typed warrant model; the unrestricted form is REJECTED per Grok round-2 (ill-typed partial order, noise-model counterexample). Only revisitable if Lock (b)'s scale is given a concrete typed semantics.
- **001C** (qualification + domain preservation): PENDING its own acceptance test.
- Observer accessibility A_obs is legitimately increased by compression and is **not** governed by 001A (Thread A's separation, adopted).

## Acceptance record

- Grok round-3: "Under those two locks the scoped 001A (pure claim-set non-amplification) becomes non-vacuous; without them it remains stipulative." → both locks adopted verbatim.
- Thread B adversarial table F01–F08: no counterexample to scoped 001A found.
- Thread A counterexample (lossy summary raising Pr(q\|s)) is covered: it alters the signed evidence (deletes counterevidence) → SIGNATURE_VIOLATION, outside 001A's domain.
