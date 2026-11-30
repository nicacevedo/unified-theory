# Explicit interaction and source accounting

**29 November 2026.** A physical-model refinement of S3/S6–S7, within finite-state stochastic thermodynamics and ideal chemostats. It is more than assigning an overhead number: it specifies state free energies, resolved reactions, local detailed balance, source back-action compensation, exact fuel flux and a finite readout mechanism. It is not a fabricated electrical or molecular device, and does not establish a complete substrate ranking.

## 1. Chemical source and joint device (S9a)

Take one molecule/complex in 16 configurations S_(x,z), x,z in {−1,+1}². Its standard effective free energy is E(x,z)=−theta g 1{x=z}, g=ln(205/39). This is equivalent to the pair and four-variable interaction expansion in the earlier note; it does not require independent physical spins. The signal is the x label, memory the z label. There is exactly one molecule, coupled to a common bath and two ideal chemostats F,P with chemical potential difference theta g. Reaction rate constants include their fixed activities.

At each fixed x, include reciprocal unimolecular reactions only between matched z=x and each single-coordinate mismatch. Rates from mismatch to match 41r, reverse (39/5)r. Their ratio is exp(g) and matches local detailed balance with no fuel. All other device edges absent. The reaction graph and energy landscape are specified, not controlled by an uncharged external switching schedule.

For each single-coordinate input flip x->x' at fixed z:
- if it leaves the match, use S_(x,z)+F ⇌ S_(x',z)+P with effective forward and reverse rate r/2;
- if it enters the match, use the reverse of that reaction (no duplicate channel);
- if neither endpoint matches, use a reciprocal unimolecular reaction with rate r/2 in both directions.

The matching energy increase on leaving is theta g, compensated exactly by consuming one F and producing one P. Local detailed balance is log(k_+/k_−)=(mu_F−mu_P−Delta E)/theta=0. Reverse recovers fuel. Equal rates in both directions are thus physically supported by reservoir work rather than an unexplained ideal force. Each input bit flips at r/2 independent of z, so the joint signal remains autonomous by construction; the memory would exert back-action on an undriven source with the same interaction. Without compensation, the unequal-energy source edges cannot be symmetric at one temperature.

The stationary mass is 5/32 for matched configurations and 1/32 otherwise. Gross fuel consumption at source edges is 5r/8; gross reverse synthesis r/8; net r/2. Hence

    W_chemical/(r theta)=g/2=0.5 ln 5+atanh(1/40).
    A_device/r=20.

All chemical work is now counted at the source channel; do not add the earlier signal-switch work again. The stationary bath dissipation equals the net chemical work, and the source transition heat term is zero (the chemical free energy changes the configuration free energy exactly). This is a valid thermodynamic reaction-network realization with ideal reservoirs. The cost of maintaining ideal concentrations, synthesis/fabrication of the complex, its actual rate constants, and any observation beyond its physical state are not established. Effective free energies may include internal entropy; heat statements here use the effective-state local-detailed-balance convention (reservoir entropy production). The state labels are chemically distinguishable configurations; arbitrary abstract reactions are a modeling assumption, not a specified actual chemical synthesis. A chemically realizable transition network with physically separated external signal and memory may impose additional access and kinetic constraints. An explicit elementary-reaction construction with chemostats is standard stochastic thermodynamics, not a novelty claim. See Rao & Esposito, [Nonequilibrium Thermodynamics of Chemical Reaction Networks](https://doi.org/10.1103/PhysRevX.6.041064) and Esposito, [Open questions on nonequilibrium thermodynamics of chemical reaction networks](https://doi.org/10.1038/s42004-020-00344-7) for local detailed balance and chemostat boundaries. Targeted relevant descriptions were checked; not a full novelty review.

**Communication equivalence at the ideal boundary.** Represent z as two local memory bits. At site i, compute the local mismatch m_i=1{x_i != z_i}. To implement S3 update site i only when the other mismatch flag m_j=0. If m_i=1, flip at 41r; if m_i=0, flip at 39r/5. This exactly reproduces the S3 generator. Thus instantaneous bidirectional exchange of one mismatch flag per site, together with the corresponding interaction energy (or explicitly accounted auxiliary work implementing its ratios), suffices. This is an algebraic implementation by an interconnection, not a zero-cost physical communication protocol. Access to the other's *memory state alone* is not the same as access to its mismatch. A separable local energy landscape without the necessary interaction would require different chemical work assignments. At finite communication delay/noise, the update law changes; one cannot treat the true remote flag as a free control input. No universal lower bound against communicating architectures is possible in a class admitting this exact free interconnection. The relevant resource is the physical availability, precision, speed and cost of the interaction/communication.

## 2. Common-refresh thermal register: a physically accounted comparator (S9b)

The previous ideal periodic digital benchmark has an unspecified perfect acquisition and clock. A more controlled alternative is a two-bit register Z updated at common Poisson refresh rate lambda, without an observable age. When a refresh occurs, draw Z' with product law

    nu_x(z')= product_i (1+eta_i x_i z'_i)/2,  0<=eta_i<1.

For fixed x, actual transition rates are k_x(z,z')=lambda nu_x(z') for z'!=z. This is a finite autonomous jump model: the Poisson redraw is a convenient representation of the generator, not a separately supplied free clock. Null events do not count as physical transitions; a real implementation of repeated attempts may consume extra resources. Detailed balance holds with E(x,z)/theta=−sum_i atanh(eta_i) x_i z_i. Explicit source reactions on each input-flip edge with chemical affinity Delta E and symmetric rates r/2 realize the same autonomous input convention as §1. Device transitions passive. This defines a common-clock-like thermal register, not a CMOS gate-level implementation; joint register changes may require extra hardware and activity in a specific substrate.

For L=lambda/r, the last refresh age is exponential independent of the input, giving exact correlations

    a_i=eta_i L/(L+1), c=eta1 eta2 L/(L+2),
    C_i=a_i², C12=c²,
    w=sum_i a_i atanh(eta_i),
    alpha=L(3-eta1 a1-eta2 a2-eta1 eta2 c)/4.

The output is uniform by sign invariance and the posterior means are its characters times these correlations. The same formulas follow by applying the stationary generator to input/output character products. The activity counts every resolved change of the whole register as one jump; counting logical bit changes instead gives sum_i L(1-eta_i a_i)/2, not the same resource. Work is the source compensation on input flips and equals stationary dissipation.

Put u_i=eta_i a_i. Then w>=F(u1)+F(u2), C_i<=u_i, C12<=u1 u2 because L/(L+2)<=L/(L+1). Thus even this **correlated** refresh-register family and all its visible prepared mixtures are dominated for work-only task capacities by static local atoms. The S7 work lower bound 0.86 applies; the integrated witness separates it under the same modeled work/activity budgets. This is stronger than comparing with independent local sensors alone; shared age correlations do not remove the disadvantage in this specific register model. It does not constrain general digital computation, adaptive sampling, age-aware decoding, explicit feedback/communication, or other clocked protocols. The earlier periodic digital formulas remain a useful conditional comparator, not contradicted by this theorem. A perfect periodically clocked register need not be realizable in this class.

## 3. Explicit finite readout and reuse (S10)

Treat the physical output state as insufficient for a downstream task unless its interface is modeled. Generalize the integrated witness to confidence 0<s<1, alpha>s. Its matched posterior probability is (1+3s)/4 and each other probability (1-s)/4; its three capacities are s². For each x, the same two reciprocal memory edges have rates

    mismatch -> match: r (alpha+s)/(1-s)
    match -> mismatch: r (alpha-s)/(1+3s).

Stationary masses are (1+3s)/16 matched and (1-s)/16 otherwise. Work and activity are

    w_Z=s log((1+3s)/(1-s))+2s atanh(s/alpha),   A_Z/r=alpha.

The energy depth g_Z=log((alpha+s)(1+3s)/((alpha-s)(1-s))). The source construction of §1 gives net fuel current r s with chemical potential difference theta g_Z. This agrees with the posterior frontier.

Add a four-state readout register R, updated at rate lambda to the conditional law

    nu_z(v)=(1-beta)/4+beta 1{v=z}, 0<=beta<1.

Its energy is E_read(z,v)=−theta g_R 1{v=z}, g_R=log((1+3beta)/(1-beta)). Actual rates are lambda nu_z(v') for v'!=v. This is passive at fixed z. To preserve the original Z rates despite back-action from R, resolve each Z transition with reservoir work equal to the change in E_read, using chemostats with chemical potential difference theta g_R (reverse recovers it; zero changes need none). X transitions do not change E_read. The original (X,Z) marginal dynamics are exactly preserved. The readout has finite thermal error and relaxation time. There is no free reset: the old R is reused at each transition, and its outgoing work/heat included. A prepared initial state and final teardown over a finite service lifetime remain separate; in stationary indefinite operation they do not recur per transition.

Final decoder observes R only. Since X is autonomous and each target character decays at rate k_i r, conditional expectation of the future input given the past X gives

    C_i(R)=[s beta L/(L+k_i)]²,    k=(1,1,2), L=lambda/r.

Thus copying the nominal s=1/2 benchmark with any finite imperfect readout loses feasibility at the original three demands. The designer must reoptimize s and the readout, not merely add overhead to an unchanged capacity.

For exact resource accounting let Q be the generator of (X,Z), pi its stationary law, and

    H=lambda ∫_0^∞ exp(−lambda t) Pr(Z_t=Z_0) dt
     =sum_(i,j with z_i=z_j) pi_i [lambda (lambda I−Q)^(-1)]_ij.

The exponential-age refresh representation gives P_match=(1-beta)/4+beta H. Expected readout heat (in effective-state units) is lambda theta g_R(P_eq_match−P_match)=lambda theta g_R beta(1−H). Stationarity balances this with source compensation on Z transitions. Hence

    w_total=w_Z+L g_R beta(1−H),
    alpha_total=alpha+L[1−(1−beta)/4−beta P_match].

The expressions include readout resource consumption, state correlations and finite retention/reuse; no extra copy work is charged twice. For fixed original generator, lambda(1−H)→A_Z as lambda→infinity (first-order short-time probability of a Z jump). In the simultaneous high-fidelity, fast-copy limit beta→1, g_R diverges: making this readout nearly transparent is not physically free. This is a property of this continuously tracking readout, not a lower bound for every possible measurement protocol.

**Example:** s=3/5, alpha=20, beta=19/20, L=20. Exact rational resolvent H=135640625649/183944333276≈0.7374004; C1=C2≈0.294694, C12≈0.268512 (all demands met). w_Z≈1.203557, additional readout work≈21.672949, total≈22.876506. This intentionally simple extra observer is costly, so the ideal work gap alone cannot justify its inclusion. This is NOT a demonstrated reversal of the architectural ranking: competing designs must have their own readout and source modeled under the same final observation interface. It illustrates that complete costs and altered performance can dominate the ideal margin. A physical application may use the original state directly, a different query-based detector, or an efficient alternative coupling. Its interface must be defined rather than assuming this extra register is mandatory.

## 4. What can now be compared

The original model comparison at direct state observation is an exact statement about ideal chemical free-energy supply, not about an externally free signal source. For H/P/shared-refresh families, the lower certificate 0.86 improves the sufficient additive-cost margin to 0.86−0.8297241665≈0.0302758335 (per correlation-time unit in theta units). This only applies if extra costs are additive, comparable, nonoverlapping and do not change the capacities. The finite-readout example shows explicitly why that last condition matters.

| Comparison | What is known | What is missing |
| --- | --- | --- |
| J vs P/H | Rigorous separation of specified ideal classes, including mixtures | Full implementation/observation costs; arbitrary communicating architecture |
| J vs shared thermal register | Rigorous work-only separation at direct-state interface | Concrete acquisition/logic/readout hardware |
| J vs communicating local memory | Exact equivalence with instantaneous mismatch exchange and admissible interaction | Cost, speed, error and physical availability of flags and coupling |
| J plus physical readout | Exact stochastic model and stationary resource formulas | Matched readout for alternatives; choice of task/service interface |
| Conventional periodic digital | Analytical ideal phase-blind capacity benchmark | Physical transduction, clock, logic, reset and query costs; explicit material/device technology |

The highest-value unresolved *physical* comparison is now a finite-rate communicating architecture or matched source/transducer/readout specification whose resource constraints are physically justified, not simply an arbitrary numeric overhead. This requires choosing actual component mechanisms or modeling assumptions and deriving comparable costs. Do not claim a substrate winner from the chemical-state construction. The [exact certificate script](../04_Experiments/certify_hybrid.py) independently checks rational source flux and shared-register stationarity and the readout resolvent. Mathematical claims await a separate referee.

**Subsequent correction and extension:** [Energetic and kinetic realizability](Energetic%20and%20kinetic%20realizability.md) gives an identical additive-energy realization of S3, different gross fuel fluxes and a strictly separating positive-leakage witness. A finite flag channel explicitly counts its state, compensation and jumps; the earlier instantaneous flags are a re-description only. [Matched readout](Matched%20readout%20and%20architectural%20reversal.md) fixes one four-state readout for all branches and proves P0 beats all J0 symmetric hard-gated orbit mixtures, not unrestricted J. The fast readout limit for fixed upstream dynamics is not uniform over varying generators. Earlier readout examples are feasible, not optimal. Prepared visible branches are not physical duty cycling.
