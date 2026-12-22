# Unified computational theory: task, mechanism, resources and composition

**Track II refinement — 29 November 2026.** Starting revision 653065b3167dcb2bc7726058e855d80ab0f4fa0c. This is the common formal core of the research program, not a claim of a completed universal theory. It connects established decision theory, physical models, compositional guarantees and resource-constrained design. New deductions are proved below or in the companion [task-structure benchmark](Task%20structure%20and%20physical%20interaction.md); they have not received a separate referee. The [theorem register](Theorem%20register.md) controls evidence status.

## 1. Foundational hierarchy and scope

The central question is what physical mechanisms are suitable for which computational tasks, under which conditions and why. A useful theory must distinguish the following objects; no item is assigned a universal numerical score.

| Layer | Minimal specification | Question |
| --- | --- | --- |
| Physical realization | System/environment boundary, state, physical constraints, initial preparation, interactions | What mechanisms are permitted? |
| Dynamics | Evolution law, time, input/action dependence, fluctuations | What processes can occur? |
| Interface/protocol | Encoding, sensing, communication, control, readout and reuse; admissible interventions and observations | What information and physical operations are accessible? |
| Task | Input/environment law, target or interactive specification, time horizon, actions, loss and reliability | What is required? |
| Capability | Realizable behavior or attainable decision risks under the interface | What can the mechanism do? |
| Resources | Quantified transfers, capacities, rates and lifecycle costs, each with a boundary and aggregation rule | At what cost? |
| Composition | Interconnection, timing, shared environment/randomness, causal access, interaction and accounting | What can systems do together? |
| Optimization | Admissible design families, budgets, preferences, uncertainty | What is preferable, and why? |

A system can be described at different abstraction levels; a model alone does not establish that a physical process realizes a computation. The input/output interpretation and admissible use must be specified (Horsman et al. 2014). In this project stationary stochastic decision tasks are the first tractable domain; the ontology allows but does not yet model general learning, spatial, chemical, biological or quantum systems. Physical models must be derived or justified independently of the optimization.

## 2. Operational mathematical core

Fix a benchmark specification B: an environment law (including allowed interventions), initialization, task family, observation/action interface, operating horizon or stationary convention, common accounting boundary and resource definitions. For an admissible physical design d and causal protocol pi, let P_{d,pi} be the joint law of the relevant transcript T, which includes inputs, observations, actions and resource transfers, and any latent targets needed to score performance. The physical law and protocol induce this law; it is not a free design variable unless a realization theorem proves that freedom. Resource functionals may be nonadditive and can depend on the entire trajectory. A protocol can change dynamics and can itself be a physical resource consumer.

For K tasks with losses L_k(P) and J resource metrics R_j(P), all minimized, define

    V_B(D) = { (L_1(P),...,L_K(P),R_1(P),...,R_J(P)) : d in D, pi admissible }.
    U_B(D) = V_B(D) + R_+^{K+J}.

Use an upper image U for feasibility: target losses l and resource budgets b are simultaneously feasible iff (l,b) is in U. Keep V, U, and their closures distinct; membership of a closure describes approximate performance, not exact attainment. Use infima for scalar budgets, not assumed minima. Where a resource is a distribution or a risk measure (tail, worst-case, maximum rate, hardware count), specify its order and aggregation before using this finite-vector notation.

**Three different comparisons:** (i) parameter optimization within an architecture, (ii) architectural optimization within an admissible family, (iii) comparison between physical mechanism families. None implies the next. A "substrate" is not the same thing as an abstract state space, topology or input coupling. Cross-substrate performance requires defensible common physical costs, not just the same mathematical law.

For identical B, D1 dominates D2 for the specified feasibility problem iff U_B(D2) subset U_B(D1). This is not a claim of substitution in arbitrary contexts. For contextual dominance repeat the inclusion for each admissible common context, including its resource and policy constraints. Joint transcript-law equivalence for matched protocols is sufficient for all transcript objectives; context-specific kernels and cost coverage must be verified. See [joint abstraction](Joint%20behavior%20resource%20abstraction.md), [sequential abstraction](Sequential%20behavior%20resource%20abstraction.md), and [approximate regions](Approximate%20achievable%20regions.md). Different tasks can justify weaker abstractions.

## 3. Task-sufficient representations: what information to retain

For a finite target H with fixed prior, observation Z and unrestricted one-time decoder, write p_Z=P(H=·|Z). The Bayes risk of a finite-action loss c is E[min_a sum_h p_Z(h)c(h,a)]. The posterior law is therefore sufficient for all such tasks under this prior. For finite experiments it is also complete for this comparison: equality of risks for all finite losses implies equality of the posterior laws. Indeed the negative of each two-action risk can realize max(0,u·p-t), up to additive constants/scaling. Equal expectations for all u,t determine the law of every projection u·p (the right derivative in t recovers its tail), hence the finite-dimensional law. A fixed full-support prior and common target are required to interpret this as equivalence of the conditional experiments. This is the Blackwell comparison principle, not new; it does not preserve physical postprocessing costs. Coarsening replaces p_Z by its conditional mean and can only increase Bayes risks, while Track I proves the minimum ideal work also decreases in its stationary current-target model.

For centered square-integrable target vector F of finite dimension and observation Z, let m_Z=E[F|Z] and

    M_Z = E[m_Z m_Z^T].

Then 0 <= M_Z <= Cov(F) in positive-semidefinite order; the minimum error for w^T F is w^T(Cov(F)-M_Z)w. This is the unrestricted-decoder counterpart of the existing [linear capability operator](Computational%20capability%20operators.md). For a whitened target family Cov(F)=I and finite Z with n positive-mass outputs, trace(M_Z)<=rank of the centered observation space <=n-1, by Bessel's inequality. For general covariance use the target variance in normalization, not the raw eigenvalues. M_A >= M_B exactly when A has no larger optimal squared error for every linear combination of F. With a common joint law, adding an observable W gives

    M_(Z,W)-M_Z = E[(m_(Z,W)-m_Z)(m_(Z,W)-m_Z)^T] >= 0.

These are projection identities, not cost or Blackwell dominance. Example: fair binary target, one experiment has posterior means ±0.4 equally; another has ±0.8 each with probability 1/8 and 0 with probability 3/4. Both have C=0.16, but E|m| is 0.4 vs 0.2 (classification error 0.3 vs 0.4). Both interior posterior laws are physically realizable in the ideal Track I class at sufficient resources. Thus even the complete quadratic operator for this one-dimensional task space does not suffice for arbitrary losses. Neither posterior law nor M for a single-time target determines resource trajectories or future policies.

**Future-task reduction (proved, standard conditional expectation).** If X is an autonomous Markov input and a decoder at time t observes Z_t without intervening in the input, any finite-action decision about a bounded statistic of the future input path, including its present endpoint, reduces to a current-state decision with loss

    c_eff(x,a)=E[c(future path,a) | X_t=x].

The Markov property gives the same risk for every admissible present decoder; no observation after t is allowed. Several future tasks reduce simultaneously to several such losses. For finite-state Q, future value targets use e^{hQ}f; for a symmetric telegraph and squared error this recovers C_future=e^{-2rh}C_present. Thus Track I's exact posterior/finite-action programs also solve these future decisions within their physical assumptions. Past and path-dependent feedback tasks need not reduce; this does not solve sequential prediction or future controlled sensing.

**Task symmetry (proved, standard equivariance).** If a finite group acts on the target and output, and their joint law is invariant under the simultaneous actions, the conditional mean of an invariant scalar target is constant on each output orbit. Proof: change variables in the joint law conditional on an output. A transitive action on the positive-mass outputs then forces that mean to equal the prior mean, so the capacity is zero. More generally for a target transforming by a real sign character, its conditional mean transforms by the same character, and is zero at outputs fixed by an element of character -1. These are necessary representational restrictions under the stated symmetry, not a general requirement for symmetry breaking. A symmetric device with several output orbits can encode invariant tasks. The temporal-parity blind direct bit is one instance.

## 4. Composition is not convexification

Define a composition only when the connection's causal and physical law is specified. In parallel, a shared input history or shared noise can make the component outputs dependent even if their transition noises are independent. A joint decoder may exploit those correlations. In serial/feedback settings conditional transition kernels must include the relevant histories. Resource additivity requires disjoint counted transfers and accounted coupling/controller/decoder costs; state count, peak rate, hardware, and worst-case energy do not generally add or average like mean work.

**Prepared labeled mixture:** choose branch i independently of the target/input law, disclose its label, and use that branch. For expected losses with branch-specific admissible decoders and additive expected resource metrics, the performance-resource vector is the weighted average of branch vectors if gate/preparation/readout costs are excluded. Proof: condition on the label; the target prior is the same in every branch. In particular posterior operators average, as does every Bayes risk, not just MSE. This is ensemble convexification, not a simultaneous joint computation and not a per-run budget guarantee. Unknown labels, input-dependent selection, hard resource budgets, switching overhead and finite-time reuse can invalidate the construction.

For finite K+J=m coordinates, Caratheodory implies at most m+1 branches realize any finite convex-hull point (not every point of the closure). With a finite catalog and J resource budgets, an attained scalar linear-loss optimum over mixture weights can use at most J+1 active branches (LP extreme point). Additional K loss requirements increase the number of active constraints. A linear objective *without* further constraints cannot improve on the best generating point by mixing; a constrained scalar objective can. A linear objective per unit work likewise selects one mode only under its specific homogeneous leading-order model. Mixtures do not necessarily give the entire achievable region: composition can produce points outside the convex hull of the selected primitives. The new [physical interaction benchmark](Task%20structure%20and%20physical%20interaction.md) proves this distinction under matched work.

**Decision geometry:** for a nonempty closed convex upper image in finite real coordinates, membership is characterized by all nonnegative supporting linear objective inequalities. Separation of an outside point from a closed convex upper set gives a normal with nonnegative components (otherwise moving arbitrarily upward violates the bound). This is a description of the closed convex image, not of a possibly nonconvex attainable Pareto front or of every optimizer's attainment. Without justified mixing, scalarization can miss nondominated designs. Use epsilon-constraint methods or certified upper/lower feasibility sets, not a weighted-sum plot alone.

## 5. Approximation and implementable design decisions

The existing TV results are sufficient for bounded joint loss/resource events with matched interfaces and protocol coverage. They do not turn a nominal approximation of a physical equation into a guarantee. Unbounded work needs moment or tail control; continuous and discrete output laws can be mutually singular in TV despite weak convergence, so select a common readout or a metric justified by the scored functionals.

**Budget-slack removal by a valid fallback mixture (proved).** Suppose model P can match every Q protocol with expected loss at most epsilon larger (loss in [0,1]) and expected resource vector at most eta>=0 larger coordinatewise. Let b be the desired resource budget, and P admit an input-independent labeled fallback with resources c0 strictly below b coordinatewise (for positive eta coordinates); use the same target law. If mixing is allowed with no added costs, mix the matched design with fallback at weight

    lambda=max_j eta_j/(b_j+eta_j-c0_j),

taking 0 for eta_j=0 and requiring c0_j<=b_j there. Then the resulting expected resources are <=b, and

    value_P(b) <= value_Q(b) + epsilon + lambda

for nonempty Q-feasibility. Indeed (1-lambda)(b+eta)+lambda c0<=b; the loss increase over the matched loss is at most lambda. Take infima. This gives a same-budget comparison when justified resource slack is available through physical mixing; no such continuity is implied without that hypothesis. Hard/pathwise/quantile budgets or nonconvex physical resources are not covered. The old budget-slack counterexample is valid precisely when such a mixture is not available.

## 6. How the theory is to be used

1. Specify a task family and explicit physical access constraints; do not start by trying to favor a mechanism.
2. Derive its sufficient decision representation (posterior/conditional operator, or richer causal transcript as necessary).
3. Derive resource lower bounds over an explicitly defined architecture class.
4. Construct realizations, distinguishing equality, limiting supremum and certified feasible values.
5. Compare nested design classes by strict feasibility separation or exact equivalence; include interface/control assumptions and shared resource costs.
6. Test what changes under task, resource and physical constraints. Generalize only the part of the proof that survives.
7. Track results as established ingredients, restricted proofs, numerical witnesses or conjectures. A result that contradicts an earlier advantage is useful science.

The Track I posterior-ensemble frontier is the first exact realization of steps 2–4: a physical resource functional of a decision-sufficient abstraction. Its bounded modulation refinement makes a physical interface constraint explicit. The [new multi-input benchmark](Task%20structure%20and%20physical%20interaction.md) adds a provable architecture separation due to access to a joint interaction, not fuel. The existing RC/bit-array limit is a statistical cross-substrate connection; it does not preserve state count, activity or all work boundary terms. The next comparison must explicitly account for an interaction/readout cost (including a conventional digital baseline) before claiming a physical implementation advantage.

## 7. Prior art and actual contribution

- [Blackwell (1953)](https://doi.org/10.1214/aoms/1177729032): comparison of finite statistical experiments, all finite decision losses; posterior-based comparison is established. [Censi (2016)](https://arxiv.org/abs/1512.08055): compositional functionality/resource feasibility and co-design. Upper images and convex geometry are established methods.
- [Dambre et al. (2012)](https://doi.org/10.1038/srep00514): orthogonal target capacities for linear readouts; our unrestricted conditional-mean formulation is standard L² projection and not their linear-readout theorem. [Symmetry-aware reservoir computing (2021)](https://doi.org/10.1103/PhysRevE.104.045307): matching task and reservoir symmetries is already studied, including parity.
- [Williams & Beer (2010)](https://arxiv.org/abs/1004.2515): multivariate information synergy; our strict work-budget separation is a decision-specific comparison, not a new partial-information decomposition. [Boyd, Mandal & Crutchfield (2018)](https://doi.org/10.1103/PhysRevX.8.031036): physical modularity can cause extra thermodynamic costs; their modular computation setting is relevant but not identical to the stationary interface benchmark here.
- See [Track I audit](Track%20I%20frontier%20audit.md) for Dechant (2022), information flow and minimum-dissipation prior art, and the existing literature records for physical representation and stochastic abstraction.

Targeted abstracts and selected accessible text were inspected, not an exhaustive full-text novelty review. The general definitions, decision principles, convexity and symmetry results organize known mathematics. The substantive research contribution to investigate is the exact mapping from a task representation to physical achievable resources and the certified effect of interaction constraints, not the vocabulary alone. No novelty claim is made. The companion note gives a new project-level exact worked example and explicit open questions.

## 8. Integrated multi-task benchmark

[Simultaneous tasks and architectural optimality](Simultaneous%20tasks%20and%20architectural%20optimality.md) now gives exact variational feasible-region calculations for unrestricted joint, factorized local and local/parity-specialist portfolios. A finite passive four-state irreducible witness meets three equal capacities with lower modeled work than every specialist portfolio, while an exact local-sufficiency regime exists for weaker parity demands in the work-only limit. Concurrent hybrid capacity is derived separately; no general distributed separation is established. [Physical interaction and digital baseline](Physical%20interaction%20and%20digital%20baseline.md) turns the ideal gap into a conditional implementation-cost criterion and supplies an explicit clocked digital benchmark. This is a concrete instantiation of the theory, not a hardware ranking.

## 9. Resolved hybrid comparison and interaction constraints

[Certified concurrent hybrid separation](Certified%20concurrent%20hybrid%20separation.md) proves an exact static work-only reduction and a uniform w>=0.86 lower bound against all declared three-bit hybrids and their prepared mixtures at d=(.25,.25,.25), even without activity cap. The integrated witness w≈0.829724 at alpha=20 strictly separates them. [Self-contained proof core](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) generalizes posterior-score attainment/compression and proves a finite-activity graph advantage even in a work-only local-sufficiency regime. [Explicit source and readout models](Explicit%20interaction%20and%20source%20accounting.md) model the source back-action compensation, shared thermal refresh and continuous finite readout; instantaneous mismatch exchange can reproduce the integrated generator. Thus the interaction and resource boundaries, not a centralized or substrate label, are the mathematical distinction. The remaining physical goal is a matched, justified cost and interface model for communication/readout and actual component mechanisms. New results await separate referee; no novelty claim.

## 10. Physical realizability and observation-dependent optimality

[Energy/kinetics](Energetic%20and%20kinetic%20realizability.md) proves component-offset equivalence for a fixed passive generator, with invariant net work but not gross transfers. An additive-energy, finitely leaky kinetic device has a non-product task posterior and meets all quarter demands at w<0.865, alpha<20, below the S7' direct-observation lower bound 0.8762675. The exact hard-gate witness can itself be realized with additive energies. Thus stable-state energies, kinetic access, source accounting and information access are separate architectural constraints. A finite noisy flag mechanism with compensated back-action is derived, not assumed free.

[Matched readout](Matched%20readout%20and%20architectural%20reversal.md) proves a uniform lower bound for every J0 symmetric hard-gated orbit mixture under one fixed four-state readout, and constructs a P0 portfolio below that bound. This is a certified ranking change within specified subfamilies, not all J/P. Observation adds a dynamical resource statistic (symbol autocorrelation/resolvent) beyond the one-time posterior, and modifies the scored capacities. A current decision equivalence is therefore not necessarily sufficient for a physical interface. The [working manuscript](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) is the consolidated research draft. New results S11–S15 await independent review; no novelty or substrate ranking claim.

## 11. Exact task- and interface-sufficient dynamical abstraction

[Dynamical interfaces for physical composition](Dynamical%20interfaces%20for%20physical%20composition.md) proves S16–S19: for autonomous finite inputs and stationary upstream output, (labeled joint law U, oriented two-time resolvent T, mean work W, activity A) is closed under arbitrary finite serial compensated positive thermal refresh kernels. Additional work is a contraction of T with row KL divergences; activity a contraction with row inner products. The pair transform has an explicit divided-difference composition rule, including equal rates. A family of positive binary work probes identifies T at fixed rate; labeled joint-law probes identify U. Approximate substitution has quantitative bounds with no amplification of uniform pair-TV error through a serial cascade. Exact finite reciprocal counterexamples show why both posterior-only and return-only abstractions are insufficient, and why even the full pair-law descriptor fails for arbitrary three-time tasks. The interface fixes the necessary abstraction: this is not a universal state representation or a full physical realizability result. The remaining design problem is the achievable joint (U,T,W,A) set under explicit physical constraints. Do not use the descriptor as independent free variables. See the [manuscript](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) §8 and [revision audit](../05_Research_Journal/Revision%20audit%20and%20manuscript%20readiness%202026-11-30.md).

## 12. Joint physical co-design

[Joint posterior–dynamical design](Joint%20posterior-dynamical%20design.md) (S21–S22) connects the abstract temporal transport to actual generator balance through a mathematical age tag. It gives an exact common-rate factorization for fixed fully observed finite devices and a stronger rate-cap relaxation for hidden systems. The exact binary co-design solution proves that even with a symmetric fixed posterior and equal upstream activity, asymmetric relaxation can reduce total work and activity under a common thermal readout. The readout changes the optimal dynamics, not just the budget. Thus physical composition must be optimized jointly with task representation; unrestricted hidden-order or technology-dependent realization remains open. See the [referee handoff](../06_Manuscripts/Referee%20handoff.md) before further expansion.

## 13. Parallel physical composition and operating-speed optimality

[Parallel physical interfaces](Parallel%20physical%20interfaces.md) extends the exact serial abstraction to graph-specific mixed temporal laws and gives a hierarchy: equal lower-order laws and mean work/activity need not preserve joint one-time input tasks after fan-out. S22′ and S26 show that under an ordinary activity budget asymmetry is dominated in the declared binary class, with optimal speed set by readout cost. See [literature-led priorities](../05_Research_Journal/Literature-led%20research%20map.md). All new results are author proofs awaiting review.

## 14. Access-constrained realization: a theorem-level connection (1 December 2026)

[Access-constrained computational equivalence](Access-constrained%20computational%20equivalence.md) supplies a concrete common model for the upper-image objects in §2. At fixed joint posterior mass, access-factorized reciprocal rates give an exact convex work/activity feasibility program. K8 is its full-access unconstrained-rate case; S16 is its reset-reader case. Blackwell garbling of access channels lifts to an identical unmarked generator with no greater resolved mean heat, under common acquisition costs and freely admissible reciprocal rates. Thus contextual upper-image inclusion follows for common path-based tasks and downstream physical contexts under the declared resource boundary. This is a sufficient substitution theorem, not a complete characterization of all physical contexts.

For exogenous rare pulses and source-independent background dynamics, the same model yields a uniform O(f²) one-time approximation by the ideal latest observation/age experiment, with matched marginals. Resolved pulse-flow entropy contracts to arrival-versus-stationary KL. Combining this constraint with the approximation gives the exact low-power multi-task downward convex hull of integrated propagated observation-posterior benefits, for the eligible locally flat convex scores. Visible prior decision ties can instead give linear power scaling. The result explains the integrated-access advantage and recovers the earlier binary sharp pulse coefficient, without claiming equal hardware costs across different acquisition mechanisms. See the proof note for regularity, limit order, and exceptions. The finite-state stochastic theory now has a substantive integration theorem; general physical implementation, temporal complexity optimality and novelty remain unresolved.

## 15. Local transition bias, representation size and mean resource necessity (2 December 2026)

[Joint resource crossover](Bounded%20transition%20bias%20and%20joint%20resource%20frontier.md) connects finite representational size and accumulated local thermodynamic bias through stationary probability cuts, an arrival-entropy budget and a constructive reciprocal ladder. At fixed positive local medium-log-ratio and rate caps, rare-pulse squared estimation is quadratic in power at fixed K, and reaches logarithmic-order performance only with a minimum state allowance growing logarithmically with inverse power. Matching uniform-in-K bounds distinguish single irreducible realizations from unpriced prepared modes, the latter gaining a logarithmic factor in the subcritical regime. This shows that admissible preparation and resource aggregation change the computational frontier even at identical input and local transition constraints. It does not equate local bias with global cycle affinity or hardware work, and is not a universal physical-computation theorem.
