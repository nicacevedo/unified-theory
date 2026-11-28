# RC observation timing and an explicit cost model

**Status:** A simple accounting example, not a physical lower bound. It refines the [observation-history calculation](RC%20observation%20history.md), which assumes ideal access to voltage samples. See [Sagawa and Ueda (2009)](../01_Literature/Sagawa%20and%20Ueda%202009.md) for why the cost of a physical measurement and memory cycle depends on the model and protocol.

## Task and alternatives

At time n, estimate u_{n−1} in the stationary thermal RC model with fixed R, C, Δ, T and input statistics. Two alternatives are:

- **Late:** Observe y_n and apply the optimal one-sample linear readout.
- **Early and retain:** Observe y_{n−1}, retain it until time n, then apply the optimal linear readout.

The earlier [two-observation analysis](RC%20observation%20history.md) shows that, with the assumed dynamics and noise, the optimal linear coefficient on y_n is zero once y_{n−1} is available. Thus the benefit comes from the earlier observation. The optimal estimator does not require both samples; acquiring y_n as well cannot improve this particular ideal linear estimate.

Let C_late and C_early denote the corresponding normalized error reductions. The prior calculation gives C_early = C_late/a² > C_late for 0 < a < 1. This assumes the earlier value is retained perfectly without disturbing the circuit. Finite-precision or noisy storage can change the comparison.

## A hypothetical incremental cost

Suppose both alternatives share the same fixed circuit and the same expected signed input-source work E_src per interval. Suppose the late protocol has a stipulated expected observation-and-processing cost m_late ≥ 0, and the early-and-retain protocol has cost m_early ≥ 0 over the same declared interval. For this illustrative model only, let the declared cost be the additive accounting quantity

    E_late  = E_src + m_late,
    E_early = E_src + m_early.

These numbers are assumptions; the m values must include whatever measurement, storage, processing and reset operations are relevant to the chosen boundary. They are not derived from k_B T or from the information capacity.

If m_early ≤ m_late, early-and-retain has lower expected task error and no higher declared cost. If m_early > m_late, it has lower error but higher declared cost: under an upper bound B, both protocols are feasible when B ≥ E_early, only late is feasible when E_late ≤ B < E_early, and neither is feasible when B < E_late. These statements compare only these two stipulated protocols; they establish no global Pareto frontier.

If E_src is signed work and m values are actual consumption, summing them is meaningful only if the accounting convention consistently tracks work recovery and all terms use the same boundary and sign convention. It does not automatically represent wall-plug energy or dissipated heat.

## What would make this physical

Specify an actual non-loading sampling/readout mechanism; finite precision and noise; how the stored value survives until use; the probability distribution of memory states; initialization and reuse/reset; and the work, heat and source boundaries. Derive or source costs for that particular protocol. If sampling alters the circuit, recalculate its dynamics and task error rather than adding a cost to the old formula. No universal energy-per-sample or energy-per-bit claim follows from the present model.
