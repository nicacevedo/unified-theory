# Still, Sivak, Bell and Crooks 2012 — nonpredictive information equals dissipated work per signal step

Susanne Still, David A. Sivak, Anthony J. Bell and Gavin E. Crooks, *Thermodynamics of Prediction*, Phys. Rev. Lett. **109**, 120604 (2012), published 19 September 2012, [doi:10.1103/PhysRevLett.109.120604](https://doi.org/10.1103/PhysRevLett.109.120604) (metadata checked through Crossref, 29 November 2026). Preprint: [arXiv:1203.3271v3](https://arxiv.org/abs/1203.3271), 5 October 2012, titled "The thermodynamics of prediction".

**Reading scope (29 November 2026, literature check).** The full arXiv v3 text (5 pages, Eqs. 1–21 and footnote [24]) was read. The derivation of Eq. 14 in footnote [24] and the summation leading to Eqs. 17–18 were checked line by line. The continuous-time translation below is derived here and is not in the paper.

## Setting

- **Time and dynamics.** Discrete time. The system state s_t follows a fixed Markov kernel p(s_t | s_{t−1}, x_t) that depends on the current signal value x_t (p. 1–2, Eqs. 2–5).
- **Signal.** Any stochastic process P_X = p(x_0,…,x_τ), with **no feedback** from the system to the signal (p. 1). It need not be Markov or stationary.
- **Protocol.** Each step alternates a *work step* x_{t−1} → x_t, in which the energy changes at fixed state, W = E(s_{t−1},x_t) − E(s_{t−1},x_{t−1}) (Eq. 1), and a *relaxation step* s_{t−1} → s_t at fixed signal.
- **Thermodynamic assumptions.** One heat bath. The system starts in equilibrium p_eq(s_0|x_0). Relaxation steps move the conditional distribution towards p_eq(s|x_t), so the nonequilibrium free energy cannot increase during them (Eq. 16). This is the "passive" case of this repository: there is no fuel or non-conservative driving, and the only work is done by the signal.
- **Information terms.** Instantaneous memory I_mem(t) = I[s_t; x_t] and instantaneous predictive power I_pred(t) = I[s_t; x_{t+1}], about the *next* signal value only (p. 3).

## Results

- **Eq. 14 (exact).** β⟨W_diss[x_t → x_{t+1}]⟩ = I_mem(t) − I_pred(t). The dissipated work in each work step, averaged over protocols, equals the "nostalgia". Footnote [24] shows this equals H[s_t|x_{t+1}] − H[s_t|x_t]. No assumption on the signal marginals is needed.
- **Eqs. 17–18.** Summed over a protocol, β⟨W_diss⟩ = I_mem − I_pred − β⟨ΔF_neq^relax⟩ ≥ I_mem − I_pred, and the excess work bounds it from above.
- **Eq. 21.** Refined Landauer bound: −β⟨Q⟩ ≥ I_e + I_mem − I_pred.

## Translation to this repository's stationary setting (derived here, not in the paper)

Take a stationary passive device driven by the symmetric telegraph signal, with time step dt → 0.
- *Nostalgia rate.* I_mem − I_pred per step becomes dt times −∂_u I(Z_t; X_{t+u}) at u = 0⁺. This is the information flow carried by signal jumps. At stationarity it equals the device learning rate l_Z.
- *Work rate.* Over a long stationary run the total change of nonequilibrium free energy stays bounded, so the mean work per unit time equals the mean dissipated work per unit time. Eq. 18 then gives l_Z ≤ W_tot/θ = r·b.
- *Consequence.* With J₀/4 = l_Z/r (recorded in the [conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md#a-stronger-candidate-the-jeffreys-retention-conjecture-numerical-28-november-evening)), this is J₀/4 ≤ b. That is the h = 0 case of conjecture A for **passive** devices. The repository already proves this case from the subsystem second law; Still et al. give an independent route.

## Relation to delayed targets

- **No delayed-target statement.** The paper mentions memory of a past trajectory {x_{t−τ_m},…,x_t} (p. 3) but bounds only the current-value memory I[s_t; x_t] and the one-step-ahead information. No quantity of the form I[s_t; x_{t−h}] appears.
- **No implication for A at h > 0.** I(Z_t; X_{t−h}) is not controlled by I(Z_t; X_t). The device can hold information about X_{t−h} beyond X_t, as the slope identity m_h′(0⁺) = r·m₀ shows for every informative device.
- **Direction of the message.** Still et al. conclude that efficient devices must be predictive. For a Markov signal, information about X_{t−h} beyond X_t has no predictive value. That suggests retention carries a cost beyond tracking, but the paper does not quantify that cost per unit of delayed information.
- **Driven devices.** Fuel-driven relaxation with a nonequilibrium steady state violates the assumption behind Eq. 16. The paper therefore says nothing about conjecture C.

## Research implication

Cite this paper as prior art for "nonpredictive memory costs dissipation", and as an independent proof of the h = 0 passive case of conjecture A in its stationary continuous-time limit. It contains no delay factor and no single-mode optimality.
