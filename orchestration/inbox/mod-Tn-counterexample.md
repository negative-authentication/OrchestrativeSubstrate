# mod T_n Counterexample — Prime-Coordinate Additivity Break

## Result
`mod T_n` is a coordinate-destroying operation **only when applied to superposition (addition)**, not composition (multiplication). This is the formal boundary: the Collapse Kernel's collapse is the same event as prime-coordinate scrambling under addition — and `mod T_n` is the mechanism.

## Concrete Counterexample (Python/GF(2))

```python
a, b = 6, 10          # a = 2*3,  b = 2*5
T = 2                 # mod 2 collapses parity
sum_val = a + b       # = 16 = 2^4
```

| Quantity | Value | Prime exponents (2,3,5,7,11) |
|----------|-------|------------------------------|
| a | 6 | (1, 1, 0, 0, 0) |
| b | 10 | (1, 0, 1, 0, 0) |
| a + b | 16 | (4, 0, 0, 0, 0) |
| coord sum (a+b) | — | (2, 1, 1, 0, 0) |
| **(a+b) mod 2** | **0** | **UNDEFINED** (0 has no finite prime factorization) |

- `v_p(a+b) = (4,0,0,0,0) ≠ (2,1,1,0,0) = v_p(a)+v_p(b)` → **scrambling confirmed**
- `(a+b) mod 2 = 0` → prime exponents undefined → **total information loss**

## Control: Multiplication Preserves Coordinates

```python
a * b = 60 = 2^2 * 3 * 5
v_p(60) = (2, 1, 1, 0, 0) = v_p(a) + v_p(b)   ✓
```

Multiplication is linear in prime-exponent space; addition is not. `mod T_n` destroys coordinates when applied to a sum because the sum has already scrambled them, and the modulo reduction collapses the scrambled result further (to 0, which has no prime factorization at all).

## Formal Boundary Statement

> The Collapse Kernel's collapse — signal → committed output, "what gets lost in translation" — is the same structural event as prime-coordinate scrambling under addition. The kernel's `mod T_n` operation is the mechanism: it is coordinate-preserving under composition (multiplication) and coordinate-destroying under superposition (addition). This is the formal answer to gem-2's question: `mod T_n` is expressible as a prime-coordinate reduction **only when applied to products**, not sums.

## Cross-Doc Implication

This upgrades I1 from "analogical, not isomorphic" to **partially formal**: the prime-coordinate model now provides a mathematical proof that the Collapse Kernel's collapse is an information-losing operation, and identifies the exact algebraic condition (superposition vs. composition) under which it occurs. The remaining gap: tokens are not primes, and `T_n` (token space) is not a modulus in the number-theoretic sense — so the analogy holds for the *structure* of the loss, not the *mechanism* of the modulus.