# Boundary-memory isolation protocol (open experiment)

**Status:** OPEN — designed 2026-12-25 from grok-1 outside-review rounds 3+ (hysteresis protocols, Preisach applications, boundary-memory signatures). This is the minimal falsifiable test separating CONSTITUTIVE_BOUNDARY from process ontology. Until data of this form exist, the boundary-constitution claim remains a redescription (Grok mark: NEEDS-REFINEMENT).

## The signature to isolate

Residual dependence on a prior boundary **as boundary** — not reducible to bulk or internal state. Operational form: after a forcing temporarily dissolves the observable distinction, a boundary-associated order parameter returns after a finite recovery lag **and** retains path-dependent memory of the prior boundary geometry, while all bulk degrees of freedom have already equilibrated.

## Minimal paired-system experiment

1. **Prepare** two systems B and P with identical bulk vector fields and identical projected state after a controlled dissolution event that erases the observable distinction.
2. **Manipulate one variable:** in B, the prior boundary geometry is retained as a recoverable auxiliary (or slow interfacial degree of freedom); in P, it is not.
3. **Release:** remove the dissolving force.
4. **Measure** the recovery trajectory of a pre-declared boundary-associated order parameter (integrity functional, interfacial tension, spectral edge mode, membrane order) vs time, and vs bulk observables.

**Verdict rule:**
- B diverges from P in boundary-order-parameter return, and the divergence survives matching all bulk hidden states → non-rephrasable boundary-memory signature; boundary-constitution is empirically non-empty.
- Every divergence is absorbable by enlarging the process state → the distinction collapses to redescription; ontology claim downgraded.

## Controls

- Vary only the retained boundary geometry; everything else held fixed.
- Confirm bulk equilibration times are identical in B and P.
- Quantify lag via recovery-time distribution, or hysteresis-style loop area between forward dissolution and return trajectories of the boundary order parameter alone: $A_{\mathrm{hys}} = \oint \langle b\rangle\, d\varepsilon$.

## Measurement frameworks (as controls, not differentiators)

| Protocol | What it measures | Why it is not the differentiator |
|---|---|---|
| Kinetic hysteresis (Hartich & Godec, PRX 2021) — dwell/transition decomposition under coarse-graining + time reversal | Memory from finite-duration transitions in bulk trajectories | Memory lives in coarse-graining of bulk, no boundary isolation |
| Return-point / loop RPM (Preisach, FORC) | Path-dependent memory in distributed local hysterons | Memory of field/pressure extrema per element, not coherent prior boundary geometry |
| Dynamic hysteresis loop area (autocatalytic/Schlögl networks) | Lag-induced history dependence of a bulk concentration | No native boundary order parameter |

**Preisach note:** its interfacial realizations (unsaturated porous media capillary menisci; lipid-bilayer phase-boundary relays) have interfacial *origins* but treat them as an unstructured relay ensemble — memory of extrema, not of a coherent boundary shape that can be varied independently of bulk state. RPM wiping-out erases interim history on re-attainment, useful for detecting stored extrema but blind to "boundary remembered its shape" vs "hysterons remembered their states."

## Physical exemplar evaluated and rejected as differentiator

**Memory foam (viscoelastic polyurethane):** clear measurable recovery lag + open hysteresis loop, but the lag is bulk polymer-chain segmental relaxation near $T_g$; the outer surface is passive; no prior-boundary-geometry degree of freedom is retained. → Designated **negative control** (bulk process memory exemplar).

## Hypothesis variant — memory as a separate relational manifold (proposed 2026-12-25)

Node proposal: keep memory **neither** in the bulk state **nor** as a property of the boundary manifold itself, but on a **separate relational manifold** coupled to the state manifold.

$$M_{t+1} = G_m(M_t,\, C_t,\, X_t,\, u_t), \qquad C_{t+1} = G(C_t,\, X_t,\, u_t,\, \phi(M_t))$$

where $M_t$ is the memory manifold (prior boundary geometries and their relational imprints), $C_t$ the boundary configuration, and $\phi$ the coupling map. **Node refinement: $\phi$ is direct relational embedding** — memory content enters as first-class relational structure among the components of $C$ itself, not as an external forcing term or a decaying kernel:

$$\phi: M \to \mathrm{Rel}(C), \qquad \text{imprints of prior boundary geometry embedded directly as admissible relations in } C_{t+1}.$$

Memory is then not a *variable* influencing dynamics but *relational structure* constraining them — which makes Thread A's recursive-constitutive interpretation explicit: memory participates in constituting $C_{t+1}$ without being recoverable from $C_t$ or $X_t$ alone.

**How it instantiates the paired-system protocol:**
- **System B** = state + memory manifold ($M$ exists, $\phi \neq 0$). The "recoverable auxiliary" holding the prior boundary geometry *is* $M$.
- **System P** = same state manifold, no $M$ (or $M$ present but $\phi = 0$ — a sharper ablation: decoupling tests whether $M$'s influence is causal, not merely co-present).
- Verdict rule unchanged: divergence in boundary-order-parameter recovery surviving bulk-state matching.

**Non-rephrasability requirement (this variant's load-bearing condition):** a separate manifold is exactly the "enlarged process state" absorbable case Grok flagged — if $M_t$ is recoverable from bulk observables, the hypothesis collapses to process ontology with hidden bulk variables. The variant is therefore only distinct if it carries a **non-observability-from-bulk** condition:

- **Lossy embedding:** $\phi$ is not injectively invertible from any single state or finite-time trajectory of $(C, X)$ — distinct prior boundary geometry classes may collapse to the same embedded relation set at a given time, so no finite observation identifies $M_t$ uniquely (preserves the non-observability condition despite the embedding being *direct*), **and**
- **First-class relational content:** embedded imprints are part of $C$'s admissible relation set, so recovery dynamics treat them as structural constraints on which configurations are re-formable — they change the *support* of the recovery dynamics (which boundary geometries are reachable), not merely its timescale. Otherwise the variant reduces to slow bulk variables with long $\tau$.

Under both conditions, the paired experiment tests the manifold directly: B vs P diverges in recovery *shape* (which geometries re-form), not just lag, and the divergence tracks manipulated $M$-content (varied prior boundary geometry, everything else fixed).

**Relation to prior artifacts:** generalizes Σ-BOUNDARY's hidden-bulk-node kernel $K(t)=e^{-3t}/11\,T$ (single-exponential, bulk-resident) to a structured relational carrier; supplies the concrete implementation of "recoverable auxiliary" in the protocol's step 2.

## Candidate positive exemplars (untested)

- Autopoietic artificial chemistry (Varela-style): recovery after boundary dissolution depends on whether organizational closure re-establishes the same boundary before internal components dissipate.
- Boundary Dynamical Theory formalizations with recoverability kernels.
- Non-local recovery kernel whose support/spectrum depends on prior boundary geometry (stronger than Σ-BOUNDARY's hidden-bulk-node kernel $K(t)=e^{-3t}/11\,T$).
