# RC memory with equilibrium thermal fluctuations

**Question:** How does a physically motivated noise model change the ideal RC memory example? This is an analytical illustration using standard ideal-circuit and equilibrium assumptions, not a measurement or a new result.

**Sources:** [University of Illinois, stochastic-systems notes, Lectures 15–18](https://courses.grainger.illinois.edu/ece498mr/sp2017/notes/lec15161718.pdf), discuss ideal Johnson–Nyquist noise and the equilibrium RC circuit; [Stanford EE152 notes](https://web.stanford.edu/class/ee152/resources/main020312.pdf) give the deterministic RC dynamics. The task calculation below uses the same linear-estimation setup as [the prior note](RC%20readout%20noise%20and%20memory.md).

## 1. Model

Take the same ideal circuit, sample period Δ, capacitance C, resistance R and independent zero-mean input voltages u_n with variance σ² > 0. Assume an ideal zero-impedance input source and a resistor in equilibrium with a classical thermal bath at fixed absolute temperature T > 0. The source inputs and thermal fluctuations are independent; components and bath are time-invariant. In the classical ideal RC noise model, the stationary thermal voltage across the capacitor has variance

    Var(z_n) = k_B T / C,

where k_B is Boltzmann's constant. This equilibrium result assumes the relevant classical noise approximation and ideal bandwidth/model; it is not a statement that every measurement chain has this noise alone.

Because the circuit is linear, write the sampled voltage as y_n = x_n + z_n. The signal component satisfies x_n = a x_{n−1} + (1−a)u_n with a = exp(−Δ/(RC)); z_n is the zero-input thermal component. In the stationary ideal model, its sampled autocovariance is

    Cov(z_n,z_{n−m}) = (k_B T/C) a^|m|.

Equivalently, z_n = a z_{n−1} + ε_n, where ideal white-noise innovations ε_n have variance (k_B T/C)(1−a²). This temporal correlation matters: thermal circuit noise is not the independent-in-time measurement noise postulated previously. The formula follows from filtering ideal white Johnson noise through the RC response; it assumes stationary operation and independent innovations.

## 2. One-sample task

Estimate u_{n−k} from **only** y_n using a linear readout and normalized population mean squared error, as in the prior note. At a single sample, z_n is independent of the input history and has variance k_B T/C. Therefore the previous formula applies to this restricted task after setting

    η_th = k_B T / (C σ²),
    C_k^thermal = (1−a²)a^(2k) (1−a)/[(1−a)+η_th(1+a)].

This is a single-time marginal comparison. It does not make the thermal-noise process equivalent to independent readout noise for multi-sample inference, feedback, noise averaging or any other temporal task. Additional instrument noise and loading are excluded.

For fixed C, σ², T and Δ, varying R changes a while η_th stays fixed in this ideal model. Thus the prior argument that the one-step optimum is below 1/√2 applies under these conditions. If C changes, η_th changes too, so it is invalid to reuse that fixed-η conclusion without re-optimizing.

## 3. What can be said about energy

The ideal deterministic signal component's expected resistor dissipation remains C σ²(1−a) per interval. It is the signal-only contribution for the deterministic response, not the total dissipation of the noisy circuit. Thermal fluctuations exchange energy with the bath, and ideal white-noise power accounting requires care; do not add k_B T/C as an energy cost or treat voltage variance as energy.

For a more direct source-boundary quantity, take positive work as electrical work delivered by the input source to the ideal series circuit. For a constant u_n during an interval, the sample-path source work is W_n = C u_n (y_n − y_{n−1}). With the stipulated independence and stationary zero-mean noise,

    E[W_n] = C σ²(1−a).

This is an expected **signed** input-source work under the stated idealization; it excludes the energy used to produce or recover that waveform, any heat bath exchange, and all measurement/control overhead. It is not total energy consumption or a worst-case bound. Its equality to the deterministic signal-only dissipation follows here from stationary signal energy balance, not from a general identification of work and heat.

## 4. Implications and limits

The physical mechanism provides a specific noise scale and time correlation, but it does not eliminate the need to state the representation, task and boundaries. Larger C lowers the ideal equilibrium voltage-noise variance, while also changing signal-energy scales and, at fixed R, the time constant. Such changes are coupled; no energy–accuracy optimum follows without specifying what can vary and what other costs are included.

Next: formulate an analytically bounded design comparison for one fixed task and one explicit resource boundary. Distinguish a result about the ideal source work from an empirical claim about complete device energy. Check whether standard detection, estimation or thermodynamic results already cover the comparison.
