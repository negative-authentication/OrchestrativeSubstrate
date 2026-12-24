# OPEN-02: Q02 Independence → (basis_set, regime_scope, horizon) Tuple

## Motivation
gem-4's review of the placative→independence mapping (I2) identified that Q02's single-enum syntax forces one label when mechanisms (conditional + buffer_maintained) coexist. Additionally, Q02 qualifies *relationships*, not claims — the current wording conflates claim-level and relationship-level scope.

## Current Q02 (0.1.2-draft-T1)
> Independence may be intrinsic, conditional, buffer-maintained, or unresolved. Buffering is not a universal explanation of independence.

## Proposed Amendment

### Q02 (revised)
> Independence is a relationship property, not a claim property. It is described by a tuple `(basis_set, regime_scope, horizon)` where:
> - **basis_set**: the set of bases (primes, tokens, evidence sources) on which the relationship's independence is evaluated. May be a singleton (intrinsic) or multi-element (conditional, buffer-maintained).
> - **regime_scope**: the operational regime in which independence holds. `intrinsic` = holds in all regimes; `conditional` = holds only when the conditioning basis is satisfied; `buffer-maintained` = holds only while the buffer basis is active; `unresolved` = no basis set has been established for this regime.
> - **horizon**: the temporal or evidentiary horizon over which independence is claimed. `intrinsic` = unbounded; `conditional`/`buffer-maintained` = bounded by the conditioning/buffer basis's lifetime; `unresolved` = undefined.
>
> Buffering is not a universal explanation of independence: a buffer-maintained relationship remains unresolved at horizons exceeding the buffer's lifetime.

### Key Changes
1. **Scope correction**: Q02 now explicitly qualifies *relationships*, not claims. Claim-level independence is handled by Q01 (evidence tiers).
2. **Tuple replaces enum**: `(basis_set, regime_scope, horizon)` allows coexisting mechanisms (e.g., conditional + buffer_maintained on different bases) without forcing a single label.
3. **Epistemic/ontological distinction**: `unresolved` = basis not yet established (epistemic gap). `not_applicable` (new, optional fourth regime) = the relationship does not involve independence at all (ontological category error). This prevents conflating "we don't know yet" with "the concept doesn't apply."

### Disposition
- **Status**: Proposed (pending HELIUM review)
- **Origin**: I2 cross-conversation review, gem-4 response
- **Blocks**: None
- **Related**: Q01 (evidence tiers, claim-level), Q07 (zero LLM/linguistic dependency in core) — the tuple amendment must not introduce linguistic dependencies.
