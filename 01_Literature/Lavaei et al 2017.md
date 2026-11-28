# Lavaei et al. (2017): compositional abstractions of stochastic control systems

**Source:** Abolfazl Lavaei, Sadegh Esmaeil Zadeh Soudjani, Rupak Majumdar and Majid Zamani, [arXiv:1709.10312v1](https://arxiv.org/abs/1709.10312), 29 September 2017; [full text](https://arxiv.org/html/1709.10312). This note refers to the preprint version, not to a later publication version.

**Reading status:** Abstract, model and result overview, §§III–IV; proof and full technical hypotheses not independently verified in detail.

## Research problem and result

The paper studies abstractions for interconnected discrete-time stochastic control systems. It introduces stochastic pseudo-simulation and simulation functions to relate subsystems and their abstractions, and gives conditions for obtaining probabilistic guarantees on interconnected systems (Abstract, §§III–IV). In §IV the authors use small-gain-type conditions; their composition result combines local functions under stated interconnection and inequality assumptions. The paper's description includes a special construction for a class of linear systems with specified noise assumptions (§V).

These are meaningful existing results directly relevant to our proposed substitution and composition questions. “A stochastic abstraction whose errors compose” cannot be claimed as a new contribution without a careful, exact comparison. Its simulation-function relation and bounds should not be equated with our one-step total-variation example: they use different systems, assumptions and claims.

## Research questions for comparison

- What exact input, interface and coupling assumptions do the definitions and composition theorem require?
- How are output deviations quantified, for which time horizons and under what probability statements?
- Can costs of implementation, encoding and readout be included in the model while preserving the theorem's assumptions? This is a question, not a claim that the paper omits them.
- What would a genuinely new result add beyond the existing guarantees, and is it worthwhile?

**Next action:** Work through §§II–IV, the formal definitions and stated assumptions, then inspect the proof sources cited by the authors. Do not use a theorem outside its hypotheses.
