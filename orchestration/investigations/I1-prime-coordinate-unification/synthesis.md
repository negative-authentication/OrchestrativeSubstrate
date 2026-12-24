# I1 Synthesis: Prime-Coordinate Unification

## Core Claim
The prime-exponent vector system Φ(n) = (v_p(n))_{p∈P} from gem-3 provides a coordinate framework that can subsume both the Collapse Kernel's token-space model (gem-2) and HELIUM's evidence-tier model (gem-4), by treating each "basis" (prime, token, evidence tier) as an independent axis.

## Mapping Table

| Concept | gem-3 (Prime Vectors) | gem-2 (Collapse Kernel) | gem-4 (HELIUM T1) |
|---------|----------------------|------------------------|-------------------|
| **Coordinate axis** | Prime p ∈ P = {2,3,5,7,11,...} | Token t ∈ T_n (token space) | Evidence tier (claim-level) |
| **Coordinate value** | v_p(n) = exponent of p in n | t_n(node_n^{vD_n}) = folded network value | Tier assignment (intrinsic/conditional/buffer/unresolved) |
| **Linear operation** | Multiplication: n·m → v_p(n)+v_p(m) | Autoregressive generation: O_{n+1} = f(O_n, T_n) | Evidence accumulation: tier upgrades with support |
| **Scrambling operation** | Addition: n+m → v_p(n+m) ≠ v_p(n)+v_p(m) | Context window coupling: R[Σ_n]² in denominator | Candidate-wide summary elevating unsupported claims |
| **Independence** | Basis axes are mutually independent (unique factorization) | Token-level autonomy (AAA operator) | Intrinsic/conditional/buffer/unresolved (Q02) |
| **Collapse/loss** | Information lost in addition (superposition) | "What gets lost in translation" (signal → committed output) | Unsupported claims elevated by candidate-wide summaries |

## Unification Argument

1. **Unique factorization as independence**: The Fundamental Theorem of Arithmetic guarantees that prime exponents are the unique, independent coordinates of any integer n. This is the mathematical foundation for "independence" — each prime axis is orthogonal.

2. **Token space as generalized primes**: The Collapse Kernel's token space R[Σ_n] can be viewed as a generalized "prime basis" where each token is a basis vector. The operator AAA maps state v_t to v_{t+1} via token transformation — analogous to exponent vector addition in prime space.

3. **Evidence tiers as coordinate values**: HELIUM's evidence tiers (Q01) assign a "value" to each claim, similar to how v_p(n) assigns an exponent to each prime. The constraint that "candidate-wide summaries must not elevate unsupported claims" is the analog of "addition scrambles coordinates" — aggregating claims (addition) loses the independence of individual evidence (prime factorization).

4. **The "collapse" as non-linear projection**: In all three systems, the "collapse" or "scrambling" occurs when a non-linear operation (addition, context coupling, summary elevation) is applied to independently-coordinated data. The prime-vector model provides the mathematical language for why this happens: orthogonal coordinates become entangled under non-linear maps.

## Open Sub-Questions
- Can the Collapse Kernel's mod T_n operation be expressed as a prime-coordinate reduction?
- Does HELIUM's DAG ancestry (Q02) correspond to the divisor lattice in prime-exponent space?
- What is the "placative" analog in prime-coordinate terms? (→ I2)

## Verdict
**Partial unification achieved.** The prime-exponent model provides a formal language for independence and collapse that applies across all three systems. However, the mapping from token space to prime space is analogical, not isomorphic — tokens are not primes, and the Collapse Kernel's mod operation has no direct prime-coordinate equivalent without further formalization.
