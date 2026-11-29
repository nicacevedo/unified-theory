# Wolpert and Kolchinsky (2020): thermodynamics of computing with circuits

**Source:** David H. Wolpert and Artemy Kolchinsky, "Thermodynamics of computing with circuits," *New J. Phys.* **22**, 063047 (2020). [doi:10.1088/1367-2630/ab82b8](https://doi.org/10.1088/1367-2630/ab82b8); preprint [arXiv:1806.04103](https://arxiv.org/abs/1806.04103) (v5 listed; read via ar5iv HTML).

**Reading status (29 November 2026).** First half of the text (through Sec. VI.B, Theorem 2) read through text extraction, focused on the XOR/parity examples and the EP decomposition. Sec. VI.C onward and appendices were not read.

## Content

- Running example: 3-bit parity computed by a circuit of two XOR gates (Sec. I, Fig. 1; wired circuit Fig. 3; serial-reinitialization implementation Sec. V, Example 5, Fig. 4).
- Gates run sequentially as **solitary processes** (Sec. IV): the gate's subsystem evolves while the rest is fixed; parents are reinitialised after the gate runs.
- **Landauer loss** (Sec. IV, Eqs. 25–26; circuit version Eq. 47): the extra cost of running a gate as a solitary process equals the drop in mutual information between the gate's nodes and the rest of the circuit. It vanishes for logically reversible maps and is positive for some input distribution otherwise.
- **Circuit EP decomposition** (Sec. VI.B, Eq. 44): Q = L + L^loss + M + R (Landauer cost, Landauer loss, mismatch cost Eq. 50, residual EP Eq. 51).
- XOR CTMC implementation (Sec. V, Example 4) with numbers for one input distribution (uniform on {00,01,10}).

## Relation to this repository

- **H1/H2.** This is the closest checked source on the thermodynamic cost of a parity/product-type computation, but in a different model: discrete clocked gates with reinitialisation, inputs as fixed bits, costs from logical irreversibility and correlations. There is no continuous-time observed signal, no coupling-strength expansion and no statement that XOR is intrinsically costlier than other gates. Its relevance is structural: Y = X_t·X_{t−h} is a two-input XOR of the present and past signal, and the Landauer-loss term says that computing a function while discarding correlated inputs costs extra in proportion to the lost mutual information. Translating this to the autonomous bipartite setting is not done in the paper.
- See also the repository note [Wolpert et al. 2024](Wolpert%20et%20al%202024.md) for the broader perspective.

## Unresolved

Sec. VI.C–VIII and appendices; whether any later work by these authors treats parity in an autonomous, continuously driven device (not searched).
