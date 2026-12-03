# Temporal Pauli Correlations

**How many experiments does it take to detect a Pauli correlation that appears only across an entire sequence?** A single signal qubit needs exponentially many blocks when the affected axes are unknown. One reusable reference qubit reduces the block count to linear order in the sequence length at fixed contrast. It can be measured and reset after every slot.

Each independent block has $`k`$ noise slots. The alternative has a fixed but unknown full-order Pauli character with contrast $`\varepsilon`$. Every proper subset of the error labels has the same distribution as under the uniform null. The experiment may use classical feedforward in both cases.

| Serial receiver | Minimum blocks at fixed worst-case error |
|---|---|
| One signal, including arbitrary causal instruments and coherent carry | $`\Theta(3^k/\varepsilon^2)`$ |
| One signal and one reusable clean reference | $`\Theta(k/\varepsilon^2)`$ |

The Bell receiver uses a Hadamard and CNOT to prepare a pair, lets the unknown error act on the signal, and reverses the preparation before the two-bit measurement. Its measurements recover an exact error label at each slot. The classical scan uses these labels to test every candidate word against the same samples and can take exponential time.

For a reference Pauli channel with eigenvalues $`\lambda_X,\lambda_Y,\lambda_Z`$ and independent flagged reference erasure $`q`$, the noisy exponential base improves exactly when

```math
(1-q)(\lambda_X^2+\lambda_Y^2+\lambda_Z^2)>1.
```

This noise result also allows two-qubit coherent control within a block, with a fresh pair between blocks. It leaves the case of coherent carry of a noisy reference between blocks open. Parallel access to the same word with a fresh joint probe changes the ancilla-free exponential base to $`3/2`$ up to polynomial factors.

## Read the science

| Question | Scientific account |
|---|---|
| What does the experiment control and what stays hidden? | [Model and access](science/model.md) |
| Why can arbitrary signal-only control not beat the exponential order? | [Serial bound and matching test](science/serial-bound.md) |
| How does the Bell receiver work and why is its block count optimal? | [Bell circuit, full-data bound and decoding cost](science/bell-protocol.md) |
| What does parallel access change? | [Pauli purity and the GHZ benchmark](science/parallel-access.md) |
| When does reference noise remove the advantage? | [Noisy threshold](science/noisy-reference.md) and [coherent control within a block](science/coherent-reference.md) |
| Which results are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn the project

The educational anchor is John Watrous's *The Theory of Quantum Information* (2018). The [Watrous bridge](learning/WATROUS_BRIDGE.md) maps the relevant sections to the causal experiment and includes a two-slot example. The [30-milestone map](learning/MILESTONES.md) follows the problem from operator coordinates to the noise threshold. The [LLM reading guide](llms.txt) maps questions to the authoritative sources.

## Reproduce the finite checks

Run `python3 verification/verify.py` from the repository root. The [verification guide](verification/README.md) describes the finite calculations and the parts established by the analytical proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
