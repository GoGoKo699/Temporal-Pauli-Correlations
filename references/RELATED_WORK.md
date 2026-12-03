# Related work

## Pauli coefficients and quantum-assisted readout

The Pauli-character expansion is the qubit form of the Fourier analysis of Weyl-covariant channels. Bell measurements read Pauli errors as orthogonal outputs, an established tool in Pauli channel learning. Chen and Gong allow concatenation over complete calls to a simultaneous many-qubit Pauli channel. Chen et al. characterize entanglement-free circuits on the main register with intermediate measurements and feedforward. The transfer argument here concerns a two-dimensional transit register at each individual time. The parallel GHZ comparison shows why this restriction changes the exponent. [Watrous, `4.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) · [Chen and Gong](https://doi.org/10.1103/PRXQuantum.6.020323) · [Chen et al.](https://arxiv.org/abs/2309.13461)

## Temporal observation and tomography

Du et al. prove an exponential single-ancilla advantage for estimating a specified multi-time correlator of a fixed unknown many-qubit unitary, including a converse for short coherence times. Their reference coherently interferes trajectories over successive uses. Kannan et al. give a long-lived qubit advantage for temporal Fourier coefficients of displacement signals. Roy et al. show one ancilla suffices for informational completeness in multi-time process tomography. The temporal Pauli test fixes a stochastic block model, varies which full-order character is present, and proves matching sample orders while resetting the Bell reference after each slot. Revealing the character ahead of time removes the unknown-word penalty in this model. [Du et al., Theorems 2–3 and S2–S4](https://arxiv.org/abs/2611.30876) · [Kannan et al., Theorem 3 and Appendix E.3.2](https://arxiv.org/html/2608.13521v1#A5.SS3.SSS2) · [Roy et al.](https://arxiv.org/abs/2604.01482)

## Readout noise and statistical tools

Miaojiang Chen et al. derive a squared-Pauli-eigenvalue threshold for learning with noisy memory in simultaneous Pauli identification. We credit their boundary and give a full-weight temporal analogue with independent flagged reference erasure. The dual transfer bound extends the converse to coherent control within freshly initialized blocks. The likelihood scan uses classical sequential tests. [Chen et al., v2, One memory qubit](https://arxiv.org/html/2611.34474v2) · [Wald](https://doi.org/10.1214/aoms/1177731118)

## Related research repositories

[Pauli-Learning-Memory-Thresholds](https://github.com/GoGoKo699/Pauli-Learning-Memory-Thresholds) and [Quantum-Learning-Without-Resets](https://github.com/GoGoKo699/Quantum-Learning-Without-Resets) charge side-memory width or total starting purity with simultaneous channel access. [Temporal-Parity-Memory](https://github.com/GoGoKo699/Temporal-Parity-Memory) studies an already specified weak-rotation parity with finite coherent retention. [Quantum-Temporal-Readout](https://github.com/GoGoKo699/Quantum-Temporal-Readout) uses known reference probes to calibrate the hidden polarity of a destructive detector. [Quantum-Detector-Memory](https://github.com/GoGoKo699/Quantum-Detector-Memory) estimates one shared contrast in a destructive Pauli detector with delayed setting information. These comparisons distinguish the unknown Pauli word, the reset timing, and the exact observation interface.
