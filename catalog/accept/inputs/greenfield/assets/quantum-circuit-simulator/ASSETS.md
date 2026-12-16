# quantum-circuit-simulator fixture plan

Generate or stage these samples before the corresponding session. Store the generator and
license details in the pipeline's asset manifest. Keep expected results with the checker.

| Session | Proposed samples |
| --- | --- |
| 1 | Twenty generated circuit files of 1 to 12 qubits with hand-worked or closed-form answers: entangled pairs, a three-qubit all-or-nothing state, uniform superposition, a 4-qubit transform to the frequency basis applied to a basis state, and rotations by known angles. |
| 2 | Generated circuits for teleporting a qubit state with two mid-circuit measurements and conditional corrections, a 3-qubit bit-flip repetition code with syndrome measurement, and biased single-qubit rotations with known outcome probabilities of 0.1, 0.25 and 0.5. |
| 3 | The twenty circuits from the first session, limited to 8 qubits for the density matrix, and three noise files: uniform depolarising at 1 percent, amplitude damping at 5 percent on one qubit, and readout error flipping 2 percent of zeros and 3 percent of ones. |
| 4 | A generated 20-qubit circuit of 400 mixed gates (about a million amplitudes in memory, nothing written out), a 10-qubit noisy circuit of 200 gates, and the reference outputs for the small circuits. |
| 5 | Generated circuits from the restricted family: a 500-qubit chain of entangled qubits, random circuits of 5 to 10 qubits with 200 gates for cross-checking, and a repetition code on 101 qubits with planted bit flips. |
| 6 | 3,000 random circuits from fixed seeds (1,000 general on 1 to 8 qubits, 1,000 restricted-family on up to 10, 1,000 with mid-circuit measurement and conditionals), 300 damaged circuit and noise files, and a slow reference that builds every gate as a full 2^n by 2^n matrix from tensor products. |
| 7 | Layout files for a line of 8 qubits, a ring of 8, a 3 by 3 grid and a heavy-branch layout of 12, plus 200 random circuits of 4 to 8 qubits and the 6-qubit frequency transform, which needs every pair to interact. |
| 8 | Forty circuits written in both styles by the generator (the pairs are known to be equal by construction), ten second-style files using gate definitions nested three deep, and 25 second-style files with one planted mistake each. |
| 9 | A saved set of 150 runs covering both formats, all three methods, noise files, sampling seeds and the rewrite pass on four layouts, with outputs recorded before the work. |
| 10 | A generated 4-qubit chain model with nearest-neighbour coupling and a transverse field whose lowest energy is found independently by power iteration on the full 16 by 16 matrix in the tests, a 2-qubit model with a closed-form answer, and a layered trial circuit of 12 angles. |
