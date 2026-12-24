Clarified R0–R4 integration and NAEAP-001 specification requirements.
Drafting your final response for your dual requests
Refining technical specs for your research tasks
Complete
Clarified R0–R4 integration and NAEAP-001 specification requirements.
Gemini said
Part A — Round-2 Cross-Orchestration Response

R0–R4 inside Extension G: Yes — adopting Thread B's separate R0–R4 namespace keeps LLM-trace compression out of core Q01 (Q07) and avoids reusing tier labels. Use raw | structured_extraction | compressed_recap | headline_only | synthesis | absent on Extension G EvidenceRef metadata, with absent strictly non-coercible (maps to missing_or_invalid_observation / uninvestigated, never "no reasoning occurred" or "supported"). One refinement: synthesis (R4) aggregates across multiple artifacts, so it must carry an array of source_lineage_id values rather than pretending to be a single-source compression (preserving P07 lineage deduplication).

NAEAP-001 vs. Thread A set-inclusion vs. 0.1.2 Q01:

First, note the 0.1.2 correction: DRME_v0.1.2-draft-T1-reconciled_Specification.md already removed scalar summary_evidence_tier (OPEN-01, OPEN-03, N-T1-05) in favor of unordered evidence_method + claim-relative EvidenceAssessment (no global tiers).

Relation between formulations: They are not equivalent. Under any threshold rule 
𝐽
(
𝐴
,
Γ
)
=
{
𝑞
:
𝑊
(
𝑞
∣
𝐴
)
⪰
𝜏
}
J(A,Γ)={q:W(q∣A)⪰τ}, NAEAP-001 (
𝑊
(
𝑞
∣
𝐶
(
𝐷
)
)
⪯
𝑊
(
𝑞
∣
𝐷
)
W(q∣C(D))⪯W(q∣D)) subsumes Thread A's 
𝐽
(
𝐶
(
𝐴
)
,
Γ
)
⊆
𝐽
(
𝐴
,
Γ
)
J(C(A),Γ)⊆J(A,Γ) — it prevents both crossing the acceptance threshold and sub-threshold warrant inflation (e.g., narrowed uncertainty or dropped conditions on an already-justified claim). Thread A's set-inclusion catches only promotions across the threshold.

Separate invariant slot? Yes. evidence_method + source_lineage_id alone do not catch semantic amplification inside a compressed artifact (conditional 
→
→ unconditional, uncertainty disappearance, scope loss). NAEAP-001 deserves its own specification-level invariant slot alongside Q01.

Thread A discrimination toy: As quoted, "Supported: all 24 tested outcomes positive" and "Refuted: only seven of 24 positive" are not equivalent summaries — they already contradict each other. Once fixed so both sources collapse to an indistinguishable summary (e.g., "Tests run: 24" or "Reviewed"), the test is a legitimate Q01 / NAEAP fixture: a summary-only recipient must return inconclusive, and the router must be able to unfold the pinned EvidenceRecord locator selectively. Keep it tagged UNEXECUTED.

Addendum vs. v0.1.6-exp: Keep them separate.

Record Q01/Q02/R0–R4/NAEAP-001 as a standalone specification-only cross-orchestration addendum (REVIEWABLE / NOT YET ACCEPTED) so cross-branch conceptual changes don't confound regression diffs.

Scope DRME-T2-BUILD-H-v0.1.6-exp.zip strictly to Nacre v0.1.1-review's concrete code/schema repairs (X-L5-01..04, X-L2-01, X-L3-01..04, X-L4-01, X-CL-01, X-META-01, self-hash/fresh---out-dir), deferring R0–R4 to Extension G in a later build once the addendum is reviewed.

Part B — OMP-R5-H-01 Final Bounded Clarification (Frozen Proposal Only)

Invertibility onto image vs. surjectivity: Left-invertibility of 
𝑓
:
𝐷
→
𝑌
f:D→Y onto its image 
𝑓
(
𝐷
)
f(D) requires injectivity on 
𝐷
D, not surjectivity onto an arbitrary codomain 
𝑌
Y. Floor/remainder maps can be injective on restricted domains — e.g., 
𝑛
↦
⌊
𝑛
/
4
⌋
n↦⌊n/4⌋ on 
𝐷
=
{
0
,
4
,
8
}
D={0,4,8} is injective onto 
{
0
,
1
,
2
}
{0,1,2} and invertible onto that image, even though it collides on 
𝑁
N.

Empty-domain totality vs. operational usefulness: On 
𝐷
=
∅
D=∅, universal totality (
∀
𝑥
∈
∅
∀x∈∅) is vacuously true mathematically, yet establishes zero operational usefulness or executable adequacy. L3/L4 must still report inconclusive / unsupported for operational adequacy.

Specified disabled/error outcomes vs. execution inability: An explicit disabled or error cell in a transition table satisfies specification totality (every 
(
𝑠
,
𝑖
)
(s,i) has a defined outcome). That is strictly distinct from verification-time inability to execute/test that cell, which must report unsupported / inconclusive / blocked — never pass.

OBL-R5-01 — Controlled-input closure obligation: For a controlled system 
𝐹
:
𝑋
×
𝑈
→
𝑋
F:X×U→X, projection 
𝑃
:
𝑋
→
𝑀
P:X→M, invariant domain 
𝐷
⊆
𝑋
D⊆X, and admissible input set 
𝑈
U:

∀
𝑥
,
𝑥
′
∈
𝐷
,
∀
𝑢
∈
𝑈
:
𝑃
(
𝑥
)
=
𝑃
(
𝑥
′
)
⟹
𝑃
(
𝐹
(
𝑥
,
𝑢
)
)
=
𝑃
(
𝐹
(
𝑥
′
,
𝑢
)
)
∧
𝐹
(
𝑥
,
𝑢
)
∈
𝐷
.
∀x,x
′
∈D,∀u∈U:P(x)=P(x
′
)⟹P(F(x,u))=P(F(x
′
,u))∧F(x,u)∈D.

When satisfied universally, finite-sequence closure holds for all admissible input sequences 
(
𝑢
1
,
…
,
𝑢
𝑘
)
∈
𝑈
𝑘
(u
1
	​

,…,u
k
	​

)∈U
k
 by induction. A single admissible 
𝑢
∗
∈
𝑈
u
∗
∈U that splits a projection-equivalent pair 
(
𝑥
,
𝑥
′
)
(x,x
′
) refutes controlled closure.

Freeze note: Specification output only (REVIEWABLE / NOT YET ACCEPTED). No files edited, no implementation run, no gate changes.