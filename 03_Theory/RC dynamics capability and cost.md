# An ideal RC circuit: dynamics, memory and cost

**Question:** How can one simple physical mechanism be connected to a task-specific capability and a bounded part of its resource cost? This is a theoretical worked example, not a new result, measured device performance or a comparison showing physical advantage.

**Sources:** [Stanford EE152 class notes, §§I.1–I.2](https://web.stanford.edu/class/ee152/resources/main020312.pdf) give the ideal RC equation and capacitor energy; [Dambre et al.](../01_Literature/Dambre%20et%20al%202012.md) motivate the squared-error capacity measure. The derivations below are for the explicitly stated model, not results attributed to either source.

## 1. Physical system and representation

An ideal voltage source drives a resistor R > 0 in series with a capacitor C > 0 to ground. The input voltage u(t) is held constant for intervals of duration Δ > 0. The capacitor voltage v(t) is read at the end of each interval by an ideal, non-loading observer. Between interval boundaries, Kirchhoff's and Ohm's laws give

    RC dv/dt = u(t) − v(t).

Let u_n be the constant input during interval n, x_n the output voltage at its end, and a = exp(−Δ/(RC)). Then 0 < a < 1 and

    x_n = a x_{n−1} + (1−a)u_n.

The ideal resistor and capacitor are a physical interpretation of the mathematical model. Calling x a representation of an input history additionally requires a chosen encoding, observation and task. No claim is made that the bare circuit alone settles the philosophical definition of computation.

## 2. Task and assumptions

Assume u_n are independent, identically distributed, zero-mean voltages with variance σ² > 0, and that the stable recurrence has reached its stationary regime. Its state is

    x_n = (1−a) Σ_{j=0}^∞ a^j u_{n−j},
    Var(x_n) = σ² (1−a)/(1+a).

For each integer k ≥ 0, the task is to estimate u_{n−k} from the **single** current sample x_n using a real-valued linear readout w x_n. The loss is population expected squared error, normalized by σ². The optimal coefficient is Cov(x_n,u_{n−k})/Var(x_n), giving the task capacity

    C_k = 1 − min_w E[(w x_n − u_{n−k})²]/σ²
        = (1−a²)a^{2k}.

Here C_k is dimensionless and distinct from capacitance C. This is the linear-readout normalized mean-square reconstruction measure used in the spirit of Dambre et al.; its notation and assumptions are explicit here. The input history is i.i.d.; a different distribution, correlation structure, readout, noise model or training constraint can change the result.

**Derivation:** Independence yields Cov(x_n,u_{n−k}) = (1−a)a^k σ². Minimizing the quadratic expected error yields capacity Cov²/(Var(x_n)σ²), which simplifies to the expression above. The sum over all k ≥ 0 is 1 for every 0 < a < 1: one scalar state has one unit of total linear memory capacity across this particular orthogonal family. This equality is an ideal population result, not a guarantee about finite samples or total nonlinear capacity in a physical circuit.

## 3. Task-dependent suitability

For the current-input task k = 0, C₀ = 1−a²: it decreases as a increases. For the one-step-memory task k = 1, C₁ = (1−a²)a²: it is maximized at a² = 1/2, where C₁ = 1/4. The limiting cases a → 0 or a → 1 make C₁ approach 0. At this one-step optimum, a = 1/√2 and RC = Δ/ln(√2).

Intuition: too little persistence loses the previous input; too much persistence mixes it with older inputs. The preferred time constant depends on the task and the permitted readout. Maximizing one capability need not maximize another, and this model does not establish a globally optimal computer.

## 4. A defined part of the energy cost

Within one interval, with source voltage u_n and starting capacitor voltage x_{n−1}, the resistor dissipates

    E_R,n = (C/2)(u_n − x_{n−1})²(1−a²) joules.

This follows by integrating i(t)²R over that interval; the initial voltage difference decays exponentially. In stationarity, u_n is independent of x_{n−1}, so the **expected** resistor dissipation per interval is

    E[E_R,n] = C σ²(1−a) joules.

This quantity is neither total source energy nor total system energy: capacitor stored energy changes, and real driving, initialization, clocking, readout, noise suppression and later resetting may consume or recover energy. No reset is included in the stationary model. Expected energy is not a worst-case or lifetime bound. Fixed R, C, Δ and input statistics are assumed; varying a by changing one physical parameter can alter other costs.

The memory optimum above also minimizes neither this resistor dissipation nor overall energy by itself. For fixed C, σ² and Δ, this modeled dissipation decreases with a, but a → 1 makes the one-step capacity vanish. This is a conditional task–cost relationship inside the stated ideal model, not an empirical Pareto frontier.

## 5. Limits and next questions

The ideal source, noiseless circuit, exact component values, infinite stationary history and non-loading exact readout are strong assumptions. Realistic inference requires source and readout models, thermal and other noise, component tolerances, sample duration, initialization and a complete accounting boundary. A larger time constant may make correlations small in absolute voltage while the ideal formula permits arbitrarily precise rescaling; readout noise can therefore change the apparent optimum.

Next: introduce a stated readout-noise model and derive its effect on task error, then compare physical energy and accuracy only with explicit, common assumptions. Check whether that observation and its formulas already appear in the reservoir and noisy-circuit literature before suggesting any contribution.

**Follow-up:** [RC memory with noisy readout](RC%20readout%20noise%20and%20memory.md) specifies additive measurement noise and derives its effect on linear memory. That model makes the earlier exact-readout assumption explicit and does not estimate the readout's physical energy cost.
