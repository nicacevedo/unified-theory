# Task structure and physical interaction: an exact multi-input benchmark

**Track II — 29 November 2026.** New deductions from the Track I frozen model and posterior transport, not a hardware performance claim. All new theorems await independent mathematical review and targeted full-text prior-art comparison. The central question: when does a task require a physical interaction that cannot be replaced by a portfolio of independent local computations under the same modeled resources?

## 1. Quotient-task principle for reversible Markov inputs

Let X be an autonomous finite irreducible reversible continuous-time Markov input, generator Q (row convention), stationary law pi. Let Y=f(X) be a strongly lumpable partition: for any two blocks a,b with a!=b, sum_{x' in b} Q[x,x'] is the same for every x in block a. The quotient generator Qbar is then autonomous, irreducible and reversible with prior pibar. A task is a one-time decision about Y from the current device state, with arbitrary finite action loss, or a future-only loss reduced to Y if the future quotient is autonomous (see [unified theory](Unified%20computational%20theory.md)). No decoder sees X or Y directly.

The device is finite-state stationary bipartite, resolved reciprocal channels at one temperature theta, work W from input-switch and auxiliary transitions, mean device-jump activity A. Allow arbitrary input-dependent energies/rates and prepared stationary ensembles. This does not impose a fixed graph, coupling cap, source/readout costs or a pathwise resource budget.

**Theorem U1 (quotient sufficiency for ideal one-time design).** The optimal work/activity region of any finite posterior ensemble about Y is the same whether devices may couple to all of X or only to Y, provided quotient-dependent coupling is physically admissible. A full-X device may exploit hidden within-block distinctions, but those do not improve this ideal one-time frontier.

*Proof.* Let U[x,i]=P(X=x,Z=i) and Ubar[a,i]=sum_{x in a}U[x,i]. Remove zero-weight columns. The divergence d[x,i]=(U[:,i]^T Q)_x aggregates exactly to dbar[a,i]=(Ubar[:,i]^T Qbar)_a by strong lumpability, hence Vbar<=V by triangle inequality. For each column put u_x=U[x,i]/pi_x. The signal learning term in K8 is

    ell = sum_i sum_{x!=y} pi_x Q[x,y] phi(u_x,u_y),
    phi(s,t)=s log(s/t)-s+t.

Discard nonnegative within-block terms. For distinct blocks a,b the edge weights pi_x Q[x,y] sum to pibar_a Qbar[a,b]. Their weighted means of u_x and u_y are respectively Ubar[a,i]/pibar_a and Ubar[b,i]/pibar_b: the first uses forward lumpability, the second reversibility and forward lumpability of the reverse edges. Jensen's inequality for phi gives ellbar<=ell. Thus the exact K8 work lower bound is at least ellbar+Vbar atanh(Vbar/(2A)), with uninformative and zero-activity conventions as before. The Track I transport realizes the quotient posterior ensemble passively at this cost. Lift its rates and energies to X by making them functions only of Y=f(X). In stationarity, the lifted mass U'[x,i]=pi_x Ubar[f(x),i]/pibar[f(x)] is invariant (reversibility and lumpability give the corresponding identity for signal divergence). The projected device/input dynamics, loss, activity and modeled mean work agree exactly with the quotient construction; within-block input jumps cost zero. This proves both directions, including exact attainment for prepared ensembles. Irreducibility of the lifted process follows when the quotient joint process is irreducible: all input paths remain accessible at a fixed device state, and all quotient device edges are available in their blocks. Otherwise the usual irreducible approximation applies. No conclusion for hidden non-Markov targets, unrestricted nonreversible lumpings, energy-span constraints, or full temporal trajectory equivalence follows. ∎

**Additional rate-cap variant (driven allowed).** A full-X device with uniform exit cap K can be replaced by a quotient device preserving Ubar, state count, mean activity and the exit cap, with no greater modeled work. At fixed block a and device pair i,j sum their resolved stationary forward/reverse fluxes over x in a. Net divergence matches dbar; use summed flux divided by Ubar as quotient rate. The cap follows by summing the original inequalities. Log-sum applied to paired fluxes bounds the quotient device entropy production by the original. Assign flat energies and auxiliary channel work theta log(k_forward/k_reverse) to implement the averaged rates; finite reciprocal support is preserved. Combined with ellbar<=ell, total modeled work cannot increase. Lift as above. This is not a proof of passive sufficiency for arbitrary rate-capped posterior ensembles; the quotient rates may have nonzero affinities. The state count refers to the device, not the environment. Exact preservation is one-time, not a path-law simulation.

## 2. Nonlinear current task: parity of independent inputs

Let X_1,...,X_n be independent fair stationary telegraphs, n>=2, each flips at rate r/2. Define Y=product_i X_i, target at the current time. It is a symmetric telegraph with flip rate nr/2, since independent signal jumps never coincide. The full input is reversible and strongly lumpable by parity. Set w=W/(r theta) (normalized by the rate of ONE input, not Y), and C=E[E(Y|Z)^2]. All comparisons below use this same convention.

**Joint-interaction class:** device rates/energies may depend jointly on X_1,...,X_n. By U1 and T1, the work-only capacity supremum is exactly

    C_joint*(w) = F^{-1}(w/n),   F(c)=sqrt(c) atanh(sqrt(c)),

with a fast passive direct bit coupled to parity approaching it. With a finite mean activity budget, the exact binary work/activity frontier K2–K3 applies with signal rate nr and normalized work w/n. This includes the prepared gate. The direct physical energy term E(M,X)=-theta atanh(eta) M product_i X_i is a genuine joint interaction; parity is NOT supplied as a free computed input to both architectures. The permitted coupling is the design difference. Whether a circuit or chemistry can realize this interaction efficiently is a separate physical question.

**Local factorized class:** component i sees only its own X_i and evolves independently of the other components (conditional on a prepared branch, if used). Its device may have arbitrarily many finite states, arbitrary reciprocal channels and auxiliary driving. Within each branch the stationary input-device pairs are mutually independent; a decoder reads all local device outputs and the branch label, but no direct input, input history, cross-component feedback or shared hidden dynamics. All local works are summed, and the same mean work/activity units apply. This is a precisely constrained observation/physical-interaction class, not all modular or digital devices.

Let C_i=E[E(X_i|Z_i)^2] and w_i=W_i/(r theta). Factorization gives

    E[Y | Z_1,...,Z_n] = product_i E[X_i|Z_i],   C_local = product_i C_i.

By T1, w_i>=F(C_i). With s=(product C_i)^(1/n), monotonicity/convexity of F and arithmetic-geometric mean give sum_i w_i>=n F(s). Thus for a single branch at work budget w,

    C_local <= [F^{-1}(w/n)]^n <= (w/n)^n.

The first bound is the exact work-only supremum in this factorized class with unbounded activity: equal work on n fast direct bits approaches it. The polynomial low-work scaling is a consequence of task factorization, not a generic weak-coupling assumption.

**Prepared mixtures:** branch selection is independent of the entire input law and visible; the local independence holds in each branch. In one branch, F(s)>=s+s²/3, so for n>=2,

    C_local / w <= s^n/(n F(s))
                  <= s^(n-1)/(n(1+s/3)) <= 3/(4n).

The last function increases on [0,1] (n>=2). Zero-work branches have zero capacity. Since capacity and work average, the same bound holds for ANY finite labeled prepared mixture of local factorized devices. In particular it is uniform over local state counts, rate scales and mixture weights; it avoids the mistake of assuming every low-average-work device is weakly coupled. It holds with additional activity budgets too.

The entire work-only mixture supremum is the upper concave envelope (with budget <=w) of g(w)=[F^{-1}(w/n)]^n including the origin: every local branch is bounded by g, every finite mixture of g points is approached by finite fast local bits, and capacity and work average. The maximum efficiency is exactly sup_{0<s<1} s^n/(n F(s)), positive and attained as a scalar maximum (tends to zero at both endpoints for n>=2). The corresponding low-work mixture supremum is linear up to that maximizing branch's budget; the branch capacity itself may require unbounded rates. No claim of attainment with finite rates or under a binding activity cap follows. A mixture differs from integrated local parallel computation: a mixture of individual sensors alone is blind to parity at every work, but observing all sensors jointly gives the product capacity above.

## 3. Finite rigorous separation at the SAME work and activity

Use n=2, r=theta=1. A single passive joint parity bit has flip rate gamma(1-eta M X_1X_2)/2 with gamma=20 and eta=1/5. Its conditional mean correlation factor is q=gamma/(gamma+nr)=10/11. By the direct-bit identities (or solve the 8-state joint generator), its capacity, normalized work and activity are

    C_J = (eta q)^2 = 4/121,
    w_J = n q eta atanh(eta) = (2/11) log(3/2),
    A_J/r = gamma(1-eta² q)/(2r) = 106/11.

Every local factorized device, including every labeled prepared mixture of such devices and arbitrarily many local states, has C_L <=3 w_J/8 at budget w_J, regardless of activity. Since atanh(1/5) <= (1/5)/(1-1/25)=5/24, we have 3w_J/8<=5/176<4/121. Therefore at the same work budget and activity budget A_J, the joint device strictly outperforms the entire local factorized class. No numerical global optimization is needed.

| Quantity | Value (rounded) |
| --- | ---: |
| Work budget w_J | 0.073720928746939 |
| Activity budget A_J/r | 9.63636363636 |
| Joint capacity | 0.033057851239669 |
| Universal local-mixture capacity upper bound | 0.027645348280102 |
| Certified by analytic inequalities gap (rounded lower bound from the log expression) | 0.005412502959567 |

The exact strict inequality is analytic; decimal evaluations are illustrative, not interval certificates. This is not a claim that a joint bit is the exact finite-activity optimum for parity; K2–K3 gives that optimum under its own assumptions. It is a finite, strictly separating witness.

**Physical meaning:** locality of input interaction imposes a multiplicative information cost for a nonlinear task even with unrestricted local decoding and work. Direct joint coupling changes the achievable region. The observed advantage arises without auxiliary fuel, without an unbounded-rate witness, and survives convex mixing of local designs. The input-source generation, joint interaction hardware, controller, branch selection, readout and reuse are idealized and uncharged. The theorem does NOT establish a real hardware, substrate, digital-versus-analog or total-energy advantage. A digital or chemical architecture with a physical joint gate is not in the factorized class; if permitted and charged, it must be included in the joint design comparison. In particular this is an interface-constraint theorem, not proof that heterogeneous physical substrates are necessary.

The task effect can be contrasted with a value task X_1: a local sensor can realize the same one-time work-only frontier as arbitrary joint devices by U1 applied to the projection X_1, and no other component is required. The same input process and device-resource accounting therefore yield a task-dependent *need for interaction* within the stated class.

## 4. Verification and interpretation

Run node 04_Experiments/track_ii_unification_check.js (no dependencies). The independent implementation constructs full stationary joint generators (not the quotient formula), checks stationarity, local detailed balance, work/heat balance, activity, parity posterior scores and their factorized formulas for 30 joint and 30 local devices (2 or 3 inputs). It checks 100 reversible strongly lumpable nontrivial posterior ensembles and equality for the lifted law, the exact finite witness and the operator/classification counterexample. All 162 cases passed; maximum scaled numerical residual 3.11e-15. These are floating-point checks, not independent proofs or interval certification. The analytic inequality proves the separation independently of those checks.

## 5. Prior art and next steps

Parity as a nonlinear computational benchmark and symmetry effects are established (Dambre 2012; symmetry-aware reservoir computing, Phys. Rev. E 104, 045307, 2021). Blackwell decision comparison, Markov lumpability, convex perspectives and resource co-design are established. Boyd, Mandal and Crutchfield (2018), [Thermodynamics of Modularity](https://doi.org/10.1103/PhysRevX.8.031036), study thermodynamic costs associated with local information processing; their abstract is highly relevant to the proposed locality constraint. The exact stationary work/activity comparison for this model is a derived project result, not established originality. The targeted prior-art searches were limited; compare full texts, including distributed sensing and modular stochastic thermodynamics, before publication.

The next useful extensions are (1) independent proof audit; (2) task family with both local-value and joint-parity requirements, to compare local, joint and hybrid architectures using one common feasible region; (3) derive an admissible joint-interaction mechanism with explicit coupling/implementation resource and include a conventional digital parity baseline, so the separation becomes a physical design trade-off rather than an idealized access difference. Do not pursue another universal fuel claim or extra substrates before these bridges are clear. The exact quotient theorem and factorized-vs-joint comparison are restricted reusable mathematical modules; they do not establish a complete unified theory.

**Subsequent refinement:** [Simultaneous tasks and architectural optimality](Simultaneous%20tasks%20and%20architectural%20optimality.md) gives exact multi-task variational frontiers and a finite irreducible joint device strictly beating all factorized local/parity-specialist portfolios. [Proof closure](Posterior%20frontier%20proof%20closure.md) extends U1 from reversible inputs to forward-and-reverse strongly lumpable inputs and closes the rate-cap boundary argument, under its stated assumptions. Separate referee remains pending.
