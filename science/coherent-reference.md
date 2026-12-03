# Keeping the reference coherent inside one block

The [noise threshold](noisy-reference.md) also holds if both qubits may stay coherent within a block. In this comparison each block begins with a fresh signal–reference state selected using the earlier classical record. During each slot exactly one qubit goes through the signal process and one through the specified reference noise. The apparatus can switch roles between slots, retain classical records, and provide a fresh blank reference after a flagged erasure. The erased system is inaccessible. The two live systems at the slot cannot be protected by a third coherent register.

## A contraction for signed operators

For a positive $`\rho`$ and a supported Hermitian signed operator $`X`$, use the quadratic form

```math
J_\rho(X)=\sup_{H=H^\dagger}\{2\operatorname{tr}(HX)-\operatorname{tr}(\rho H^2)\}.
```

This equals the SLD spectral expression in the local argument. Under a quantum instrument the sum over its output branches is bounded by the input form. To see this, apply the variational expression to the flagged direct sum and use the Kadison inequality for the unital adjoint of the instrument. For a terminal classical record the form is the sum of squared signed outcome weights divided by null weights.

Let $`\mathcal E`$ be the Pauli reference channel followed by flagged erasure. Write $`D`$ for the uniform signal slot combined with $`\mathcal E`$, and $`D_a`$ for its signed counterpart. The signal factors of these outputs are respectively $`I/2`$ and $`\sigma_a/2`$. In the variational formula for $`D_a`$, an optimal observable can therefore be taken to have the form $`\sigma_a\otimes H_a`$. It follows that

```math
\sum_a J_{D(\rho)}(D_a(X))\le C J_\rho(X)
```

whenever the following operator inequality holds for Hermitian reference observables $`H_a`$:

```math
O^2\preceq C G,\quad
O=\sum_a\sigma_a\otimes\mathcal E^*(H_a),\quad
G=I\otimes\sum_a\mathcal E^*(H_a^2).
```

Indeed the summed dual expression is the supremum of $`2\operatorname{tr}(XO)-\operatorname{tr}(\rho G)`$, which is bounded by the supremum over all Hermitian $`O`$ with the penalty $`\operatorname{tr}(\rho O^2)/C`$.

## Bounding the dual operators

Take an arbitrary normalized joint state with reference Bloch vector $`r`$. Put $`T=\operatorname{diag}(\lambda_X,\lambda_Y,\lambda_Z)`$, let $`b_a^{\mathsf T}`$ be the $`a`$th row of a real matrix $`B`$, and put $`Q=BT`$. For the centered operator

```math
A=\sum_a\sigma_a\otimes\bigl((Tb_a)\cdot\sigma-(Qr)_aI\bigr),
```

we claim $`\langle A^2\rangle\le\Lambda_2(\|B\|_F^2-|Qr|^2)`$. For invertible $`T`$, perform a signed singular-value decomposition $`Q=V\operatorname{diag}(s_i)U^{\mathsf T}`$ with proper rotations. Express the reference vector in the rotated basis and use $`w_i=([U^{\mathsf T}T^{-2}U]_{ii})^{-1}`$. Then $`\|B\|_F^2=\sum_i s_i^2/w_i`$, $`|Qr|^2=\sum_i s_i^2r_i^2`$, and $`0<w_i\le1`$. Cauchy–Schwarz gives $`\sum_i w_i\le\operatorname{tr}(T^2)=\Lambda_2`$.

Multiplying the Pauli factors shows that $`\langle A^2\rangle`$ has diagonal contribution $`\sum_i s_i^2(1-r_i^2)`$. Each off-diagonal pair contributes $`-2s_i s_j\langle\sigma_\ell\otimes\sigma_\ell\rangle`$, where $`\ell`$ is the remaining axis. The correlation observable and the two reference axes $`i,j`$ are mutually anticommuting and square to identity. Thus the magnitude of the correlation is at most $`\sqrt{1-r_i^2-r_j^2}\le\sqrt{(1-r_i^2)(1-r_j^2)}`$. Consequently

```math
\begin{aligned}
\langle A^2\rangle
&\le\left(\sum_i |s_i|\sqrt{1-r_i^2}\right)^2\\
&\le\left(\sum_i \frac{1-r_i^2}{1/w_i-r_i^2}\right)
       \sum_i s_i^2(1/w_i-r_i^2)\\
&\le\Lambda_2(\|B\|_F^2-|Qr|^2).
\end{aligned}
```

A vanishing denominator can be omitted since its corresponding first-line factor vanishes. The final bound extends to singular $`T`$ by continuity.

Now let $`p=1-q`$. The reference observables may be taken block diagonal in the classical flag. Write their surviving blocks as $`h_a I+b_a\cdot\sigma`$ and their erased blocks as scalars $`f_a`$. For $`c=p(h+Qr)+q f`$, the dual operator is $`O=c\cdot\sigma\otimes I+pA`$. The cross term in the square has zero expectation by centering. On the same state,

```math
\begin{aligned}
\langle O^2\rangle &=|c|^2+p^2\langle A^2\rangle,\\
\langle G\rangle &=p|h+Qr|^2+q|f|^2+p(\|B\|_F^2-|Qr|^2)\\
&\ge |c|^2+p(\|B\|_F^2-|Qr|^2).
\end{aligned}
```

This proves $`O^2\preceq C G`$ for $`C=\max\{1,p\Lambda_2\}`$, including complete survival and complete erasure. Pinching off-diagonal flag observables cannot increase the dual penalty required for the supremum.

## From a block to many blocks

Evolve the null state in each classical branch and evolve one signed operator for each partial axis word. Start both at the common input state. Since $`D+D_a`$ and $`D-D_a`$ are completely positive, a signed input between $`-\rho`$ and $`\rho`$ remains between the corresponding signed bounds from the new null state. Instrument contraction and the slot inequality bound the sum of forms by $`C^k`$ after $`k`$ slots, using $`J_\rho(\rho)=1`$ at the start. At the classical output this is exactly $`\sum_s\mathbb E_0 L_s^2\le C^k`$.

The signed expansion again gives likelihood $`1+\varepsilon L_s`$. The reverse-relative-entropy proof therefore applies across freshly prepared blocks, even with different input choices in different classical histories. The Bell upper bound already lies in this architecture. Carrying the pair coherently between blocks can make the conditional initial pair depend on the alternative. The common-input argument here leaves that case open.
