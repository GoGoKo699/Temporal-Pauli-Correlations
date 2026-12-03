# From Watrous to temporal Pauli correlations

A signal goes through a sequence of unknown Pauli errors. The detectable difference between the two hypotheses resides in one character of the entire word. The receiver must detect the bias without knowing the character in advance. Its ability to keep a reference outside each slot determines the error information it can capture.

The educational anchor is **John Watrous, *The Theory of Quantum Information***, Cambridge University Press, April 2018. Section numbers refer to the author's standard-layout prepublication manuscript dated January 2018. [Author's book page](https://cs.uwaterloo.ca/~watrous/TQI/) · [Manuscript front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)

| Project use | Watrous manuscript | Reading target |
|---|---|---|
| Pauli matrices and trace-norm bounds | [Sections 1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Operator inner products, the adjoint, trace norm, and trace of positive operators. |
| Signal, reference and measurement | [Sections 2.1.2–2.1.3, 2.2.1–2.2.2 and 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | States and reductions, Choi and Kraus descriptions of complete positivity, measurements and instruments. |
| Pauli conjugation | [Section 4.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) | Theorem 4.14 relates Weyl conjugations to operator eigenvalues by the discrete Fourier transform. |
| Adaptive records and testing | [Sections 1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), [3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), and [5.1.1–5.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) | Condition on the complete record. Use relative entropy and Theorem 5.15 to bound distance between decision laws. |

In the qubit specialization, the discrete Weyl operators are $`I,X,Y,Z`$ up to phase. The oracle acts on Watrous's first register only. An outcome map has trace $`\operatorname{tr}\mathcal M_y(\rho)`$, and its normalized output is the state available for the next slot. Convert the book's base-two relative entropy to the nats used here by multiplying by $`\ln2`$.

## Two slots

Suppose the hidden character is $`(X,Z)`$. Prepare and measure the positive $`X`$ eigenstate in the first slot and the analogous $`Z`$ eigenstate in the second. If the two reported signs are $`m_1,m_2`$, the alternative assigns pair probability $`(1+\varepsilon m_1m_2)/4`$. Both marginals are fair. The product has mean $`\varepsilon`$. Using $`Y`$ instead of $`Z`$ makes the product fair by character orthogonality. The unknown-word problem charges the cost of discovering which choices lead to a bias.

In the reference protocol the four states $`(P_x\otimes I)\lvert\Phi^+\rangle`$ are orthogonal by the Pauli trace inner product. Their two classical Bell bits give all three nontrivial characters. In the signal-only converse the uniform map forgets the incoming Bloch vector, and the signed map passes only one coordinate. A trace-norm inequality bounds how much of that coordinate can flow into the next three axes under an arbitrary selected outcome.

Watrous supplies the operator and information tools. The [serial proof](../science/serial-bound.md) uses them to bound causal discrimination, the [Bell analysis](../science/bell-protocol.md) gives the full-label minimax rate, and the [coherent-control analysis](../science/coherent-reference.md) extends the noisy-block comparison. Use the [30 milestones](MILESTONES.md) to follow those steps in order.
