# Review of finite-memory and kinetic frontiers (2 December 2026)

Reviewer: Claude, with an independent Codex referee pass (read-only, stdin closed). Scope: commit 72174d1, [Exact memory order and kinetic frontiers](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md), together with the results it depends on in [Access-constrained computational equivalence](../03_Theory/Access-constrained%20computational%20equivalence.md) §3–4. The script `check_finite_memory_frontier.py` supplied in the cycle summary is byte-identical to the committed one.

## Verdict

The mathematics is correct as stated. This is a real advance: it proves the finite-memory half of the previous review's conjecture (FM1(i), formerly P1(i)) for the whole reciprocal-pulse class, not just for stage chains. The cycle summary overstates the result's physical scope; the details are below.

## 1. What was checked and how

| Claim | Check | Result |
| --- | --- | --- |
| Cut inequality (b^σW)(S_t) ≤ t(pW)(S_t) | By hand: inside rows have W_i(S) ≤ 0 with m_i ≥ t; outside rows have W_i(S) ≥ 0 with m_i < t | Correct, for any topology; needs only W source-independent |
| r b^σ(S) ≤ f[v^σ(S) − t u(S)], then Abel summation to the K−1 lower Riemann sum | By hand; the second Abel step reproduces Σ(z_{j−1}−z_j)F(z_j) | Correct |
| At most K−1 informative states | p(A) ≤ e^{−L}L^s < 1, so at least one state lies outside A | Correct. Codex notes this bounds the states above the cutoff, not every state with a nonzero posterior; the low states' score is o(f/L) |
| Exact finite-f consequence (perfect observation, fair binary source): G_σ ≤ (f/r) u(A_σ) Σ(z_{j−1}−z_j)F(z_j) | `check_finite_memory_independent.py`, written independently: 3993 random memories (2–6 states, dense or cyclic, rates spanning e^±4, state-dependent kernels, f from 1e-4 to 10), squared and log scores | 0 violations. Equality is reached to 4e-12 relative precision, so the bound is tight |
| Kinetic count mixture: exact consequence C_M ≤ aρ²/(1−tρ²) when exit rates ≤ Γ | Same script, 4000 random rate-capped memories | 0 violations; max ratio 0.83 |
| Comparator ‖U−Ū‖₁ = O(f²) uniformly (Access §3) | By hand: the columns of J−J̄ sum to zero, so source mixing applies after e^{tW} | Correct |
| C_K = (a²/2rθ)(1−1/K) and C_Γ = (a²/2rθ)·2Γ/(2Γ+r) | Lower-sum deficit of ½Σℓ² with Cauchy–Schwarz; geometric series with ρ = Γ/(Γ+r) | Correct; partition optimizer reproduces 0.25, 0.333, 0.4 |
| Log score: q²η²/(4rK) ≤ Δ_K ≤ Φ(qη)/(rK); K = 2 gives 0.131161335 (46.525%) | Derivative F' ≥ q²/2; optimizer | Correct. The K = 5 partition optimum 0.218217 equals the directed-chain optimum from the 1 December review, which confirms that those values were global optima |
| Joint necessity K ≥ 1/ε and Γ/r ≥ (1−ε)/(2ε); sufficiency K = ⌈1/ε⌉, Γ = r(K−1) | By hand | Correct, in the coefficient limit only |
| §6 Blackwell/deficiency simulation | By hand and Codex | Correct, with **one gap (fixed)**: "no greater acquisition cost" also needs E_A ≤ E_B. Revision labelled in the note |
| Author script | Rerun | All checks pass. The nine "finite-power examples" print numbers; they are not tests |

## 2. Corrections to the cycle summary

1. **Asymptotic only.** All statements, including "K = Θ(1/ε), Γ/r = Θ(1/ε)", concern the coefficient of P/ln(P_ref/P) as P→0. They say nothing about any fixed budget, and the attaining designs use exit affinities of about ln(1/f).
2. **At realistic power these particular designs rank in reverse order.** *(Revised 2 December 2026, see the bounded-bias review: the optimal score is nondecreasing in K because the classes |M|≤K are nested, and these examples share f, not total power. The table shows only that these unoptimized designs do not improve with K; it does not show that optimal designs get worse.)* The commit's own examples (E_s = 20θ, not optimized) give the following square-benefit values:

   | f | K = 2 | K = 4 | K = 8 |
   | --- | --- | --- | --- |
   | 1e-8 | 0.045 | 0.051 | 0.040 |
   | 1e-60 | 0.165 (66% of its limit) | 0.222 (59%) | 0.214 (49%) |

   At f = 1e-8, the 8-state design is the worst of the three. The 1 December review found that the best finite-power design has only about 3 stages at f/r ~ 1e-6, with the optimal stage count growing roughly like √ln(1/P). "Necessary and sufficient state count 100 for 99%" therefore does not predict hardware choices at any physically plausible budget. FM1(ii), the finite-power frontier, is the decision-relevant open problem.
3. **"Extends beyond binary sources"** applies only to tasks that depend on a single real eigen-observable E[h(X)|M]. Mutual information about a source with three or more states, or vector tasks, are not covered; the author note says so.
4. **Novelty of the ingredients.** The cut/flow argument resembles likelihood-ratio ordering in Hellman–Cover finite-memory hypothesis testing (1970, cited). Once the cut inequality holds, the 1/K law is a lower-Riemann-sum (quantization) fact. The candidate contribution is the thermodynamic cut inequality and its matching attainment. A full-text comparison with Hellman–Cover and the finite-memory estimation literature is required before claiming it.
5. **§6 is a faithful but light result.** The necessity witness follows because the generator rates are linear in O. The note itself calls this "operational realization of classical deficiency"; the summary's "connects four previously separate concepts" overstates it.
6. **Bookkeeping.** 72174d1 updated neither the register, README, priorities nor goals, and Access-constrained §7 still called the general converse open. Fixed in this review commit with labelled forward pointers.

## 3. Assessment and next decisions

- **Established (author proof, two independent checks, numerical adversarial tests):** the global K-state leading coefficient for scalar-mode scores, the Γ-capped kinetic region, and their Θ(1/ε) orders. Not externally refereed; T5 novelty gate still open.
- **Most valuable next step:** FM1(ii). Find the finite-power optimum over (K, rates, affinities, E_s), or prove a second-order converse. The tools are the cut inequality (exact at every f, verified here) plus TUR or first-passage affinity costs for stage precision. This is what would make the size and speed laws physically predictive.
- **Then:** the vector-mode extension (general multistate sources); the novelty comparison against Hellman–Cover, Le Cam deficiency, Age of Information (Sun–Cyr, Shisher–Sun–Hou) and Horowitz–Esposito; and a Paper III draft built around Access §4, this note, and the finite-power result once it exists.
