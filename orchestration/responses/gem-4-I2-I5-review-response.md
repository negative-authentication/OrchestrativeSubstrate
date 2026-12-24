Evaluated taxonomy mappings and evidence hierarchy proposals for specification.
Reading your specifications for the cross orchestration review request
Locating exact Q01 and Q02 sections in preserved specifications
Extracting file lines from Drive specifications
Reading verbatim Q01 and Q02 clauses from preserved specs
Reading your verbatim clauses to identify Prime Vectors
Mapping out relationship independence bases around Prime Vector convergence limits
Complete
Evaluated taxonomy mappings and evidence hierarchy proposals for specification.
Gemini said

Both mappings surface real structural parallels, but each breaks at a specific boundary in our preserved specifications (HELIUM_ERC_ECI_v0.1_T1_Specification.md, 0.1.1-draft-amend-T1, and DRME_v0.1.2-draft-T1-reconciled_Specification.md). Neither should be imported verbatim into core Q01 or Q02 without separating the orthogonal axes.

Finding 1 — "Placative" / Prime Vectors → Q02 (independence_basis)

Direct answer on mutual exclusivity: Q02 attaches independence_basis (intrinsic | conditional | buffer_maintained | unresolved | not_applicable) to relationships, not to individual claims. In both 0.1.1 and 0.1.2 it is typed as a single enum value, which syntactically enforces one label per relationship record — not as a claim that mechanisms are mutually exclusive in reality. If the routing-strategy reading allows multiple strategies on one relationship (for example, conditional gating plus finite buffering within a horizon), a single-valued enum breaks that reading and would need either a primary/secondary split or a non-empty set.

Where the mapping holds: Both reject treating finite buffering as a universal explanation of independence. Reading buffer_maintained as a temporary routing workaround rather than resolution of underlying coupling matches Q02 well ("Finite buffering is one mechanism, never a universal explanation of independence or deterioration").

Where it breaks:

Unit of attachment: Q02 qualifies a coupling/decoupling relationship between entities or variables within a scope and horizon, not a standalone semantic state or claim.

Epistemic vs. ontological conflation: Defining unresolved as "no basis covers the state; superposition scrambles it" merges unknown/uninvestigated independence (unresolved in Q02) with active entanglement/coupling (which Q02 marks not_applicable, not unresolved).

Scope qualification: In Prime Vectors, 
𝑣
𝑝
(
𝑛
)
v
p
	​

(n) is a formal coordinate of a single arithmetic object. Treating intrinsic as "self-contained, no routing needed" drops DRME's scope and horizon qualifier — in 0.1.2, physical absence of coupling is strictly scoped (demonstrably_decoupled), never context-free.

Suggested minimal amendment to Q02 (proposed, not applied to frozen drafts):

Q02 describes the evidenced basis of decoupling for a relationship within an explicit scope_of_validity and horizon — not a coordinate-routing state of a claim. Keep unresolved strictly epistemic (basis not yet established) and distinct from not_applicable (actively coupled / scrambled). Optionally permit independence_basis to record a set of co-active mechanisms (e.g., conditional + buffer_maintained) rather than forcing a single enum when two mechanisms coexist.

Finding 2 — ChatGPT Thinking/Recap Schema (T0–T3) → Q01 (evidence_tier)

Direct answer on formalizing T0–T3: Do not fold T0–T3 into Q01's evidence_tier or into DRME core. Claim-level evidence_tier plus the removal of scalar summary_evidence_tier (already completed in 0.1.2, OPEN-01) handles non-elevation without violating Q07 (zero linguistic/LLM dependency in core). If you need to track LLM trace lossiness across branches, add it as a separate provenance/compression field inside optional Extension G.

Where the mapping holds: The anti-elevation invariant matches cleanly: a compressed recap (T1) or headline step-title (T2) must never inherit the evidentiary weight of the underlying trace (T0). The Gemini asymmetry — summary availability not correlating with whether underlying reasoning occurred — is a real observation-availability hazard that mirrors DRME's sparse-clock discipline (Q04: never fabricate missing records) and missing_or_invalid_observation / uninvestigated states.

Where it breaks:

Orthogonal axes: Q01's evidence_tier (output_only | behavioral_probe | activation_or_circuit | causal_intervention | null) measures empirical/causal strength of the evidence mechanism. T0–T3 measures compression granularity of an LLM reasoning artifact. Even a full, raw T0 reasoning trace is still non-causal / output-level on Q01 — it is not a causal_intervention.

Q07 boundary: Importing a ChatGPT/Gemini thinking-trace hierarchy into core Q01 violates Q07 by making core epistemic tiers depend on LLM trace artifacts.

Category jump at T3: A tier-tagged claim (T3) is not a further compression of a headline summary (T2); it is a structured epistemic assertion that references evidence (which might be a T0–T2 trace or a non-LLM simulation/measurement record).

Already-tightened baseline: In 0.1.2, the scalar summary_evidence_tier field that motivated OPEN-01 was already removed, so the candidate-wide summary elevation vector is closed in schema form even without T0–T3.

Suggested minimal amendment to Q01 (proposed, not applied to frozen drafts):

Q01 remains strictly about per-claim empirical warrant (evidence_tier) and forbids any summary or compressed derivative from elevating a claim's evidence_tier or standing. Artifact compression/availability (raw | compressed_recap | headline_only | absent) belongs on EvidenceRef as an orthogonal provenance field — and for LLM reasoning traces specifically, isolated in Extension G (Q07), where absent is never coerced to "no reasoning occurred" or "supported."

No frozen artifacts (0.1.1, 0.1.2, T2 Addendum, v0.1.3-exp–v0.1.5-exp) were modified for this critique. Let me know if you want these proposed Q01/Q02 amendments recorded as a formal cross-orchestration addendum or carried into a v0.1.6-exp draft alongside Nacre's v0.1.1-review findings.