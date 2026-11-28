# Hartich, Barato and Seifert (2016): sensory capacity

David Hartich, Andre C. Barato and Udo Seifert, “Sensory capacity: An information theoretical measure of the performance of a sensor,” *Physical Review E* 93, 022116 (2016), [doi:10.1103/PhysRevE.93.022116](https://doi.org/10.1103/PhysRevE.93.022116), [author version v2](https://arxiv.org/abs/1509.02111).

**Reading depth:** Abstract; sections II.B–D, III, IV and V's stated assumptions; selected equations and conclusions in the author-version PDF. The full derivations, transfer-entropy calculation and thermodynamic efficiency proof have not been independently reproduced.

## Question and definitions

The paper studies a stochastic signal x and a sensor y in a bipartite Markov framework, including a sensor composed of receptor r and memory m. It defines a sensory capacity as the ratio of learning rate l_y to transfer-entropy rate T_(x→y), where the latter is positive. The rates concern information acquisition by sensor dynamics; their units are information per time, and the ratio is dimensionless. This definition is distinct from our normalized reduction in population mean-squared error, which depends on a target, loss and allowed decoder.

In section II the learning rate concerns the instantaneous sensor state, whereas the transfer-entropy rate uses the sensor's history. Under the paper's assumptions, capacity one corresponds to the instantaneous sensor containing as much information about the current signal as the sensor history. This is not the statement that the sensor estimates the signal without error, nor that its normalized MSE capacity is one. The paper discusses cases where the ratio is undefined if its denominator vanishes; no conclusion should be assigned by division by zero.

## Architecture and results

Sections III–IV compare a bare receptor with a receptor plus memory. In their specified network and linear Langevin example, memory can retain information from the receptor's trajectory and improve sensory capacity. Their Langevin example also exhibits a task-relevant memory timescale. These are close precedents for our motivation and intermediate-speed observation; the mere presence of an interior timescale optimum is not evidence of novelty.

Section V relates sensory capacity to an efficiency formed from learning and dissipation rates. The authors' claimed capacity-one efficiency bound is conditional on the paper's bipartite framework and the stated fictitious-memory assumption in their argument. We have not audited the proof, and do not apply that bound to our ideal-driver work rate or to normalized MSE without establishing the required correspondence. The paper's sensor/memory physical realization and thermodynamic accounting are not identical to our eight-state toy model.

## Implication for this project

The [incremental capability note](../03_Theory/Incremental%20computational%20capability.md) addresses improvement in a specified squared-error task from access to an extra current observation. Hartich's sensory capacity addresses how instantaneous sensor information compares to its trajectory through an information-rate ratio. A shared example can be informative, but neither number determines the other without further assumptions and calculation. In particular, comparing our two current-state observations with their full trajectory requires an explicit history model and correctly defined rates; we have not calculated those quantities here.
