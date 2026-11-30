# Matched readout and architectural reversal

**29 November 2026; base b5ba058.** This note fixes one observation model before optimizing architectures. It answers the review's criticism that different readouts were compared. All statements concern the stationary ideal thermodynamic model, not practical hardware. New results S14–S15 await separate referee. No new global optimum or novelty claim.

## 1. General physical readout identity (S14)

Let an autonomous finite Markov input X and an upstream stationary finite device Z (possibly with hidden internal variables) have a known joint generator. The physical symbol z to be copied takes M possible values. Introduce a readout R in the same alphabet, refreshed at rate lambda to nu_z(v)=(1-beta)/M+beta*1{v=z}, with 0<=beta<1. Actual reciprocal transitions R->v≠R have rates lambda nu_z(v). Its energy E_R(z,v)=-theta g_R 1{v=z}, g_R=log[(1+(M-1)beta)/(1-beta)]. Compensate every upstream transition that changes E_R with exactly that change in resolved source/auxiliary work, so upstream dynamics are unaltered. Count all readout jumps including those caused by thermal noise, and all net work. No cost is assigned to fabricating the state space or a prepared label. This is a reused stationary tracking register, not a clocked perfect measurement.

Write P_z=P(Z=z), P_R(z)=(1-beta)/M+beta P_z. The Poisson refresh age is independent of the upstream trajectory; at stationarity,

    P(X_t=x,R_t=v)=(1-beta) pi_x/M
       + beta ∫_0^infty lambda exp(-lambda h) sum_y P(X_0=y,Z_0=v) (exp(h Q_X))_yx dh.

This uses input autonomy and Markov conditional independence of the future from all upstream history given X_0. For a centered real input generator eigenfunction f with Q_X f=-k f (k>=0), the final conditional mean is

    E[f(X)|R=v]=beta lambda/(lambda+k) * P_v/P_R(v) * E[f(X)|Z=v].

If Z is uniform, the final normalized MSE capacities are exactly the original capacities multiplied by [beta lambda/(lambda+k)]². More generally the weighted posterior factors must be retained, not a single universal attenuation. This formula applies branchwise to input-independent visible prepared mixtures; if the branch is not visible, its information and performance must be recomputed.

Let H=∫ lambda exp(-lambda h) Pr(Z_h=Z_0)dh. For a finite full upstream generator Q, H is a stationary sum of entries of lambda(lambda I-Q)^(-1) over pairs with equal symbols. P_match=(1-beta)/M+beta H. The mean extra work and readout activity are

    W_R/theta=lambda g_R beta(1-H),
    A_R=lambda[1-(1-beta)/M-beta P_match].

At a refresh, the energy changes by minus theta g_R times the change of the match indicator; equilibrium match probability is (1-beta)/M+beta. Stationary readout heat equals compensated upstream work. These are exact, even with correlated upstream states. They demonstrate why a current posterior alone does not suffice for optimizing a *physical* readout: H depends on the upstream temporal behavior. As lambda->infinity at a **fixed upstream generator**, lambda(1-H) tends to the symbol-changing jump rate. This limit is not uniform when upstream rates are optimized as functions of lambda; finite lambda does not price every arbitrarily fast internal jump linearly. No universal lower bound for every measurement architecture is implied. Data-processing and resolvent identities are established mathematics; the value here is explicit resource accounting.

## 2. Fixed common interface and architecture classes

Use exactly the same upstream input X=(X1,X2), target characters (X1,X2,X1 X2), theta and r as S3; normalize rates by r. Fix M=4, beta=19/20, L=lambda/r=20 for **all** branches of both design classes. These are the previous S10 example's readout settings, not parameters optimized to favor either class. Readout always copies two physical bits; noise gives a uniform error component over four states. The final decoder sees R and the visible, independent prepared branch label, no raw inputs, Z, age or history. Score C1,C2,C12>=1/4 **at R**, and total activity (upstream memory plus all readout jumps, including idle; common source flips excluded as before) <=20. Count all modeled source/auxiliary/readout work. No readout controller, preparation, label, decoder, reservoir or fabrication overhead beyond the declared rate model. No actual temporal duty cycling is used; branches are stationary prepared ensembles.

- **J0**: the symmetric hard-gated four-state integrated orbit family of S10, confidence s in (0,1), memory activity alpha>s, rates u=(alpha+s)/(1-s), v=(alpha-s)/(1+3s), with all finite visible mixtures of these branches and idle. Each branch has C1=C2=C12=s² before readout. This is a strict subfamily of the unrestricted integrated class J, not all jointly dependent dynamics, and does not include the new soft-gate family.
- **P0**: independent direct local bit pairs, or a parity-only bit plus a frozen fair dummy bit, or two frozen fair independent idle bits, with visible prepared mixtures. The dummy makes the physical alphabet exactly four states, no readout encoding circuit or uncharged hidden conversion. The dummy and idle bits are stationary prepared with independent fair values; their values are not separately disclosed to the decoder. They undergo no upstream jumps but their readout jumps are counted. The parity branch decoder knows which coordinate is parity. The local bits may have separate rates/alignments. This is a particular explicit specialist portfolio, not all P or H under physical readout.

For every active branch Z is uniform on four symbols (independent dummy in the parity branch), so the final capacities have the common attenuation factors (19/21)^2 for individual targets, (19/22)^2 for parity. Therefore J0 mixture feasibility requires E s²>=121/361; the individual demands are weaker for J0. Idle has zero work but nonzero readout jump activity 117/80=1.4625; this is charged identically. The physical decoder is an unrestricted mathematical MMSE decoder as before; actual decoding of the visible label is still an unmodeled operation. Both architectures use precisely the same readout mechanism.

## 3. Exact upstream and readout evaluation

For J0 set t=(1-s)/(1+3s)=(1/2+v)/(1/2+u). The mismatch-state stationary law is p=(1,t,t,t)/(1+3t). For character T of the output bits, define a tilted matrix Q_T on the four mismatch states: the offdiagonal contribution of an input bit flip is +1/2, that of a memory flip in T is minus its rate, and that of a memory flip outside T is plus its rate. The diagonal is the negative of the ordinary total exit rate, not the row sum of the tilted matrix. Then B_T=p L(LI-Q_T)^(-1)1 is the exponential-age average of the output character autocorrelation (backward generator on functions chi_T(Z)f(m)). H=(1+2B_1+B_3)/4 where 3 denotes the two-bit character. At L=20 the exact rational functions, verified by symbolic inversion, are

    B1 = 20*(u^3+u^2*v+44*u^2+2*u*v^2+88*u*v+527*u+130*v^2+1451*v+924)
         /[(u+3*v+2)*(21*u^2+42*u*v+881*u+881*v+9240)],
    B3 = 10*(21*u^2-64*u*v+462*u+131*v^2+1430*v+924)
         /[11*(u+3*v+2)*(21*u+41*v+420)].

The exact total work of J0 is w0=s log[(1+3s)/(1-s)]+2s atanh(s/alpha)+19 log(77)(1-H). Add the readout activity via §1. For a local direct bit at normalized relaxation g, alignment eta and input decay k, let a=eta*g/(g+k). Its memory work is k*a atanh(eta), activity g(1-eta*a)/2. Its lag-h autocorrelation is

    R_k(h)=exp(-gh)+g eta a*(exp(-kh)-exp(-gh))/(g-k),

with the continuous limit at g=k. This follows from the two coupled first-moment generator equations. For two independent local bits H is the age average of (1+R1(h))(1+R2(h))/4; for parity plus frozen dummy it is the average of (1+R_2(h))/2. Each exponential term exp(-a h) averages to L/(L+a). Thus capacities, work and activity are exact rational functions apart from specified logarithms. Prepared-mixture objectives are linear over branch scores, work and total activity. These formulas define exact variational infima over finite mixtures for the stated classes, not just a grid search.

## 4. Global certified reversal for J0 versus P0 (S15)

Every J0 branch obeys

    w0 >= (1071/100) s².

This lower certificate is uniform in both confidence and activity, including arbitrarily large rates. At positive s put q=s/alpha in (0,1), t=(1-s)/(1+3s) in (0,1). Substitute u=(1-t)(1+q)/(4tq), v=(1-t)(1-q)/(4q). Write 1-H=(1-t) Nbar/D as a rational function, with D=44(3t+1) times the two positive polynomials obtained from (21u+41v+420)*4tq and (21u²+42uv+881u+881v+9240)*16t²q² after substitution. The verifier calculates Nbar symbolically from the B1,B3 expressions and verifies D's factorization. Since H<=1, Nbar>=0 in the interior.

Divide the desired inequality by s=(1-t)/(1+3t), then multiply by D(1+3t)>0. It suffices to show

    [-log t + 2 atanh(q)] D(1+3t)
       + 19 log(77)(1+3t)^2 Nbar
       - (1071/100)(1-t)D >= 0.

Use atanh(q)>=q+q³/3+q⁵/5. On each dyadic t-interval, bound -log t below by its tangent at the midpoint t0 (at t0=1 when convenient for a rightmost box), replacing -log t0 by a rational lower enclosure. Compute log bounds by scaling positive arguments into [1/2,1], using -log z=2 sum_{j>=0}[(1-z)/(1+z)]^(2j+1)/(2j+1) with 16 terms for lower bounds; add a geometric tail for upper enclosures when needed. Similarly use a lower bound for 19 log 77. The resulting inequality on a box is a degree-(8,8) polynomial in t,q. All coefficients in its local Bernstein basis are nonnegative for a finite partition of the full unit square: **691 leaves, maximum depth 19**, alternating dyadic splits in t,q. The script constructs the symbolic resolvents and these coefficient arrays, performs integer-scaled de Casteljau subdivision, checks every coefficient, and asserts the finite partition. Each coefficient is exact; no optimizer or numerical tolerance enters the assertion. Singular edges are only used for polynomial enclosure, not divided by; the physical domain is the open square, and finite-resource limits of branch inequalities preserve the bound. Idle satisfies the inequality with zero work. This is a computer-assisted algebraic proof, not a dense sampling result.

Average over J0 mixtures and use E s²>=121/361:

    w_J0 >= (1071/100)*(121/361)
          =129591/36100 ≈3.5897783933518004.

This holds even without any total activity cap.

**P0 finite witness, same final readout and total activity cap.** With probability p=30883/100000 use two independent local direct bits, both g=4800, eta=99466/100000. With probability q=3398/100000 use a direct parity bit g=3600, eta=98876/100000, and a frozen fair dummy. Otherwise use two frozen fair idle bits. All branches have the same four-state readout beta=19/20, L=20. Use the §3 formulas with rational arithmetic and upper log enclosures, including readout activity during idle. The certified results are

    C1=C2>0.25 (≈0.2500094721596715),
    C12>0.25 (≈0.2500281599380236),
    alpha_total<20 (≈19.30636876369428),
    w_P0<3.586 (≈3.5857068079906464).

Thus P0 strictly beats **every J0 mixture** at this fixed physical readout; this is the opposite direction from the direct-state-observation S3 comparison of the hard-gate witness against all P/H. It does NOT show that P beats unrestricted J: the latter includes the specialist realizations when given the same observation boundary, and can do at least as well. The two classes here are different restrictions within J. Nor does this determine which readout technology is optimal. The lower bound is conservative and the new feasible witness is not claimed to be optimal. It is a certified existence result under one common observation model chosen from the preceding S10 benchmark.

The change in ranking is a useful negative result for any claim of intrinsic superiority of the symmetric integrated architecture. The direct-observation separation is valid. Under this readout the particular J0 family loses to a feasible P0 design; this is not a reversal against unrestricted J. The readout changes the task-sufficient representation and introduces a dynamical cost depending on output autocorrelation, not just the upstream work. Different readout classes or constrained memory rates can change the conclusion. High rates of the active P branch (despite bounded expected activity) and its high confidences are not free hardware assumptions. Prepared mixing also does not guarantee a per-run resource budget.

## 5. Relevance, prior art and next steps

Ouldridge, Govern and ten Wolde, [Thermodynamics of computational copying in biochemical systems (2017)](https://doi.org/10.1103/PhysRevX.7.021004), established important accuracy/dissipation constraints for copying; [Energy consumption and cooperation for optimal sensing (2020)](https://doi.org/10.1038/s41467-020-14806-y) explicitly considers downstream time integration and interacting sensors. The present contribution to check for originality is the exact task-specific ranking change at a fixed common readout, not the established observation that measurement consumes resources. Targeted descriptions and existing primary-text comparisons only; no comprehensive literature clearance.

The concrete open question is now which richer interacting memories, e.g. the soft-gate family or arbitrary graph-constrained designs, minimize the complete stationary work/activity including this readout. The unrestricted J optimum cannot be inferred from the posterior alone; its temporal autocorrelation and readout compatibility matter. A useful general extension is to optimize a *joint* posterior/dynamical statistic, or choose a physically justified observation class and derive sufficient abstractions for it. A real technology comparison further needs matched input transducers, rate/energy/barrier/communication limits, recovery of returned work, branch preparation and service lifetime. These are new physical constraints, not numbers to guess. The shared readout fixes a conceptual flaw in previous numerical comparisons, not all real-world costs.

Reproduce: python 04_Experiments/certify_interfaces.py. Exact rational/polynomial assertions passed, including symbolic resolvent and 691-box certificate, and strict feasible upper enclosure. The exploratory optimizers used to choose rational parameters are not relied on by the proof. All new claims require a separate mathematical referee.

**Subsequent dynamical-interface theorem:** [S16–S19](Dynamical%20interfaces%20for%20physical%20composition.md) generalizes S14 to arbitrary positive refresh kernels, with a two-time transform that is sufficient and operationally identifiable for the declared serial tests. It gives exact cascade resource/decision evaluation, approximate substitution bounds and explicit counterexamples delimiting its scope. The S15 691-box certificate and rational feasible portfolio have been reconstructed by the author; see [revision audit](../05_Research_Journal/Revision%20audit%20and%20manuscript%20readiness%202026-11-30.md). No independent status upgrade.


**Review revision (30 November 2026).** The "reversal" and the sentence that the advantage "is not preserved merely by adding a physical output device" apply only to J0 (symmetric hard-gated orbits plus idle). Since J⊇P, unrestricted J cannot lose to P. Whether some J design still strictly beats all P/H under this readout is open. The numerical J0 infimum is ≈3.5999, against the 3.5898 certified bound and the 3.5857 P0 witness. See [review](../05_Research_Journal/Review%20of%20S11-S22%202026-11-30.md).
