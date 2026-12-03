# One reusable reference reads the whole error word

The [model](model.md) offers a single-qubit forward Pauli slot. With a clean reference, initialize both qubits in $`\lvert00\rangle`$, apply a Hadamard to the signal and a CNOT from signal to reference, and send the signal through the slot. Apply the inverse preparation circuit and measure both qubits in the computational basis. Reset both qubits before the next slot.

The four possible joint outputs before the inverse circuit are $`(P_x\otimes I)\lvert\Phi^+\rangle`$. Their overlap matrix is $`\operatorname{tr}(P_x^\dagger P_{x'})/2=\mathbf 1_{x=x'}`$. Thus one slot returns its exact Pauli label. The inverse circuit returns $`(0,0),(0,1),(1,1),(1,0)`$ for $`I,X,Y,Z`$, respectively, with the signal bit listed first. Phases do not affect this readout.

## Decision from the record

With $`N`$ independent recovered error words let $`\widehat\mu_s`$ be the sample mean of $`f_s(x)=\prod_j\chi_{s_j}(x_j)`$. Declare a correlation if the largest mean reaches $`\varepsilon/2`$. Under the null the mean of every score is zero. Under alternative $`t`$, its mean is $`\varepsilon\,\mathbf1_{s=t}`$. Hoeffding and a union bound give both errors at most $`1/3`$ with $`O(\log(3^k)/\varepsilon^2)`$ blocks.

The quantum receiver uses exactly two live qubits at a slot, four Clifford gates per contact counting preparation and inverse, and two classical bits per slot. It needs no reference coherence between slots. The exhaustive classical decision rule takes $`O(Nk3^k)`$ elementary operations and can retain the $`2Nk`$ measured bits for candidate-by-candidate scanning. This resource account gives an experimental block advantage and leaves the time of the postprocessing algorithm explicit.

## No receiver can use fewer blocks in order

Supplying the entire latent Pauli word is at least as informative as supplying any physical probe output: for a fixed error sequence, named interventions generate a hypothesis-independent experiment. Let $`Q_0`$ be the law of $`N`$ independent uniform words and mix the alternative laws uniformly over one label held fixed across the $`N`$ words. Under $`Q_0`$, the product of the likelihood ratios for labels $`s,t`$ has mean $`(1+\varepsilon^2\mathbf1_{s=t})^N`$ by character orthogonality. Hence, with $`\bar Q`$ denoting the mixture,

```math
\chi^2(\bar Q\Vert Q_0)
=\frac{(1+\varepsilon^2)^N-1}{3^k}.
```

A worst-case test also distinguishes the mixture from the null with both errors at most $`1/3`$. Total variation is at most one half the square root of the chi-square divergence, so this requires $`N=\Omega(k/\varepsilon^2)`$. The Bell protocol therefore attains the order of the optimal full-record test.

## A decoding boundary

On the subfamily $`\{X,Z\}^k`$, encode the two local character signs as bits $`A_j,B_j`$. Under the uniform law these are independent fair bits. Write $`c_j=A_j\oplus B_j`$ and $`y=\bigoplus_j A_j`$. The alternative density relative to the uniform law is $`1+\varepsilon(-1)^{y+s'\cdot c}`$, where $`s'_j=1`$ selects $`Z`$ and $`s'_j=0`$ selects $`X`$. The remaining bits are uniform conditional on $`(c,y)`$. Thus this subfamily of the postprocessing task is the decisional learning-parity-with-noise experiment with label-flip rate $`(1-\varepsilon)/2`$. The reduction identifies the classical computational problem within the Bell record. The sampling theorem does not require a computational hardness assumption.
