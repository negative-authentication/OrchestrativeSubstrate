# I5 Synthesis: Thinking/Recap Schema → Evidence Tiers

## Core Claim
ChatGPT's thinking/reasoning_recap structure and Gemini's "Finished thinking" summaries form a natural hierarchy that maps onto HELIUM's evidence-tier model (Q01). The three systems represent three granularities of the same distinction: raw reasoning vs. compressed claim.

## The Hierarchy

| Tier | System | Artifact | Granularity | Fidelity to Raw Reasoning |
|------|--------|----------|-------------|---------------------------|
| **T0 (raw)** | ChatGPT | thinking block (113/106 per conversation) | Full reasoning chain | Highest — unedited model reasoning |
| **T1 (compressed)** | ChatGPT | reasoning_recap block (72/65) | Summarized reasoning | Medium — lossy compression of T0 |
| **T2 (headline)** | Gemini | "Finished thinking" summary (16 in HELIUM, 0 elsewhere) | Step-title summary | Lowest — titles only, no content |
| **T3 (claim)** | HELIUM T1 | Evidence tier assignment | Single claim with tier | Structured claim, tier-tagged |

## Mapping to HELIUM Q01
Q01 states: "Evidence tiers must be assignable at claim level. Candidate-wide summaries must not elevate unsupported claims."

This constraint maps directly onto the thinking/recap hierarchy:
- A **reasoning_recap** (T1) is a "candidate-wide summary" — it compresses many T0 thoughts
- Q01's warning ("must not elevate unsupported claims") is exactly the risk of treating T1 as if it had T0's evidentiary weight
- HELIUM's tier system formalizes what ChatGPT's schema does implicitly: raw reasoning (T0) carries more evidentiary weight than its summary (T1)

## The Gemini Gap
Gemini's "Finished thinking" summaries are present in only 1 of 4 captured conversations (HELIUM). This is not a UI artifact: Gemini does not retain thinking summaries for all conversations server-side. The result is an asymmetry:
- ChatGPT: full thinking retained (T0 + T1)
- Gemini: step-title summaries only, inconsistently retained (T2)

This asymmetry is itself evidence for Q01's constraint: a summary's availability does not correlate with the underlying reasoning's quality or existence.

## Verdict
**Strong mapping.** The thinking/recap/evidence-tier hierarchy is a three-way formalization of the same principle: evidentiary weight must be tracked at the granularity it was generated. HELIUM's Q01 makes this constraint explicit; ChatGPT's schema embodies it; Gemini's inconsistency demonstrates the failure mode when it is not enforced.
