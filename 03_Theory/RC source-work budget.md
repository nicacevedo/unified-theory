# RC memory under an ideal source-work budget

**Status:** Conditional analytical example, not a new bound for physical computation or a complete energy–accuracy comparison. This uses the [thermal RC model](RC%20thermal%20fluctuations.md) and its source-work boundary.

## 1. Design choices and budget

Fix temperature T > 0, sampling interval Δ > 0 and input variance σ² > 0. Allow C > 0 and R > 0 to vary, so a = exp(−Δ/(RC)) lies in (0,1). Assume the equilibrium thermal model and one-sample linear readout from the previous note. Define E = Cσ²(1−a), the expected **signed electrical work delivered by the ideal input source per interval** in the stipulated stationary model. Impose E ≤ B for a fixed B > 0.

This budget excludes source waveform generation and recovery, readout, control and bath heat. It is not a bound on total physical energy consumption. We assume no other restrictions on R or C; in particular, arbitrarily extreme component values are allowed by the mathematics. Those assumptions matter for all conclusions below.

## 2. Accuracy for a fixed budget

In the thermal model, η_th = k_B T/(Cσ²). Substituting Cσ² = E/(1−a) into the earlier capacity formula gives, for an integer k ≥ 0,

    C_k(a,E) = (1−a²)a^(2k) E/[E + k_B T(1+a)].

The normalized minimum linear estimation error for the target u_{n−k} is 1 − C_k(a,E). For fixed a, C_k increases strictly with E when the ideal factor is positive; hence the best capacity under E ≤ B uses E = B. This statement concerns only the stipulated source-work budget, not the full system.

For the one-step task k = 1, the best capacity at budget B is the maximum over 0 < a < 1 of

    F_B(a) = (1−a²)a² B/[B + k_B T(1+a)].

It has a unique maximizer in (0,1/√2). To see this, F_B is positive inside the interval and tends to zero at both ends. Its logarithmic derivative is

    d(log F_B)/da = 2/a − 2a/(1−a²) − k_B T/[B+k_B T(1+a)].

This expression is strictly decreasing on (0,1): its derivative is

    −2/a² − 2(1+a²)/(1−a²)² + (k_B T)²/[B+k_B T(1+a)]² < 0,

because the final positive term is less than 1/(1+a)² < 1, while 2/a² > 2. The logarithmic derivative is positive near 0 and negative at 1/√2, so it has exactly one zero in that interval. The zero is the unique maximum.

Intuitively, persistence helps remember a previous input, while excessive persistence mixes older inputs and amplifies the effect of the thermal-noise scale relative to the signal. The budget determines how much capacitance-related signal scale is available within this simplified accounting boundary.

## 3. A target requirement

For a specified required capacity p > 0 and chosen a, let q(a) = (1−a²)a². If p ≥ q(a), no finite E reaches p when T > 0. If 0 < p < q(a), algebra gives the necessary and sufficient bound within this model:

    E ≥ p k_B T(1+a)/[q(a)−p].

This gives a conditional source-work requirement for the chosen a; it does not establish a universal thermodynamic lower bound. The current derivation does not minimize this requirement over a or account for finite-horizon start-up, quantization, measurement power or non-ideal electronics.

## 4. What remains

A physical design comparison would need realistic feasible ranges, an independently justified readout model and a complete accounting of source, control, sensing and bath interactions. A more general task class or longer observation history changes the problem. The analytical formulas use classical linear estimation and equilibrium RC noise, and no originality claim is made; existing literature on estimation and energy–accuracy trade-offs must be reviewed before proposing a research contribution.

**Thermodynamic context:** [Wolpert et al. (2024)](../01_Literature/Wolpert%20et%20al%202024.md) emphasize the role of physical constraints, entropy production and full process boundaries. They do not turn the source-work quantity in this note into a general thermodynamic bound; applying their results to this analog circuit would require additional assumptions and sources.
