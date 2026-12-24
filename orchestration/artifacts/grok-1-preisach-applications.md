# Preisach model applications (grok-1)

Source: grok.com conversation e37a396f (grok-1, outside reviewer), harvested 2026-12-25. Verbatim turn.

---

Preisach model applications
Grok
Thought for 4s

Preisach model applications — exploration for boundary-memory relevance

The classical Preisach operator aggregates a continuum of independent non-ideal relays (hysterons), each with its own up/down thresholds 
(
𝛼
,
𝛽
)
(α,β). Output is the measure-weighted sum of their states. It satisfies return-point memory (wiping-out) and minor-loop congruency by construction. Rate-independent. Widely used wherever history dependence is observed; the question for the ontology claim is whether any application isolates residual dependence on prior boundary geometry after bulk matching.

Core technical applications

Magnetism and ferroelectrics: distribution of local switching thresholds; first-order reversal curves (FORCs) map the Preisach plane. Memory is of field extrema, stored in the ensemble of domain states.
Piezoelectric actuators, energy-storage materials, elastoplastic systems: same structure, different physical thresholds.
Unsaturated porous media / soil hydrology: pressure–saturation relation exhibits strong hysteresis from surface tension on the liquid–gas interface and adhesion. Modeled by a Preisach operator 
𝑠
(
𝑥
,
𝑡
)
=
𝐺
[
𝑢
]
(
𝑥
,
𝑡
)
s(x,t)=G[u](x,t) inside a degenerate diffusion PDE. Existence/uniqueness results exist. This is the clearest interface-linked case: the elementary relays effectively encode interfacial capillary thresholds.
Lipid-bilayer membranes: gel–liquid-crystal phase transitions with hysteresis produce self-sustained potential oscillations; a repetitive-phase-transition-with-hysteresis (RPTH) model (related to Preisach-type relays) generates period-doubling and chaos.
Stochastic inputs: long-term distribution of the recorded extrema stack under random-walk or Ornstein–Uhlenbeck driving has closed-form characterizations.
Sequence models (recent): Preisach Attention Layer replaces softmax with binary relays and a stack of local extrema; 
𝑂
(
𝑛
log
⁡
𝑛
)
O(nlogn) inference, rate-independent memory of turning points.

Relevance to boundary-constitution vs process ontology

In the porous-media and lipid-bilayer cases the physical origin of the relays is interfacial (capillary menisci, membrane phase boundaries). The Preisach operator still treats them as an unstructured ensemble of local elements; the memory is of the sequence of pressure/field extrema, not of a coherent prior boundary geometry that can be varied independently of bulk state.
Return-point memory erases interim history when a prior extremum is re-attained. This is useful for detecting stored extrema but does not distinguish “the boundary itself remembered its shape” from “a collection of local interfacial hysterons remembered their individual states.”
No standard Preisach application supplies the isolation protocol required earlier: two systems with matched bulk vector fields, identical post-dissolution projected state, differing only in retained prior boundary geometry, and a measurable difference in the recovery trajectory of a boundary-associated order parameter.

Status
Preisach supplies a clean, implementable model of distributed hysteretic memory and has interface-linked physical realizations. It does not yet furnish a non-rephrasable signature of boundary-constituted identity. It can serve as a control (process/distributed memory) inside the proposed isolation experiment, but the ontology claim remains a redescription until that isolation is performed.

Ontology mark unchanged: NEEDS-REFINEMENT.

20 sources
You
Incestigate memory foam physics and potentialuse cases
4 / 4
