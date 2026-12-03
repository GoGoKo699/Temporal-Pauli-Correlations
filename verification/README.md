# Finite verification

From the repository root, run:

```bash
python3 verification/verify.py
```

Python 3.8 or later and the standard library are sufficient. The script prints five pass lines and exits with a nonzero status if an assertion fails. Run with optimization disabled. The fixed seed keeps the adaptive-instrument examples reproducible.

| Check | Coverage |
|---|---|
| Pauli signs and labels | All sixteen Pauli Fourier action entries, normalized Bell overlaps, and single omitted-slot marginals for lengths one through three |
| Adaptive record | Direct summation of latent Pauli histories versus the product of normalized CP transfer coefficients for eight branching three-slot instruments. Includes a saturating projective strategy and checks the two incoming-state budgets with tolerance |
| Full-data mixture | Exact rational chi-square divergence from direct enumeration of three small block and repetition pairs |
| Noisy reference | The four-dimensional depolarizing SLD formula at a finite grid of Schmidt imbalances and visibilities, including the pure and fully depolarizing cases |
| Parallel benchmark | GHZ stabilizer counts and uniform coverage under independent cyclic Clifford frames through length four |

Read the [serial proof](../science/serial-bound.md), [Bell proof](../science/bell-protocol.md), [noise analysis](../science/noisy-reference.md) and [coherent-control proof](../science/coherent-reference.md) for the general results. The finite checks do not certify the operator contraction for arbitrary anisotropic channels or the minimax conclusion over all adaptive instruments.
