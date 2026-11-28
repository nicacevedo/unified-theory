# One thermodynamic implementation of the molecular switch

**Question:** What work can be assigned to the [bounded-input molecular model](Exact%20bounded-input%20chemical%20comparison.md) after specifying an energetic mechanism? The answer below applies to one idealized implementation, not to every system with the same observed rates.

## Physical assumptions

Let the inactive state have energy zero and the active state energy E(U). Both states have the same constant internal degeneracy. At a fixed input U, assume a single heat bath at temperature T > 0, no other reservoirs, and a single reversible transition channel satisfying local detailed balance:

    [α₀ + gU]/β = exp[−E(U)/(k_B T)],
    E(U) = −k_B T log[(α₀+gU)/β].

The positive-rate condition α₀ > |g|u makes the energy finite. The autonomous telegraph input is implemented by an ideal external controller that changes the active-state energy instantaneously when U switches. It does not itself jump the molecule, and its own preparation, operation and ability to drive N molecules without back-action are excluded. The postulated bath-driven reaction rates remain those of the earlier model. Fixed degeneracies and the energy assignment are additional modeling assumptions, not consequences of measured coarse-grained rates.

## Work and heat for the declared boundary

Use work W_on > 0 for energy delivered by the controller to the molecules, and heat Q_bath > 0 for heat delivered by the molecules to the bath. At an input switch U → −U, the work per molecule is P[E(−U)−E(U)]. A molecular state jump at fixed U exchanges heat with the bath. Along each trajectory, ΔE_system = W_on − Q_bath. In the stationary joint process, mean stored energy is constant; thus mean work and bath heat rates coincide, although individual trajectory values need not.

Using q = E[PU] and a switch rate r in either input state, the mean work rate for N molecules is

    P_chem = N r (q/u) [E(−u)−E(+u)]
           = N k_B T r (q/u) log[(α₀+gu)/(α₀−gu)].

To see the first equality, the two input states each occur with probability 1/2, and the difference in their conditional active probabilities is 2q/u. The logarithm has the sign of g, as does q, so P_chem > 0 for g ≠ 0. This is mean energy per unit time; it is not a cost per individual reaction event.

For the earlier example α₀ = β = r = u = 1 and g = 1/2, q = 2/31 and P_chem = (2N/31) k_B T log 3 per unit time. The numerical rates are in reciprocal time units. The N scaling holds because the controller drives every molecule and the mean work is additive; correlations between molecules do not change that mean.

## Comparison and limitations

The [RC baseline](Shared%20temporal%20estimation%20baseline.md) separately specifies mean electrical source power. These source-work expressions use the same exogenous input process and can be reported alongside task error, but have different coupling mechanisms and omit the source, controller and observation costs. Matching only these reported powers does not establish equal total implementation cost or globally optimal design. The thermal interpretation also requires the stated single-bath, equal-degeneracy energy-level model; a ligand-binding reaction or ATP-driven network generally needs explicit chemical potentials, reservoirs and reaction channels.

The state-energy change and local-detailed-balance convention follow standard stochastic thermodynamics; see [Seifert (2012), sections 6.1–6.2](https://arxiv.org/abs/1205.4176). We apply that convention to this specified model; no novelty or empirical validation is claimed.
