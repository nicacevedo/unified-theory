# Dambre et al. (2012): information processing capacity

**Source:** Joni Dambre, David Verstraeten, Benjamin Schrauwen and Serge Massar, “Information Processing Capacity of Dynamical Systems,” *Scientific Reports* 2, 514 (2012). [DOI and article](https://doi.org/10.1038/srep00514); [open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC3400147/); [PDF](https://www.nature.com/articles/srep00514.pdf).

**Reading status:** Main article sections introducing the measure, Theorems 4 and 7, and discussion were examined. Supplementary proofs, technical convergence assumptions and all numerical examples have not been independently audited. The following describes the authors' model, not a universal definition of computation.

## Question and setup

The paper studies what functions of an input history an input-driven dynamical system can reconstruct from accessible variables using a **linear readout**. Inputs follow a specified probability distribution; the target is a function of the history; the output is a linear combination of accessible state variables. This permits comparison of different dynamical systems under common definitions and inputs, but the readout and input assumptions are part of the result.

## Capacity and intuition

In Definition 1 and equations (3)–(5), the authors use recorded samples and define

    C_T[X,z] = 1 − min_w (T⁻¹ Σ_t (w·x(t) − z(t))²) / (T⁻¹ Σ_t z(t)²),

provided the denominator is nonzero. A capacity of 1 indicates exact reconstruction on the data; 0 means the best permitted linear readout does no better in squared error than the zero predictor. The article does not include a bias in its main definition; a constant observation can be added when a bias is wanted. Finite-sample values are estimates and can be distorted by statistical fluctuations and training choices.

For example, a delayed-input target measures accessible memory; a product of delayed inputs tests a particular nonlinear function of input history. This is not Shannon channel capacity, nor an unrestricted measure of intelligence or computational power.

## Principal results and assumptions

**Theorem 4:** Under the paper's dynamical and sampling assumptions, for a finite orthogonal set of nonzero target functions of a finite input history, with the stated finite fourth moments, the infinite-data limit of the sum of capacities is at most N, the number of accessible output variables. Orthogonality is with respect to the specified input distribution. The result is a bound on this family of readout capacities, not a resource or runtime bound.

**Theorem 7:** With the paper's fading-memory condition, a complete orthonormal family of fading-memory target functions, finite fourth moments, full-rank accessible-variable correlation matrix, and the stated infinite-data and initialization limits, the full capacity sum reaches N. The limiting order and technical conditions matter. Equal total capacity under these assumptions does not mean equal capacity on every task: the capacity can be distributed across target functions differently.

## Relevance and limits

The framework connects dynamics and accessible state histories to task-specific reconstruction under a given distribution and readout. It illustrates why the task and measurement model must be specified. It does not determine energy, implementation cost, unrestricted nonlinear readout capability or physical superiority. Actual devices require justified models, readout and experimental evidence; this project can study the mathematics without performing those experiments.

A related primary source, [Hülser et al.](https://doi.org/10.1515/nanoph-2022-0415), studies the relationship between individual capacities and particular task error and explicitly discusses matching input distributions. Its assumptions and full derivation remain a separate reading task.

## Next questions

How do target distributions and readout constraints alter capability comparisons? What role do noise, training data and physical readout cost play? Under what assumptions can task performance be inferred from individual capacities? Compare with Hülser et al. before proposing new theory.

**Follow-up:** [Hülser et al. (2023)](Hulser%20et%20al%202023.md) study task-specific error estimates from individual capacities. The [Day 3 example](../05_Research_Journal/Day%2003%20-%20task%20suitability.md) illustrates why a list of individual squared capacities can still omit information needed for a mixed task.
