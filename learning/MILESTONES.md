# Project understanding map

The 12 background milestones build the causal experiment. The 18 narrative milestones reconstruct the matching sample bounds and the comparative results. The [Watrous bridge](WATROUS_BRIDGE.md) gives the common source.

## Background and preliminaries

### M01 Pauli coordinates

**Question.** How can four matrices describe a qubit operator?

**Target.** Expand in the orthogonal basis I, X, Y, Z and recover the trace normalization.

**Connection.** One Pauli coordinate becomes the signal passed between slots.

**Requires.** None. **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md).

### M02 Error labels and characters

**Question.** Why are three distinct nontrivial signs available for four errors?

**Target.** Derive the character from the commuting sign and orthogonality from the two binary label coordinates.

**Connection.** The same character table governs the hidden word and Bell record.

**Requires.** [M01](#m01-pauli-coordinates). **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md).

### M03 Signal and reference

**Question.** Which degrees of freedom does an error act on?

**Target.** Represent the joint state and its signal marginal. Identify the coherence resource during a slot.

**Connection.** The reference can preserve correlations with a qubit that is changing.

**Requires.** [M01](#m01-pauli-coordinates). **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md).

### M04 Instruments

**Question.** How does one operation report an outcome and pass on a quantum state?

**Target.** Associate each outcome with a CP map, and use its output trace as the probability.

**Connection.** A selected branch can include reset, gates, and feedforward.

**Requires.** [M03](#m03-signal-and-reference). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M05 Terminal effects

**Question.** What remains if the instrument's quantum output is discarded?

**Target.** Express the observed probability through a positive effect and recover normalization by summing effects.

**Connection.** Terminal readout turns the last propagated coordinate into a bounded scalar.

**Requires.** [M04](#m04-instruments). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M06 Uniform Pauli noise

**Question.** What does uniform averaging erase?

**Target.** Compute the uniform map on I, X, Y, Z and explain its dependence on input trace only.

**Connection.** Each null slot sets the level against which signed transfer is normalized.

**Requires.** [M01](#m01-pauli-coordinates), [M02](#m02-error-labels-and-characters). **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md).

### M07 Proper marginals

**Question.** How can all smaller marginals be fair when a full block is biased?

**Target.** Sum the tilted law over any missing letter and recover uniformity.

**Connection.** The test needs an observation spanning the whole block.

**Requires.** [M02](#m02-error-labels-and-characters). **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md).

### M08 The fixed hidden word

**Question.** What is drawn again at each block?

**Target.** Separate the fixed character word from the fresh random errors and write the worst-case testing guarantee.

**Connection.** Past observations inform the choices in later blocks.

**Requires.** [M07](#m07-proper-marginals). **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md).

### M09 Adaptive transcripts

**Question.** What belongs in the conditional law of a feedback experiment?

**Target.** Condition on all earlier records and identify the branch-specific maps.

**Connection.** This fixes the controls used in the likelihood ratio.

**Requires.** [M04](#m04-instruments), [M08](#m08-the-fixed-hidden-word). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M10 Classical distinguishability

**Question.** What does a reliable test imply about the two record laws?

**Target.** Derive the total variation lower bound from the two errors and apply Pinsker in the correct direction.

**Connection.** Combined with a budget on divergence, this forces samples.

**Requires.** [M08](#m08-the-fixed-hidden-word), [M09](#m09-adaptive-transcripts). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M11 Experimental resources

**Question.** Why count both blocks and noise contacts?

**Target.** Relate k contacts to one block and separately count qubits, resets, bits, and decoding work.

**Connection.** The access comparison holds at matching latent sampling cost.

**Requires.** [M03](#m03-signal-and-reference), [M08](#m08-the-fixed-hidden-word). **Sources.** [Science](../science/bell-protocol.md), [bridge](WATROUS_BRIDGE.md).

### M12 The causal access models

**Question.** Which difference between the receivers is physical?

**Target.** Contrast a sole transit qubit with one protected reference that can be reset before the next slot.

**Connection.** The same process can support different kinds of control.

**Requires.** [M06](#m06-uniform-pauli-noise), [M09](#m09-adaptive-transcripts), [M10](#m10-classical-distinguishability), [M11](#m11-experimental-resources). **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md).

## Scientific narrative and new results

### M13 Signed Fourier transfer

**Question.** What survives character-weighting the Pauli average?

**Target.** Use orthogonality to extract one matching Pauli coordinate.

**Connection.** The alternative is a uniform contribution plus a product of signed maps.

**Requires.** [M02](#m02-error-labels-and-characters), [M06](#m06-uniform-pauli-noise), [M12](#m12-the-causal-access-models). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M14 Block likelihood

**Question.** How does the word control an adaptive record's score?

**Target.** Factor the likelihood into incoming, intermediate, and terminal terms and account for hypothesis-dependent state.

**Connection.** The product reduces the global comparison to a row bound.

**Requires.** [M05](#m05-terminal-effects), [M09](#m09-adaptive-transcripts), [M13](#m13-signed-fourier-transfer). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M15 Transfer row

**Question.** What limits the three next axes after a selected outcome?

**Target.** Apply positivity to the two input eigenstates and bound the trace norm of their output difference.

**Connection.** The squared row bound is valid outcome by outcome.

**Requires.** [M04](#m04-instruments), [M14](#m14-block-likelihood). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M16 Summing over hidden words

**Question.** Why does the information budget stay bounded as the word grows?

**Target.** Sum squared suffix factors backwards and recover the bounds for a common or varying input state.

**Connection.** Coherence between blocks can change the constant but leaves the exponential order.

**Requires.** [M12](#m12-the-causal-access-models), [M14](#m14-block-likelihood), [M15](#m15-transfer-row). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M17 Reverse relative entropy

**Question.** Which relative entropy direction gives a shared history law?

**Target.** Use the zero-mean conditional score and bound the reverse divergence quadratically.

**Connection.** The chain rule adds budgets over all past null histories.

**Requires.** [M09](#m09-adaptive-transcripts), [M10](#m10-classical-distinguishability), [M16](#m16-summing-over-hidden-words). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M18 Minimax samples

**Question.** Why does the one-signal test need exponentially many blocks?

**Target.** Compare the sum of Pinsker lower bounds to the total null-averaged divergence bound.

**Connection.** The candidate count and bounded score budget give the exponent.

**Requires.** [M10](#m10-classical-distinguishability), [M16](#m16-summing-over-hidden-words), [M17](#m17-reverse-relative-entropy). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M19 Capped one-signal search

**Question.** How can the experiment scan candidates without a logarithmic cost for every one?

**Target.** Derive the drift of the likelihood test on a fair word and bound the total scan under a hard cap.

**Connection.** The matching procedure tolerates false crossings and truncation at quantified rates.

**Requires.** [M02](#m02-error-labels-and-characters), [M08](#m08-the-fixed-hidden-word), [M18](#m18-minimax-samples). **Sources.** [Science](../science/serial-bound.md), [bridge](WATROUS_BRIDGE.md).

### M20 Reading a Pauli label

**Question.** Why do two measured bits reveal a single Pauli error?

**Target.** Compute the Bell overlaps and derive the mapping from the inverse preparation circuit.

**Connection.** A reset reference can serve every new slot.

**Requires.** [M02](#m02-error-labels-and-characters), [M03](#m03-signal-and-reference), [M11](#m11-experimental-resources). **Sources.** [Science](../science/bell-protocol.md), [bridge](WATROUS_BRIDGE.md).

### M21 Searching the Bell records

**Question.** How can the same samples test every candidate word?

**Target.** Construct all empirical character products and bound the probability of a false maximum.

**Connection.** The samples scale with the logarithm of the candidate count. Decoding work remains separate.

**Requires.** [M08](#m08-the-fixed-hidden-word), [M20](#m20-reading-a-pauli-label). **Sources.** [Science](../science/bell-protocol.md), [bridge](WATROUS_BRIDGE.md).

### M22 The full-data converse

**Question.** Why does direct knowledge of every error fail to beat the Bell sample order?

**Target.** Derive the mixture chi-square formula and pass the bound to physical records by data processing.

**Connection.** The proof of optimality starts from the underlying latent experiment.

**Requires.** [M02](#m02-error-labels-and-characters), [M10](#m10-classical-distinguishability), [M21](#m21-searching-the-bell-records). **Sources.** [Science](../science/bell-protocol.md), [bridge](WATROUS_BRIDGE.md).

### M23 Comparing serial receivers

**Question.** What resource changes the optimal sample count?

**Target.** Combine both minimax laws and explain the effect of revealing the hidden word first.

**Connection.** The reference helps during each contact even when it carries no state to the next.

**Requires.** [M18](#m18-minimax-samples), [M19](#m19-capped-one-signal-search), [M20](#m20-reading-a-pauli-label), [M22](#m22-the-full-data-converse). **Sources.** [Science](../science/bell-protocol.md), [bridge](WATROUS_BRIDGE.md).

### M24 Parallel input

**Question.** What changes when all time positions become available as a joint register?

**Target.** Use the squared Pauli moment sum of the input state to bound information.

**Connection.** The dimension of the probed register enters the exponent.

**Requires.** [M01](#m01-pauli-coordinates), [M12](#m12-the-causal-access-models), [M18](#m18-minimax-samples). **Sources.** [Science](../science/parallel-access.md), [bridge](WATROUS_BRIDGE.md).

### M25 GHZ coverage

**Question.** How can one probe cover many full-weight words at once?

**Target.** Count stabilizers with even Y weight and distribute their coverage by randomized Clifford frames.

**Connection.** This constructive comparison isolates the additional parallel access.

**Requires.** [M02](#m02-error-labels-and-characters), [M24](#m24-parallel-input). **Sources.** [Science](../science/parallel-access.md), [bridge](WATROUS_BRIDGE.md).

### M26 Local reference noise

**Question.** How does noise change the observed full-word bias?

**Target.** Work out the local squared score after Pauli reference noise and independent flagged loss.

**Connection.** Product scores multiply visibility across slots.

**Requires.** [M13](#m13-signed-fourier-transfer), [M20](#m20-reading-a-pauli-label), [M21](#m21-searching-the-bell-records). **Sources.** [Science](../science/noisy-reference.md), [bridge](WATROUS_BRIDGE.md).

### M27 The noisy threshold

**Question.** When does a noisy reference change the exponential rate?

**Target.** Compare the product and Bell endpoints and show why partial entanglement cannot improve the local bound.

**Connection.** The sum of squared visibilities determines the exponential base.

**Requires.** [M19](#m19-capped-one-signal-search), [M26](#m26-local-reference-noise). **Sources.** [Science](../science/noisy-reference.md), [bridge](WATROUS_BRIDGE.md).

### M28 Coherent control within a block

**Question.** Which part of the noisy result survives coherent carry?

**Target.** Propagate a signed SLD form, apply the dual contraction, and state the need for a common fresh block input.

**Connection.** This gives the same threshold even when resetting each slot is optional.

**Requires.** [M12](#m12-the-causal-access-models), [M23](#m23-comparing-serial-receivers), [M27](#m27-the-noisy-threshold). **Sources.** [Science](../science/coherent-reference.md), [bridge](WATROUS_BRIDGE.md).

### M29 Finite verification

**Question.** Which proof ingredients are tested by small instances?

**Target.** Compare enumerated Pauli histories, the mixture test and coverage counts with the general proof.

**Connection.** Finite checks catch mistakes in normalization and examples while general bounds use the proofs.

**Requires.** [M15](#m15-transfer-row), [M20](#m20-reading-a-pauli-label), [M22](#m22-the-full-data-converse), [M26](#m26-local-reference-noise). **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md), [verifier](../verification/verify.py).

### M30 The complete argument

**Question.** How do the signal dimension, time order and reference explain the result together?

**Target.** Reconstruct both matched serial laws, then explain the distinct scientific scope of the parallel and noisy results.

**Connection.** The project links access to sample complexity while charging decoding and coherence separately.

**Requires.** [M23](#m23-comparing-serial-receivers), [M25](#m25-ghz-coverage), [M28](#m28-coherent-control-within-a-block), [M29](#m29-finite-verification). **Sources.** [Science](../science/model.md), [bridge](WATROUS_BRIDGE.md).
