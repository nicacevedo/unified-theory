# Energetic and kinetic realizability: equivalent dynamics, imperfect gates and costed communication

**Revision 29 November 2026, base b5ba058.** Same stationary two-telegraph benchmark as S1–S7: each input flips at r/2, theta=k_B T, w=W/(r theta), alpha=A/r. Work is a rate, normalized per correlation time; all reciprocal memory jumps are counted individually. Unless specified, observe the memory directly; source compensation is included, reservoir maintenance/fabrication, preparation and external readout are excluded. The new results (S11–S13) have author proofs and exact rational checks, not a separate referee or established novelty. The local review of 5e3e44e is valuable but its claim that the S3 posterior requires a four-variable energy term is too strong. Its near-equality of H and P is numerical equality with a certified narrow bracket, not exact equality. Neither the ideal separation nor the following constructions rank real substrates.

## 1. General equivalence and physical realizability (S11)

Fix the full stationary bipartite generator, a single bath and all resolved device channels. At each input x, let G_x be the undirected graph of positive reciprocal device channels. Suppose two passive energy assignments E and E' realize their prescribed rate ratios. Their difference Delta(x,z)=E'(x,z)-E(x,z) is constant on each connected component of G_x: each edge fixes E(x,i)-E(x,j)=theta log(k_ij/k_ji), so all differences on a component are fixed; conversely component offsets preserve all ratios. For a graph with parallel channels, each resolved ratio must agree; for any cycle the sum of log ratios must vanish. Connected fixed-input graphs leave only an input-dependent common offset. This is a statement about fixed generators, not the nonuniqueness of all devices with the same posterior.

Stationarity gives E[generator Delta]=0. Its device-edge contribution vanishes because Delta is constant on those components. Therefore the mean input-switch energy increment of Delta is zero. The two passive realizations have identical observed dynamics, capacities, activity and mean **net** source work when the autonomous signal transitions are maintained with appropriately adjusted chemical or other work. They need not have equal gross positive work, peak energy excursions, reservoir chemistry, allowed barrier heights or fabrication cost. The conclusion holds for nonreversible autonomous signals as well; their own maintenance cost is outside this device accounting.

**Design consequence:** for a specified linear family of physically permitted energies E=sum_j c_j psi_j(x,z), passive realization of a fixed generator is a linear feasibility problem in coefficients c_j, with one equality per resolved edge as above. Add coefficient/energy-span bounds as linear inequalities if appropriate. One may minimize gross positive source work over that affine energy family using an LP: for every directed input jump introduce nonnegative y_xy,z>=E(y,z)-E(x,z), minimize sum U_xz Q_xy y_xy,z. This optimizes gross transfers at a fixed generator and prior, not the actual cost of constructing a barrier or recycling energy. Kinetic support, symmetric rate factors sqrt(k_ij k_ji), auxiliary affinities and admissible physical access impose independent restrictions. If changing an energy changes an allowed symmetric barrier factor in the physical technology, the generator may cease to be realizable; that constraint must be included. This linear-algebra characterization is classical detailed balance applied to architecture feasibility, not a new general thermodynamics law.

**S3 counterexample to energetic necessity.** Let e_i=1 if x_i differs from z_i (mismatch bits), and let g=ln(205/39). Use the original S3 rates: at fixed input, only match <-> single mismatch, forward correction 41r, reverse 39r/5. The double mismatch is isolated at fixed x, but the full input-device process is irreducible. Define E_kappa/theta on mismatch states 00,01,10,11 as (-g,0,0,kappa*g). Every real kappa gives exactly the same generator and posterior, all three capacities 1/4, activity 20, net w=g/2. The original E has kappa=0 and contains the four-variable term. At kappa=1,

    E/theta=-(g/2)(x1 z1+x2 z2),

which is purely additive in local input-memory energies. The four-variable stable-state energy is therefore **not necessary**, even for the identical S3 generator and posterior. Joint dependence of kinetic gating remains: bit i's rate is zero when the other bit mismatches. The gauge does not eliminate that dependence. With compensated input flips, the gross positive and returned work rates in units r theta are respectively g(5/8+|kappa|/8) and g(1/8+|kappa|/8); their difference is g/2. Thus the additive realization changes gross fuel use/recovery from 5/8 and 1/8 to 3/4 and 1/4 in units r (chemical affinity theta g, all changed edges compensated). Equal net work is not equal gross supply; a technology unable to recover returned energy may prefer a different landscape.

When all fixed-input memory edges are positive, the relative energies of all four states are fixed by their ratios; the component-offset freedom disappears. The next section constructs a different, fully connected device using additive energies and shows that the strict task separation survives finite kinetic imperfections. It is not a claim that the exact same hard-gate generator can be retained after enabling its absent edges.

## 2. Exact imperfect-gating family (S12)

Use mismatch bits e=(e1,e2). Write u>v>0 for correction and reverse rates in units r when the other mismatch is zero, and multiply **both** rates by leakage epsilon in [0,1] when the other mismatch is one. Input flips still occur at r/2. Energy E/theta=-(g/2)(x1 z1+x2 z2), g=log(u/v), gives local detailed balance on all memory edges including leaked ones. There is no auxiliary memory fuel. A compensated source flip consumes or returns chemical free energy theta g according to its sign; its net mean work is counted. Symmetric gating can be represented by transition-state energies: for a fixed reciprocal edge raise its common barrier by theta log(1/epsilon), assuming equal prefactors. This is a barrier contrast, not a claim of that much energy dissipated per jump. Constructing a remotely dependent barrier is a physical requirement; its cost is not deduced from the CTMC.

Set

    t=(1/2+v)/(1/2+u),
    h=(1/2+epsilon*v)/(1/2+epsilon*u),
    N=1+2t+th.

In mismatch coordinates the combined input/memory flip chain is reversible: the two edge ratios away from the match are t and h, and the products on the two paths to the double mismatch agree. Its stationary probabilities are (1,t,t,th)/N. The full joint law has those probabilities divided by four for each corresponding input/output pair, by sign-shift symmetry and uniqueness. Z is uniform and the posterior has coefficients a,b,c times the corresponding output signs, where

    a=b=(1-th)/N,
    c=(1-2t+th)/N.
    C1=C2=a^2, C12=c^2,
    alpha=[2v+2t(u+epsilon*v)+2th*epsilon*u]/N,
    w=a log(u/v).

The last identity follows because each input bit flip changes energy by ±theta g, with alignment expectation a and rate r/2. Gross source rates are g(1+a)/2 and g(1-a)/2. The input/device process is driven by the compensated input, even though the fixed-input memory has detailed balance with additive energies.

**Mechanism:** c-a^2=4t(h-t)/N^2. With u>v, epsilon<1 gives h>t and positive conditional mismatch covariance. At epsilon=1 the independent local chain is recovered, h=t, c=a^2. At epsilon=0, h=1 and c=a. At fixed u,v, increasing epsilon decreases h, increases a and decreases c (different tasks trade off). This is not an equilibrium interaction: at fixed x and positive epsilon, the memory's equilibrium law is product. The non-product *driven stationary posterior* comes from kinetic selectivity and finite input changes. No simultaneous multi-bit memory jump is used.

**Exact inverse-design frontier within this family.** Specify an orbit by 0<t<1, t<=h<=1. Let rho=v/u=exp(-g). Every such orbit with finite positive rates has 0<rho<t and the required rates are

    u=(1-t)/(2(t-rho)), v=rho*u,
    u1=epsilon*u=(1-h)/(2(h-rho)), v1=rho*u1,
    epsilon(rho)=(1-h)(t-rho)/[(1-t)(h-rho)],
    alpha(rho)=[(1-t)(t+rho)/(t-rho)
                  +t(1-h)(h+rho)/(h-rho)]/N,
    w(rho)=a log(1/rho).

At h=1 use u1=v1=0; at h=t the gates are absent (epsilon=1). Necessity follows by solving the two edge ratios, and sufficiency by the forward construction. alpha is strictly increasing from a to infinity for rho from 0 to t; work decreases strictly. For a finite activity budget alpha_max>a, unique rho_A solves alpha(rho_A)=alpha_max. If a positive leakage floor epsilon_min (finite selectivity) is imposed, require epsilon(rho)>=epsilon_min; when t<h<1 this is a decreasing function of rho, from (1-h)t/[(1-t)h] to zero. The feasible maximum rho is the smaller of rho_A and the unique leakage boundary (if it exists). If the floor is at or above the limit at rho=0 no finite-work realization exists; if h=1 only zero leakage is allowed; h=t permits any floor <=1. This is an exact fixed-posterior resource frontier in this symmetric additive-energy family, not all interacting memory. For work-only optimization without leakage floor, inf w=a log(1/t) as rho tends to t; alpha diverges and for t<h<1 leakage tends to zero. Thus the kinetic constraint and rate budget cannot be silently discarded in that limit. For the exact S3 orbit h=1, positive leakage cannot preserve that orbit in this family; performance inequalities rather than exact posterior equality are the proper robustness target.

**Strict separation with all rates positive.** Set u=38, v=71/10, epsilon=1/1000. Then

    C1=C2=0.265086349228784...,
    C12=0.250521885441619...,
    alpha=18.48320337546145...,
    w=0.863682217816616... < 0.865 < 0.8762675.

These are finite, irreducible fixed-input memory dynamics with additive stable-state energy. All three quarter-capacity demands and alpha<=20 are met with slack. The work inequality is exact by rational log-series enclosure; the hybrid lower bound is S7' of the review. More strongly the entire range 0<=epsilon<=1/1000 with these same u,v satisfies the demands and w<0.865, alpha<20: h decreases monotonically, a increases and c decreases; evaluate their adverse endpoints. Bound the activity numerator at epsilon_max with h<=1 and denominator at h_min. The verifier checks these rational inequalities and the full positive-rate 16-state generator's stationarity and local detailed balance. Under an equal-prefactor barrier model epsilon=1/1000 corresponds to a finite barrier contrast ln(1000)≈6.91 in theta units. The margin for *additive, unchanged-performance* extra costs versus the S7' lower bound is at least 0.0112675 (actual witness margin ≈0.0125853), not the original hard-gate margin 0.0465433. No claim that this leakage threshold is necessary or maximal.

## 3. Explicit delayed/noisy flag channel (S13)

The earlier mismatch-flag implementation was an exact re-description of S3, not a distinct architecture. To make a genuinely different physical mechanism, introduce two extra flag bits f_i∈{±1} and alignment m_i=x_i z_i∈{±1}. Each flag tracks m_i via reciprocal flips at rate r mu(1-beta f_i m_i)/2, 0<=beta<1, mu>0. Base memory correction/reverse rates u,v as above are multiplied by 1 if the remote flag f_j=+1, epsilon_0 otherwise (0<=epsilon_0<=1). The actual remote mismatch is not used by the memory. Assume the flag state can be directly coupled to the remote transition barrier; further signal propagation circuitry is not modeled. At fixed flags the memory energy part is additive. Total effective energy is

    E/theta=-(g/2)sum_i m_i - h_f sum_i f_i m_i,
    g=log(u/v), h_f=atanh(beta).

Flag flips are passive. On every memory transition add resolved auxiliary work equal to its change in the flag interaction energy; on input flips supply the full change of E. Then the original specified memory ratios and autonomous input rates are locally detailed balanced with these compensated reservoirs. This accounting is essential because f_i tracks a quantity altered by both input and memory flips. This is not a fully passive memory+flags device, nor a bound for all communication technologies.

The full 64-state generator reduces by sign shifts to the 16-state chain on (m,f). Obtain its stationary law by a finite linear system; no adiabatic approximation is needed for finite mu. Let a_i=E m_i and c=E m1 m2. Observing Z alone gives capacities a_i²,c², by symmetry, and

    w_total = (g/2)sum_i a_i + h_f mu sum_i [beta-E(f_i m_i)].
    alpha_total = alpha_memory + (mu/2)sum_i[1-beta E(f_i m_i)].

The work identity follows from stationarity of the flag energy and its passive heat: non-flag transitions change flag energy and are compensated; their summed work equals the heat delivered by flag transitions. A flag's correlation obeys the exact balance

    mu[beta-E(f_i m_i)] = 2 E[f_i m_i(1/2+k_i(m,f))],

where k_i is the normalized memory-flip rate. This holds even with feedback through flags. Do not assume the flag contribution is always positive term by term for arbitrary feedback.

**Fast flag limit, fixed beta<1 and fixed memory rates.** The fast flag chain at fixed m has unique product equilibrium E[f_i|m]=beta m_i. Finite-state generator averaging (take stationary limit points, fast equation forces conditional equilibrium, projected slow balance gives the unique averaged chain) yields exactly the kinetic family of §2 with active and inactive multipliers

    b_plus=(1+beta)/2+epsilon_0(1-beta)/2,
    b_minus=(1-beta)/2+epsilon_0(1+beta)/2.
    u_eff=b_plus*u, v_eff=b_plus*v, epsilon_eff=b_minus/b_plus.

In particular epsilon_eff >=(1-beta)/(1+beta). By the correlation balance, extra flag work tends to 2 h_f beta (1+alpha_memory), and the flag-jump activity grows with mu for beta<1. To approach hard gating through this architecture with a sequential limit mu->infinity then beta->1, even if memory rates are adjusted to keep finite nonzero effective activity, work diverges with h_f. Achieving epsilon_eff<=1/1000 with epsilon_0=0 needs beta>=999/1001. This is a speed/fidelity/work trade-off of the explicit flag tracker, **not** a universal bound on distributed computation or even on all flags at finite mu.

**Finite exact example:** beta=499/500, mu=10^6, epsilon_0=0, u=38*2/(1+beta), v=(71/10)*2/(1+beta). The reduced stationary law is solved by exact rational arithmetic. The observed memory capacities are C1=C2≈0.2650065, C12≈0.2505502; alpha_memory≈18.48223, flag activity≈4015.4035, memory work≈0.86355, extra flag work >134 (≈134.28374). It meets accuracy and memory-only activity, but fails the original total activity/work budget by a wide margin. This is an explicit illustration of the cost of one attempted replacement, not a failure proof for the optimized finite-flag family. The memory parameters are intentionally chosen to approximate the soft-gate design, not to minimize total cost. Optimization of the entire finite-flag family is open, and an implementation that communicates only on events or physically realizes a passive gated transition may be much cheaper. Do not chase a preferred architecture.

## 4. Physical interpretation, prior art and stopping condition

The kinetic-vs-energetic distinction itself is established: see Ritort and Sollich, [Glassy dynamics of kinetically constrained models (2003)](https://arxiv.org/abs/cond-mat/0210382), especially the noninteracting equilibrium with neighbor-facilitated dynamics; Owen, Gingrich and Horowitz, [Universal thermodynamic bounds on nonequilibrium response with biochemical applications (2020)](https://doi.org/10.1103/PhysRevX.10.011066), symmetric barrier perturbations and cycle forces; and Horowitz and Esposito, [Thermodynamics with continuous information flow (2014)](https://doi.org/10.1103/PhysRevX.4.031015), information vs energy-mediated coupling. Relevant abstracts and passages were consulted; no exhaustive full-text comparison. The present result is the exact two-input task/resource realization and certificate, not the general idea of kinetic facilitation, gauge freedom or thermodynamic feedback.

The research now distinguishes stable-state energetic interactions, symmetric kinetic constraints, physical information access, gross vs net transfers, and actual realization cost. These are separate design coordinates. A chosen posterior need not identify a unique physical realization; an allowed energy family alone does not specify the kinetics. Kinetic gating with additive energies is a concrete alternative to a four-body stable-state energy; the physical cost of implementing its conditional barriers in a specific technology is not determined by a rate matrix. The flags are one explicit compensating network, not proof of the cheapest channel. The [matched readout note](Matched%20readout%20and%20architectural%20reversal.md) addresses the other major open comparison at a fixed observation boundary. A substrate ranking now requires additional technology-specific admissible interaction/barrier, propagation, supply recovery and lifecycle assumptions, or a new theorem covering those assumptions. Do not invent a cost.

**Reproduce:** python 04_Experiments/certify_interfaces.py (Python 3.9+, SymPy and NumPy). Exact stationarity/energy/flux and rational logarithm assertions passed, including the 16-state flag calculation. The new author proofs and certificate need separate review.
