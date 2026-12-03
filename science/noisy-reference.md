# A sharp noise threshold for the reset-local reference

This benchmark allows fresh signal–reference states and arbitrary local joint measurements in each slot. Settings may use the full past classical record. Quantum systems are measured or discarded before the next slot. The reference undergoes calibrated independent Pauli noise with known channel eigenvalues $`\lambda_X,\lambda_Y,\lambda_Z`$. An independent flag erases the reference with probability $`q`$, leaving the signal available. The other components of the [model](model.md) are ideal.

Put $`\Lambda_2=\sum_{a\in\{X,Y,Z\}}\lambda_a^2`$, $`C=\max\{1,(1-q)\Lambda_2\}`$, and $`v=(1-q)\Lambda_2/3`$. At fixed confidence, the block complexity satisfies

```math
\Omega\!\left(\frac{(3/C)^k}{\varepsilon^2}\right)
\le N\le O\!\left(\frac{k(3/C)^k}{\varepsilon^2}\right).
```

If $`C=1`$, the Pauli-arm test matches the lower order. The exponential base improves on the one-transit-qubit baseline exactly when $`(1-q)\Lambda_2>1`$. An unerased depolarizing reference with common eigenvalue $`\eta`$ therefore needs $`\eta>1/\sqrt3`$ for an improved base.

## The optimal local squared-score sum

For input $`\rho_{SR}`$, write $`R=\mathcal N(\operatorname{Tr}_S\rho_{SR})`$ and $`T_a=\mathcal N(\operatorname{Tr}_S[(\sigma_a\otimes I)\rho_{SR}])`$ on the surviving branch. The null output is $`Q_0=I/2\otimes R`$. The signed derivative for one local character is $`\Delta_a=\sigma_a/2\otimes T_a`$. For a measurement effect $`E_y`$, the transcript score is $`\ell_a(y)=\operatorname{Tr}(E_y\Delta_a)/\operatorname{Tr}(E_yQ_0)`$ on outcomes of positive null mass. It is the null conditional mean of $`\chi_a`$, so $`|\ell_a|\le1`$ and $`\mathbb E_0\ell_a=0`$.

The squared-score sum for any fixed measurement is convex in the probe state by the quadratic-over-linear formula. To bound it, take a pure probe with squared Schmidt imbalance $`x`$. Its reference Schmidt axis is $`n`$, and $`e_1,e_2`$ are perpendicular orthonormal reference axes. Before reference noise, the three operators $`T_a`$ in compatible Schmidt bases have Bloch parts $`\sqrt{1-x}\,e_1`$, $`-\sqrt{1-x}\,e_2`$, and $`n`$, and only the third operator has an identity part of size $`\sqrt x`$, in the convention $`(bI+w\cdot\sigma)/2`$. The sign for the second axis comes from transposing $`Y`$. The sum of the three symmetric-logarithmic-derivative (SLD) Fisher informations is independent of the choice of signal axes, since the Fisher information is a quadratic form in the derivative.

Let $`T=\operatorname{diag}(\lambda_X,\lambda_Y,\lambda_Z)`$, $`l=|Tn|^2`$, $`u=Tn/\sqrt l`$ for $`l>0`$, and $`J=u^{\mathsf T}TT^{\mathsf T}u\le1`$. For a derivative $`\sigma_a\otimes(bI+w\cdot\sigma)/4`$, the SLD Fisher information obtained from the spectral formula $`\sum_{i,j}2|\Delta_{ij}|^2/(p_i+p_j)`$ is

```math
|w_{\perp}|^2+\frac{b^2+w_{\parallel}^2-2b\sqrt{xl}\,w_{\parallel}}{1-xl}.
```

Here the components are taken relative to $`u`$, and $`Q_0`$ has reference Bloch vector $`\sqrt{xl}\,u`$. Terms with a zero denominator in the spectral sum are omitted. Substitute $`w=\sqrt{1-x}\,Te_1,-\sqrt{1-x}\,Te_2,Tn`$ and $`b=0,0,\sqrt x`$ into the displayed expression. The sum is

```math
(1-x)\Lambda_2+x\frac{1-l+(1-x)lJ}{1-xl}
\le (1-x)\Lambda_2+x.
```

When $`l=0`$ use $`lJ=0`$. The point $`xl=1`$ is a product probe, so the information sum is at most one. The classical Fisher information of any measurement is bounded by its SLD value. Indeed, write the derivative as $`(Q_0 L+LQ_0)/2`$ and apply Cauchy–Schwarz to each $`\operatorname{Re}\operatorname{Tr}(E_yLQ_0)`$ before summing. On erasure the squared Bloch length of the surviving signal is $`x`$, which bounds that branch's information sum. Combining the flags gives $`(1-q)(1-x)\Lambda_2+x\le C`$.

A Pauli eigenstate and measurement attain sum one. With a Bell probe and Bell measurement, the signal Pauli is composed with the reference error in the observed label. Its character score on a surviving branch is multiplied by $`\lambda_a`$, and on erasure the score is zero. This attains sum $`(1-q)\Lambda_2`$. Thus the one-slot upper bound $`C`$ is exact.

## Adaptive testing and achievability

With only classical carry, expanding the full-order tilt gives $`P_s/P_0=1+\varepsilon L_s`$, with $`L_s=\prod_j\ell_{j,s_j}`$ on each block record. Summing $`L_s^2`$ over words factors into a product of local sums. Successive conditional expectations under the null bound its expectation by $`C^k`$ even with feedforward. The reverse-relative-entropy chain rule used in the [serial proof](serial-bound.md) now gives an average over the words of at most $`N\varepsilon^2(C/3)^k`$. Pinsker supplies the stated lower bound.

In the Bell experiment, choose a uniform Clifford permutation of the reference axes in each slot, apply it before reference noise and undo it before Bell readout. Keep the chosen frame in the classical record. The null second moment of each character is then $`v`$. Distinct characters have zero cross moment since the Bell label is uniform under the null conditional on the frame. Hence $`\mathbb E_0[L_s L_t]=\mathbf1_{s=t}v^k`$ and under alternative $`t`$ the score for $`s`$ has mean $`\varepsilon\mathbf1_{s=t}v^k`$ and variance at most $`(1+\varepsilon)v^k`$. Bernstein and a union bound give $`O(k/(\varepsilon^2 v^k))`$ blocks when $`C>1`$.

For these particular Bell records the mixture chi-square divergence equals $`[(1+\varepsilon^2v^k)^N-1]/3^k`$ and proves the matching order of the Bell procedure. In the clean case the [full-error data lower bound](bell-protocol.md) matches this order for all receivers. Above the noisy threshold the adaptive reset-local lower and upper bounds determine the exponential base, with a factor of $`k`$ between the two general bounds.

The model applies to independent reference noise and erasure that leaves the signal accessible. An erased joint readout need not leave that quantum access. The [coherent-control extension](coherent-reference.md) proves the same threshold even when the two qubits stay coherent within each block and are prepared fresh between blocks. The case of coherent carry between blocks remains open. [Chen et al.](https://arxiv.org/html/2611.34474v2) derive a related one-memory-qubit squared-eigenvalue boundary for simultaneous Pauli identification. The serial full-weight test here adds the flagged loss factor and a randomized-frame Bell procedure with the matching reset-local exponential base.
