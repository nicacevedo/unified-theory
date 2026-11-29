# Multi-horizon capability: when one timescale is not enough

**Question:** A device must estimate the telegraph signal at several times at once: the present X_t and past values X_{t−h_j}. Within a common work budget, should it use one specialized timescale, a compromise timescale, or several mechanisms combined?

This question extends the single-target results to the capability-profile view suggested in the 28 November external review. It connects to the [capability-operator note](Computational%20capability%20operators.md): individual scores do not determine performance on mixed tasks.

**Status:**
- The weak-coupling statements are elementary consequences of the audited [linear-response proposition](Weak-coupling%20retention.md).
- The finite-coupling results are numerical, apart from one analytic separation.
- Nothing here is claimed as novel. Multi-timescale memory is a familiar idea in synaptic-memory theory (compare the memory-frontier work of Lahiri and Ganguli recorded in the [conjecture module](Nonlinear%20retention%20conjecture.md#prior-work-on-past-information-and-retention-frontiers)). A targeted prior-art check of this specific work-budget statement has not been done.

## Setting

The model, work accounting and notation are those of the [tracking-bound note](Thermodynamic%20tracking%20bound.md#model-class): an autonomous symmetric telegraph at rate r; a finite-state bipartite device with local detailed balance and one bath; b = W_tot/(rθ). Fix horizons 0 ≤ h₁ < … < h_n.

- The **capability profile** is (C_{h₁}, …, C_{h_n}), where C_h = E[m_h(Z_t)²] is the normalized MMSE capacity for X_{t−h}.
- For a linear combination target Y = Σ_j a_j X_{t−h_j}, the explained variance Var(E[Y | Z_t]) is the quadratic form aᵀMa at leading order in the coupling. M is the device's **capability operator**; its diagonal is the profile.
- For a single relaxation rate λ, write g(λ) = (f_{h_j}(λ)²/q(λ))_j and φ(λ) = (f_{h_j}(λ))_j/√q(λ), with q and f_h as in the weak-coupling note.

## Weak coupling: capability is a convex hull of single modes

**Proposition (leading order, each fixed device).** For a passive device in the weak-coupling family of the [proposition](Weak-coupling%20retention.md), with relaxation modes λ_k and coupling weights c_k,

    lim_{ε→0} M/b = Σ_k w_k φ(λ_k)φ(λ_k)ᵀ,      w_k = c_k²q(λ_k) / Σ_l c_l²q(λ_l).

In particular, the limiting profile per unit work is Σ_k w_k g(λ_k), a point in the convex hull of the single-mode curve {g(λ)}. Conversely, every finite convex combination is attained to leading order by a product of independent direct bits at rates λ_k, or by a prepared mixture of single bits. The same holds for driven devices with an equilibrium base, by the [driven extension](Weak-coupling%20retention.md), because driving only adds dissipation.

*Proof.* In the proposition's step 2, the first-order device law is p₀[1 + (ε/θ)Σ_k c_k v_k Y^{(k)}_t]. The leading posterior mean of Y is therefore (ε/θ)Σ_k c_k v_k(z)·Σ_j a_j f_{h_j}(λ_k). Orthonormality of the v_k gives aᵀMa = (ε/θ)² Σ_k c_k² (a·f(λ_k))², and b = (ε/θ)² Σ_k c_k² q(λ_k). Dividing gives the formula.

For a product of independent bits with energy −θΣ_i atanh(η_i)s_i x, the uncoupled eigenfunctions include each s_i, with eigenvalue −γ_i, and c_i ∝ atanh η_i. Any nonnegative weights can therefore be realized. For a prepared mixture, C_h, M and b are all branch-weighted averages. ∎

**Consequences.**
1. *Linear objectives favor one compromise timescale.* For any nonnegative weighted sum Σ μ_j C_{h_j}, and more generally any linear functional of M, the best value per unit work is attained by a single mode: max_λ μ·g(λ). A maximum of a linear function over a convex hull lies at an extreme point. At weak coupling, combining mechanisms never helps a fixed weighted average of tasks. The case n = 1 is the retention factor G(rh).
2. *Simultaneous requirements can need several timescales.* For requirements C_{h_j} ≥ α_j b, the least work is a linear program over mode weights, and an optimal design needs at most n distinct rates (Carathéodory). A single mode is strictly worse whenever the requirement points outside the region dominated by the single-mode curve. This happens when the Pareto part of that curve is not concave. In grid computations (`python3 04_Experiments/multi_horizon_check.py` and scratch scripts) the largest single-mode-to-combination work ratios found were:

   | horizons rh | largest work ratio, single mode / best combination | example optimal combination |
   | --- | ---: | --- |
   | 0, 1 | 1.05 | 68% fast mode, 32% mode at λ ≈ 1.5r |
   | 0, 3 | 1.53 | 75% very fast mode (λ → ∞), 25% slow mode at λ ≈ 0.26r |
   | 0, 0.5, 2 | 1.24 | coarse 41-point grid |
   | 0, 1, 3 | 1.47 | coarse 41-point grid |
   | 0.3, 1, 3 | 1.14 | coarse 41-point grid |
   | 1, 3 and 0.3, 2 | none found | the Pareto part of the curve was numerically concave |

   The ratios are maxima over requirement directions. They are floating-point grid values, not certified optima. The 1.53 entry uses fast rates up to 3×10³r; the supremum is approached as λ → ∞.
3. *Future targets add nothing.* C_future(u) = e^{−2ru}C₀ holds device by device ([corollary](Thermodynamic%20tracking%20bound.md#corollaries)), so present-and-future requirements reduce to tracking.
4. *Mixtures and integrated devices coincide at weak coupling.* Both realize the same convex hull. The [gated-memory frontier](Tracking%20and%20activity%20frontiers.md#exact-joint-estimationclassification-region) is the same convexification principle along a different resource axis: time-sharing between a direct bit and an idle state.

## Finite coupling: the advantage grows

Two direct bits, one fast and one slow, observe the same signal; this is a passive device with 4 states. Their exact work and capacities are compared below with the best single direct bit, whose work at given (C₀, C₃) follows from C₀ = η²q², C₃ = η²f₃² and b = qη atanh η. The requirements are C₀ ≥ 0.80·b₀ and C₃ ≥ 0.0702·b₀ (r = 1, h = 3), which is the weak-coupling direction of largest gain.

| b₀ | two-bit design (γ, η), fast; slow | two-bit work b | best single bit b | ratio |
| ---: | --- | ---: | ---: | ---: |
| 0.02 | (328, 0.123); (0.308, 0.155) | 0.0209 | 0.0308 | 1.48 |
| 0.10 | (908, 0.275); (0.261, 0.358) | 0.1053 | 0.1684 | 1.60 |
| 0.30 | (825, 0.48); (0.299, 0.59) | 0.3428 | 0.7929 | 2.31 |

The two-bit designs came from scratch hill-climbing and are not certified optima. The single-bit values are exact up to the rate grid.

**Analytic separation.** No single direct bit meets C₀ ≥ 0.8 and C₃ ≥ 0.05 at **any** work. C₀ = η²q² ≥ 0.8 forces q² > 0.8, that is γ > 8.47r, and there f₃² < 0.0033. Yet a fast bit (γ = 200r, η = 0.95) together with a slow bit (γ = 0.3926r, η = 0.95) meets both requirements at finite work: the script gives C₀ = 0.894, C₃ = 0.058 and b = 2.22. In general, adding a component can only increase every C_h, since the posterior from a larger state is at least as informative. Two mechanisms with different timescales thus achieve capability profiles that no single direct bit achieves at any work.

## What this adds to the unified theory

- **Computational equivalence.** For one-time current-target decisions, every device is equivalent to prepared passive branches ([decision equivalence](Tracking%20and%20activity%20frontiers.md#signed-posterior-laws-and-one-time-decision-equivalence)). Here, at weak coupling, every device is equivalent, per unit work, to a convex combination of single relaxation modes.
- **Specialization versus combination.** The answer depends on the *form of the task specification*, not only on the tasks:
  - a fixed weighted average of horizons favors one compromise timescale;
  - simultaneous requirements favor combined timescales;
  - beyond weak coupling the combination's advantage grows and can become qualitative.
- **Convexification as a common principle.** Time-sharing with a quiet state (activity), mixing relaxation modes (multiple horizons) and prepared branch mixtures (one-time decisions) all generate convex hulls of simple mechanisms. Where the specification is linear, extreme points, which are simple mechanisms, suffice. Where it is a set of constraints, interior combinations can be required.

## Limitations and open questions

- **Comparators.** At finite coupling the comparison is with single *direct bits*, not with every single-timescale device. An ideal RC element has one relaxation rate but graded states, and its unrestricted decoder is not covered here.
- **Activity.** Under an activity budget the conclusion may change. The fast bit's activity is about γ(1−η²q)/2, hundreds of times r in these designs. Joint work–activity–horizon frontiers are not derived.
- **Scope of the operator result.** It is leading order for each fixed device, like the proposition it rests on. It concerns linear targets and explained variance, not binary decisions about combinations such as X_t·X_{t−h}.
- **Missing costs.** Input generation, readout and the cost of building two mechanisms instead of one are excluded.
- **Next questions.**
  - Is the finite-coupling achievable set for two horizons still convex?
  - What is the exact finite-coupling frontier for simultaneous requirements?
  - How does an activity budget trade against the number of timescales?
