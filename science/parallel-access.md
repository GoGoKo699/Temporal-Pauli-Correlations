# Giving the same word a parallel interface

For comparison, apply the same latent Pauli word in parallel on a single fresh $`k`$-qubit probe per block. The experiment may use arbitrary entangling preparation and joint readout within the block, and adapt later settings through the classical record. There is no reference outside this register and the register is read or discarded between blocks.

Let $`P_s=\bigotimes_j\sigma_{s_j}`$ and $`d=2^k`$. The null output on input $`\rho`$ is $`I/d`$. The signed part is $`\varepsilon\,\operatorname{tr}(P_s\rho)P_s/d`$. For an outcome of effect $`E`$, the score is $`\operatorname{tr}(P_s\rho)\operatorname{tr}(EP_s)/\operatorname{tr}(E)`$. Its squared sum over full-weight words is at most $`d-1`$ by positivity of the effect and the Pauli purity identity $`\sum_{P\ne I}|\operatorname{tr}(P\rho)|^2=d\operatorname{tr}(\rho^2)-1`$. The reverse-relative-entropy argument on the complete classical record yields

```math
N=\Omega\!\left(\frac{(3/2)^k}{\varepsilon^2}\right).
```

A GHZ probe attains this exponential base. Of the full-weight words containing only $`X`$ and $`Y`$, the $`2^{k-1}`$ with even $`Y`$ count are stabilizers up to a known sign. They commute and their eigenvalues are determined from a single GHZ syndrome measurement. Prepare the probe in a uniformly and independently randomized local Clifford frame, undo that frame after the channel, and perform this joint measurement. The probability that any fixed full-weight word belongs to the measured set is $`q=2^{k-1}/3^k`$ when only this subset of stabilizers is used. One can implement the frame by a uniform signed cycle of the three axes.

For each candidate, report its signed eigenvalue on a covered trial and zero otherwise. Its mean is $`q\varepsilon`$ on the true alternative and zero on the null or on a different alternative. Its second moment is $`q`$ because the random frame is chosen independently of the errors. Bernstein's inequality and simultaneous testing over the candidate words suffice with $`O(k/(q\varepsilon^2))`$ blocks. Thus the base is $`3/2`$ up to the shown polynomial prefactor. A GHZ circuit and its inverse give the joint preparation and syndrome measurement with $`O(k)`$ Clifford gates per block given the required connectivity.

This benchmark keeps the latent distribution fixed and changes which probes can be used. It explains why a simultaneous many-qubit access bound does not determine the exponential base of the serial experiment. On the serial device, the GHZ strategy would need coherent signal degrees of freedom outside the currently queried slot.
