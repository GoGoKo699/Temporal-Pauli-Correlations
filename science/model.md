# The temporal Pauli test

A single-qubit noise process can have perfectly uniform errors at each individual time while retaining a reproducible correlation across a block. A calibration experiment then has to resolve which noncommuting axes carry the bias. We study how many times the experiment must repeat the block when it can either pass one signal qubit through the process or pair that signal with a reusable reference during each slot.

## Signal and alternatives

Let $`\mathcal P=\{I,X,Y,Z\}`$ denote the single-qubit Pauli operators modulo phase. We use those same symbols for error labels and take Hermitian representatives $`P_x`$. The commutation character $`\chi_a(x)\in\{-1,1\}`$ is defined by $`P_xP_aP_x^\dagger=\chi_a(x)P_a`$. The four characters are orthonormal under a uniform error, with $`\chi_I=1`$.

Each block has $`k\ge1`$ slots at known times. At slot $`j`$ the process applies $`P_{x_j}`$ to the incoming signal. The null law is uniform on $`\mathcal P^k`$. In the alternative, an unknown word $`s\in\{X,Y,Z\}^k`$ is fixed for the entire experiment, and the process draws an independent block with law

```math
p_s(x)=4^{-k}\left(1+\varepsilon\prod_{j=1}^k\chi_{s_j}(x_j)\right),
\qquad 0<\varepsilon\le\tfrac12.
```

The contrast $`\varepsilon`$ is supplied. It fixes a promise for a binary test. For all alternatives and under the null, summing over a missing slot makes the retained errors exactly uniform. For $`k=1`$ the proper subset is empty. When $`k\ge2`$, the one-slot marginal is also uniform. Even an experiment that reads the complete error record of any strict subblock obtains identical error statistics from both hypotheses.

The experiment has forward access to the ordered signal slots and may choose local causal interventions. It can use unrestricted classical records and randomized feedforward. It receives no classical copy or purification of the errors and cannot query the inverse or a controlled version of an error. Its output is a binary decision with false-alarm and worst-case missed-detection probabilities at most $`1/3`$. A block has $`k`$ signal contacts and each bound counts all attempted blocks.

## Quantum access

- **One transit qubit.** The sole live quantum system at every slot is its two-dimensional input. It may carry coherence from earlier slots and earlier blocks. Arbitrary completely positive instruments act between slots, with all classical outcomes retained. Quantum workspace created and discarded within a control operation is part of that instrument. A register that bypasses a slot is an additional resource, even when it is read out before the next slot.
- **One reusable reference.** One qubit may remain outside the noisy process while the signal traverses a slot. The constructive protocol resets both measured qubits after each slot.
- **Parallel comparison.** The same error word acts on a simultaneous $`k`$-qubit input. This grants entangled input and output measurements over positions. The comparison counts a fresh joint probe per block and puts no reference beside it.
- **Noisy reset-local reference.** Each slot starts with a fresh two-qubit probe or a signal-only alternative. Reference noise acts during the slot and the apparatus reads out locally. Only classical records persist. The precise noise and erasure interface is specified in the [noisy-reference analysis](noisy-reference.md).

| Access | Fixed-confidence blocks |
|---|---|
| One serial transit qubit | $`\Theta(3^k/\varepsilon^2)`$ |
| One serial reusable clean reference | $`\Theta(k/\varepsilon^2)`$ |
| Parallel with a fresh joint probe and no reference | Between $`\Omega((3/2)^k/\varepsilon^2)`$ and $`O(k(3/2)^k/\varepsilon^2)`$ |

The methods, lower bounds, and resource accounts are given in the [serial proof](serial-bound.md), [Bell protocol](bell-protocol.md), [parallel comparison](parallel-access.md), and [noisy-reference analysis](noisy-reference.md). The [related-work account](../references/RELATED_WORK.md) describes the different access granted in simultaneous Pauli channel learning and in temporal correlator estimation.
