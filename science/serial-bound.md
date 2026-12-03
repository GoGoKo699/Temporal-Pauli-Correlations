# One transit qubit needs exponentially many blocks

In the [temporal Pauli test](model.md), put $`M=3^k`$. With one transit qubit and arbitrary classical feedback, the minimax block count is $`\Theta(M/\varepsilon^2)`$. The lower bound allows every causal instrument on the sole live qubit and allows it to stay coherent between blocks.

## A bound for each transcript

Under a uniform error the slot map is $`\mathcal D`$. Inserting the commutation character for axis $`a`$ gives $`\mathcal F_a`$. By orthogonality on the Pauli basis,

```math
\mathcal D(A)=\frac{\operatorname{tr}(A)}2 I,\qquad
\mathcal F_a(A)=\frac{\operatorname{tr}(\sigma_aA)}2\sigma_a.
```

Fix the classical history $`h`$ just before the first slot and a within-block outcome transcript $`y`$. The transcript fixes the map $`\mathcal M_j`$ after slot $`j`$. Include all intervening controls and records before the next slot. The map after slot $`k`$ extends to just before the first slot of the next block, or to the final decision measurement if this is the last block. Each branch is completely positive. Private random choices may be included in the history. For general outcome spaces, use the densities with respect to the instrument's outcome measure on $`I/2`$. Positivity in finite dimension makes every operator entry absolutely continuous with respect to that measure.

The null probability or density of $`y`$ is the product of $`\operatorname{tr}\mathcal M_j(I)/2`$. If a factor vanishes, positivity forces the outcome map to vanish on that branch, also under any alternative. Expanding the tilted block law as the uniform term and one product of signed maps gives

```math
\frac{\Pr_s(y\mid h)}{\Pr_0(y\mid h)}=1+\varepsilon L_s,\qquad
L_s=r^{(s,h)}_{s_1}\left(\prod_{j=1}^{k-1}T^{(j)}_{s_j,s_{j+1}}\right)m_{s_k}.
```

Here $`r^{(s,h)}_a=\operatorname{tr}(\sigma_a\rho_{s,h})`$ is the incoming Bloch coordinate, which may depend on $`s`$ when the signal remains coherent across blocks. The uniform term removes this state dependence at the first slot. The other factors are fixed by the transcript:

```math
T^{(j)}_{ab}=
\frac{\operatorname{tr}[\sigma_b\mathcal M_j(\sigma_a)]}
     {\operatorname{tr}\mathcal M_j(I)},\qquad
m_a=\frac{\operatorname{tr}\mathcal M_k(\sigma_a)}
           {\operatorname{tr}\mathcal M_k(I)}.
```

The positivity of $`\mathcal M(I\pm\sigma_a)`$ implies $`\|\mathcal M(\sigma_a)\|_1\le\operatorname{tr}\mathcal M(I)`$. A Hermitian qubit operator's vector of Pauli traces has length at most its trace norm. Thus each row satisfies $`\sum_b |T^{(j)}_{ab}|^2\le1`$, and $`|m_a|\le1`$. Backwards summation over squared suffix factors is bounded by one for each fixed first axis. Consequently $`\sum_s L_s^2\le3`$ even when each alternative has its own incoming state. If the state is common, using its squared Bloch length in the first factor improves three to one. Preparing and measuring a prescribed Pauli at each slot saturates the common-state bound: only the prescribed word has nonzero score.

## Adaptive minimax lower bound

Normalization gives $`\mathbb E_0[L_s\mid h]=0`$. The transfer factors give $`|L_s|\le1`$, so $`-\log(1+u)\le-u+u^2`$ for $`|u|\le1/2`$ bounds the conditional reverse relative entropy by $`\varepsilon^2\mathbb E_0[L_s^2\mid h]`$. Into the chain rule this inserts the same null history law for every alternative. If $`P_s^{(N)}`$ denotes the entire transcript for a run of $`N`$ blocks, then

```math
\sum_s D(P_0^{(N)}\Vert P_s^{(N)})\le3N\varepsilon^2.
```

The two error guarantees imply total variation at least $`1/3`$ for every $`s`$. Pinsker gives divergence at least $`2/9`$ and therefore $`N\ge2M/(27\varepsilon^2)`$. If a protocol stops early, pad its hard block cap with ignored trials.

## Matching capped procedure

To test one candidate $`a`$, prepare the positive eigenstate and measure axis $`a_j`$ at slot $`j`$. Multiply the $`k`$ output signs to obtain $`Z`$. Each fresh block gives one sign and

```math
\mathbb E_0 Z=0,\qquad
\mathbb E_s Z=\varepsilon\,\mathbf1_{\{a=s\}}.
```

Try the candidate words in any fixed order. For each, start a log likelihood at zero and add $`\log(1+\varepsilon Z)`$ per block. Reject this candidate at the lower boundary $`-\log 12`$ and announce a correlation at the upper boundary $`\log(12M)`$. If every candidate is rejected, report the null.

The likelihood martingale bounds a fair candidate's false upper crossing by $`1/(12M)`$. The reverse likelihood martingale bounds the correct candidate's lower crossing by $`1/12`$. The two drifts have magnitudes at least $`\varepsilon^2/2`$: use $`-\log(1-\varepsilon^2)/2`$ for the fair drift and Pinsker for the biased drift. Each step has magnitude at most $`\log2`$. Apply the drift identity to the crossing time stopped at a finite horizon and bound the overshoot. The mean cost is at most $`2(\log 12+\log 2)/\varepsilon^2`$ per fair candidate and $`2(\log(12M)+\log2)/\varepsilon^2`$ for the correct one. This bounds the total expectation by their sum with at most $`M`$ fair candidates. Cap the entire scan at twelve times that bound, rounded up. Reporting the null at the cap costs at most $`1/12`$ missed-detection probability by Markov's inequality. The false-alarm probability is at most $`1/12`$ by the union bound. This gives the claimed hard cap. If the word is supplied, the same Pauli measurements require only $`\Theta(\varepsilon^{-2})`$ blocks.

The sequential test uses classical likelihood ideas from [Wald](https://doi.org/10.1214/aoms/1177731118). The slot-by-slot quantum transfer bound is the ingredient that compares it with unrestricted causal control on the native signal. [Related work](../references/RELATED_WORK.md)
