# Controlled reusable toggle: proof and finite-resource completion, 2026-12-22

Status: separate mathematical reconstruction and rational model certification, not human peer review. Source: snapshot entries 1–2. All costs below are within a declared unloaded reversible jump-process model.

## Model and rechecked obstruction

The two logical blocks A,B have fixed decoding; the initial law for each bit is equilibrium conditioned on its block. A command u=0 holds, u=1 toggles; both obey a common deadline, restore zero field and base rates at the end, and should output a law close in total variation (TV) to the target conditional preparation. No measurement of the unknown logical bit. For equilibrium weights pi and symmetric conductances c_ij, q_ij=c_ij/pi_i. A dimensionless field v on A multiplies cross rates A→B by exp(v/2), and B→A by exp(-v/2); within-block rates unchanged. With time-dependent symmetric conductance gates, detailed balance holds instantaneously with weights pi_i exp(-v 1_A(i)). Switching the visible field costs the modeled signed work theta times delta-v on paths in A (theta=k_B T); neither controller, barrier implementation, timing, preparation, readout, bath maintenance nor switching hardware is priced by that formula. Field jumps remain idealized.

For two states the time-dependent transition matrix determinant is exp(-integral of both exit rates)>0; a toggle with both logical errors below 1/2 has negative determinant. For three states relabel A={a}, B={1,2}, base weights p,p1,p2, s=p1+p2, k_i=q_ia with k1≥k2, q_a=(p1 k1+p2 k2)/p. Allow common cross multipliers alpha, beta and common internal multiplier gamma≥0 (includes common symmetric gate). For signed difference between input-conditioned laws let x=v_a/p, w=v_1/p1-v_2/p2 (here signed distribution v, distinct from field). Conservation eliminates remaining components. Direct master-equation substitution gives

    x'=-(alpha q_a+beta(p1 k1+p2 k2)/s)x
        + beta p1 p2(k1-k2)/(p s) w
    w'=(k1-k2)(alpha+beta p/s)x
        -(gamma(q12+q21)+beta(p2 k1+p1 k2)/s)w.

Positive off-diagonal entries imply nonnegative flow of this system, starting (1/p,0). Integrable finite coefficients imply x(T)>0. Thus the fair average logical error of any common protocol exceeds 1/2. TV perturbations r_A,r_B of the equilibrium preparations weaken the lower bound by at most (r_A+r_B)/2. Symbolic reduction rechecked; inherited random and exact tests rerun. This certifies the restricted model obstruction; not a lower bound for arbitrary controllers, encodings or helpful physical loads. Compare hidden-state implementation literature (Wolpert, Kolchinsky & Owen, 2019, DOI 10.1038/s41467-019-09542-x; Kolchinsky & Wolpert, 2021, DOI 10.1103/PhysRevE.104.054112). The novelty target is the simultaneous fixed-reactivity/conditional-reuse restriction, not impossibility of two-state Markov NOT or use of hidden states.

## New quantitative necessary conditions

**Independent barrier contrast.** Let g1(t),g2(t)>0 multiply symmetric conductances on the two cross edges of the three-state model, with the same visible field and arbitrary common internal multiplier as above. Use deterministic finite schedules. Construct a reference generator Q0 by replacing both cross gates by min(g1,g2), leaving all other terms untouched. Actual Q consists of Q0 plus extra nonnegative jump channels. Let delta(t) be maximum extra escape rate over states and D=integral delta dt. A path of the reference process weighted by exp(-integral extra escape rate along that path) is the subprobability measure of actual paths making no extra-channel transition (equivalently, kill the reference process at that hazard). The event of a wrong endpoint contains these paths when the reference endpoint is wrong. Therefore for fair input

    e_actual ≥ exp(-D) e_reference ≥ (1/2) exp(-D).

With maximum actual escape rate K (including all outgoing channels), contrast R=sup_t max(g1/g2,g2/g1), delta(t)≤K(1-1/R). A worst-case toggle error epsilon<1/2 requires

    K T (1-1/R) ≥ log(1/(2 epsilon)).

For finite R it requires KT>log(1/(2 epsilon)) and R≥1/[1-log(1/(2 epsilon))/(KT)]. For perturbed preparations replace 1/2 by max(0,(1-r_A-r_B)/2). If a cross edge is absent, the reference still satisfies the no-go; R is a gate contrast, not a thermodynamic cost, and it is meaningful only for the specified control model. This is a strictly quantitative extension of the common-gate obstruction, not an optimal lower bound or originality-certified theorem. Twelve rational test schedules certify the comparison and inequality (not a substitute for the proof).

**Joint hold, field and rate obstruction.** For any number of states in two blocks of a fixed-reactivity system, reflect the base chain within each block and let k_i be its uncontrolled logical exit hazard. From the same initial conditional law, hold survival (never crossing) is E exp(-integral k_i dt), and toggle no-crossing probability is E exp(-integral alpha_z k_i dt), where alpha_A=exp(v/2), alpha_B=exp(-v/2). Same reflected paths are valid because internal dynamics do not change. If K bounds instantaneous escape under toggle, alpha_z k_i≤K. Thus (alpha_z-1)k_i≤K(1-1/alpha_z)_+, and for each z

    epsilon_t ≥ Pr(no crossing on toggle | z)
              ≥ (1-epsilon_h) exp[-K integral (1-1/alpha_z)_+ dt]

when pathwise hold failure is ≤epsilon_h. Summing necessary log inequalities for both inputs, with |v|≤M,

    KT(1-exp(-M/2)) ≥ K integral (1-exp(-|v|/2)) dt
                    ≥ 2 log((1-epsilon_h)/epsilon_t).

This is nontrivial when epsilon_t<1-epsilon_h. At .005 for both errors, the right side is about 10.5866. Unlike a single no-jump bound, this uses both command directions and the physical requirement to hold. It does not apply to time-dependent cross barriers, changing logical encoding, feedback, arbitrary control of internal rates, or hold defined merely by endpoint accuracy.

## New finite certified four-state point

Unit deadline H=1, theta=1 for dimensionless reporting. A={a}, B={b,c,s}. Unnormalized weights in this order: (1, 1-wc-ws, wc, ws), wc=.000000765368, ws=.00424388. Conductances (a,c)=.00000885088, (a,b)=.00000000841768, (c,s)=.0671997, (s,b)=.0391319. All remaining edges absent. Hold uses base generator. Toggle stages use cross multipliers m=41149059000, 1/9422790500000, 1 (v=2 log m), durations .00011173112, .00009648110, 1 minus their sum. No barrier modulation. The rational checker certifies detailed balance at each stage, path hold failure, conditional endpoint TV and work intervals. It uses row-stochastic uniformization with conditional Poisson truncation and explicit row-L1 rational rounding error propagated by squaring and products. The worst numerical TV error is below 4.3e-53; printed decimals are rounded and conservative bounds are given below.

| Quantity | Certified upper bound |
|---|---:|
| K H (all escape rates including hold) | 1.1e14 |
| worst logical and endpoint reuse errors | .0049 |
| hold path failure | .00001 |
| hold endpoint reset TV | .00001 |
| max |v| (in theta units) | 60 |
| base energy span / theta | 15 |
| fair mean visible field work / theta | 55 |
| worst conditional mean visible field work / theta | 60 |
| per-run absolute signed field work / theta | 110 |

The last bound follows deterministically: each path work lies between -(v_+-v_-) and +(v_+-v_-) for the two opposite fields and return to zero, with v_+-v_-<110. Fair mean work ≈54.3057; worst reuse ≈.00470001; K H≈1.08967174023e14. The prior matching unloaded point in the resource-frontier note had K H≈3.8426976e16 at .005 tolerance, a factor >349 larger; the present witness is not globally optimal, does not dominate every prior measure, and is still an enormous rate budget. The numerical optimizer was nonconvex; certification is only for the rounded rational point. No loaded result claimed for this point.

A three-state independently gated comparison (source entry 1, d=.05, stage lengths 1/3 and rates multiplied by 3) also certifies K H<1300, max |v|<12, span<6, fair mean field work<13, reuse<.00251 and hold path failure<1e-9. This is normalization and separate verification of an existing type of construction. Two-state obstruction and three-state common-gate no-go still hold. The state/gate trade-off is genuinely demonstrated, but a total cost ranking is not: independently driving conductances may require extra degrees of freedom and power.

## Reuse guarantee, and what is not proved

Let K_u be each actual command kernel and R_u the ideal mapping from logical bit to equilibrium-conditional output. If TV(mu_z K_u,mu_{z xor u})≤delta for each z,u, TV contraction and telescoping bound the endpoint distance after n prescribed commands by n delta (capped at 1) without re-preparation. This is an unconditional endpoint guarantee, not a bound uniform after every successful observed execution. A stronger transcript bound needs a joint interface kernel controlling observed errors and the conditional internal law at every reachable history. Per-run deterministic work bounds sum; fair mean one-command cost need not describe arbitrary command sequences. Physical controller and readout remain unpriced. Repeated reliable operation at fixed error and arbitrary length, bounded realistic rates, continuous finite-slew field, loading and measurement costs remain open. These are the next concrete completion tests; no proof of general universality follows.
