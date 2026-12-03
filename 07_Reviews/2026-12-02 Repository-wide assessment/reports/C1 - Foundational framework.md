# C1 referee report: the foundational framework ("unified theory")

Scope: snapshot the research snapshot (branch `research/interface-continuation-20261130` at a7ce0db, which contains main up to 6c4780d) (files listed in the brief), plus the original Spanish conversation at the repo root, which I skimmed (about 4,300 lines; headings and sections 4–7 read). My own checks are in `checks/C1/check_u2.py` (in this review folder). I also ran `track_ii_unification_check.js` (passes) and `check_codesign_dominance.py` (passes). Paths below are relative to the snapshot root.

## 1. Plain summary

There is no unified theory here in any strong sense. The "formal core" (`03_Theory/Unified computational theory.md` §§1–5) has three parts:
- an eight-layer ontology table;
- the standard achievable set V_B(D) and upper image U_B(D)=V_B(D)+R₊^{K+J}, with dominance defined as inclusion of upper images;
- a list of standard facts: Blackwell posterior-law sufficiency and completeness, L² projection operators, convexification by labeled mixtures, Carathéodory/LP vertex counts, supporting-hyperplane descriptions, and a total-variation (TV) budget-slack bound.

All of these are correct, as far as I checked, and the notes mostly say they are known. To the authors' credit, the notes are unusually candid about this ("organize known mathematics", line 102).

The primitives are task, interface, protocol, resource vector, capability and composition. Task and resource are formal enough to state theorems about, but only once a concrete model is fixed. "Capability" is never defined beyond "the achievable set". Composition has no operator or algebra: it is defined "only when the connection's causal and physical law is specified" (line 61). So no theorem lives at the framework level. All substantive content lies in model-specific results inside one narrow class: stationary finite-state continuous-time Markov chain (CTMC) memories, in contact with one heat bath, tracking an autonomous Markov source, scored by one-time Bayes decisions and costed by mean work, jump activity and, later, state count.

Within that class, U1 (quotient sufficiency) and U2 (parity separation) are correct, and I verified them independently. U2 is a neat quantitative statement, but its conceptual content is modest. A device that is *given* an uncharged three-body interaction coupling to X₁X₂ beats devices that only sense the Xᵢ separately. That is because the parity computation has been placed in the admissible Hamiltonian at no charge.

The founding philosophical question (when a physical process realizes a computation) is acknowledged in one sentence and then sidestepped. The task fixes the interpretation, and the decoder is unrestricted and free. The Plan's 11-level hierarchy and 7 questions are mostly unaddressed. Learning/adaptation, existence/realization, substrates other than toy RC, two-state chemical and telegraph models, and heterogeneity as such are absent. What the project actually produced is a body of results in the information thermodynamics of sensing and prediction. It is not a theory of physical computation.

## 2. Results and definitions

| Item (file:line) | My verification | Significance | Novelty / closest prior work |
|---|---|---|---|
| V_B, U_B, dominance as upper-image inclusion, contextual dominance (Unified:24–35) | Definitions only; consistent | Bookkeeping | Censi 2016 (upper sets of the functionality/resource posets); contextual preorder from programming-language semantics; resource-theory convertibility preorders (Coecke–Fritz–Spekkens 2016). Nothing new. |
| Posterior-law sufficiency and completeness, "U3" (Unified:39) | **Checked by hand.** The two-action loss gives −E[(u·p−t)₊]. The function t ↦ E[(X−t)₊] determines the law of u·p; Cramér–Wold then gives the joint law. Needs a fixed full-support prior. Correct. | Standard foundation | Blackwell 1951/53; Blackwell–Sherman–Stein; Le Cam's "standard measure". Repo says it is not new. |
| Quadratic operator M_Z, Bessel trace bound, increment identity, ±0.4 vs ±0.8 example (Unified:41–49; Capability operators; Incremental capability) | Checked: C=0.16 for both; E\|m\| is 0.4 vs 0.2; classification error 0.3 vs 0.4. Correct. | Pedagogical | L² projection; Dambre et al. 2012 |
| Future-task reduction, symmetry/equivariance (Unified:51–57) | Checked. C_future = e^{−2rh}C is correct for the telegraph. | Minor | Standard (Becker–Mugler–ten Wolde 2015 for the future-target structure) |
| Labeled mixtures average, "U4" (Unified:63–67) | Checked: once the label is visible, Bayes risk and M average and expected resources average. Carathéodory gives m+1 branches. An LP vertex gives ≤J+1 active branches. A closed convex upper set has nonnegative normals. All correct. | Standard; correctly scoped (they note hard budgets and switching break it) | Convex analysis; time-sharing in information theory; convex resource theories with free randomness |
| Budget-slack fallback mixture (Unified:73–81) | Checked: (1−λ)(b+η)+λc₀ ≤ b gives the stated λ, and the loss bound +ε+λ follows. Correct and trivial. | Small | Le Cam deficiency gives the general approximate-risk version |
| One-step and sequential TV abstraction bounds; joint success/budget counterexamples (Joint behavior; Sequential; Approximate regions) | Checked. The product bound 1−∏(1−δ_t) and its tightness example are correct. | Standard | Coupling arguments; approximate probabilistic bisimulation (Desharnais et al.; Girard–Pappas); Turrini–Hermanns 2014. The repo concedes this. |
| Censi and probabilistic-automaton encodings; strong-bisimulation non-equivalence (Joint success and budget encoding) | Checked; the bisimulation argument is correct | Useful negative result: dispels the earlier "existing frameworks can't express X" idea | Censi; Kwiatkowska et al. 2013; Turrini–Hermanns |
| **U1** quotient sufficiency (Task structure:11–18) | **Work-only part checked by hand and numerically.** ℓ = Σ π_xQ_xy φ(u_x,u_y) equals the learning rate; φ is jointly convex, and forward lumpability plus reversibility give the weighted-mean identities, so ℓ ≥ ℓ̄. I also verified by hand that the lift U′[x,i]=π_xŪ[f(x),i]/π̄_{f(x)} is stationary; this needs reversibility, as stated. 50 random lumpable chains pass. **Not checked:** the K8 activity term V̄ atanh(V̄/2A) (rests on Dechant 2022), and the "rate-cap variant" (line 20). | Correct, modest: a data-processing/lumpability statement for learning rates | Lumpability (Kemeny–Snell; Burke–Rosenblatt); coarse-graining of entropy production (Esposito 2012); learning-rate bounds (Barato–Hartich–Seifert 2014; Horowitz–Esposito 2014) |
| **U2** parity separation: joint F⁻¹(w/n) vs local [F⁻¹(w/n)]ⁿ, mixture bound ≤ 3w/(4n), finite witness (Task structure:22–71) | **Checked by hand and independently.** I built the 8-state generator: C=4/121, w=(2/11)ln(3/2), A/r=106/11, and local detailed balance holds. E[Y\|Z]=∏E[Xᵢ\|Zᵢ]. T1 per component plus Jensen and AM–GM give the local bound. F(s) ≥ s+s²/3 gives the 3/(4n) bound, and the efficiency function is monotone. 300 random 2–4-state local driven devices all satisfy C₁C₂ ≤ [F⁻¹(w/2)]² and C/w ≤ 3/8. The bound 3/8 is loose: the true supremum for n=2 is ≈0.248, so the real gap is larger. Correct. | Real but narrow. The joint class gets an uncharged energy term ∝ M·X₁X₂ that *is* the parity gate; the local decoder is free. It is an access-constraint theorem, as the note itself says (line 73). | T1 rests on established learning-rate bounds. Product-of-correlations behavior of parity/characters is folklore (XOR lemmas, noise sensitivity). Closest thermodynamic precedents: Boyd–Mandal–Crutchfield 2018 (modularity) and Kolchinsky–Wolpert 2021 (protocol constraints, PRX 11:041024). The latter is cited only in passing, but it is the closest framework-level match to "interaction constraints change achievable work". Novelty of the exact frontier: plausible but unestablished. |
| T1 tracking bound (prerequisite; Thermodynamic tracking bound:49–80) | Proof skimmed and correct: bipartite second law, learning-rate identity, then Jensen on F | Foundation of U2 | First step is Horowitz–Esposito / Barato–Hartich–Seifert; the Jensen step to F⁻¹ is a small addition |
| "Thermodynamic Blackwell substitution" (Unified:132; Access-constrained:§2) | **Skimmed only.** The construction K′_a=Σ_b D[a,b]K_b plausibly preserves effective rates, and log-sum then gives no greater heat. Logic looks right. **Not audited (other cluster).** | Only the "garbling ⇒ dominance" half; the converse, which is the substantive half of Blackwell, is absent | Blackwell; Le Cam; coarse-graining entropy production |
| Sections 8–15 of Unified (S-series, K8, rare pulses, bounded bias) | **Not checked (other clusters).** | — | — |

## 3. Errors, gaps and overclaims

I found no mathematical errors in the C1 results I checked. The problems are framing, scope and missing foundations.

1. **The title and role overclaim.** `03_Theory/Unified computational theory.md:1` ("Unified computational theory: task, mechanism, resources and composition") and `README.md:13,45` ("formal bridge", "Integrated theory milestone") describe a definitions list plus known lemmas. Unified:134 ("now has a substantive integration theorem") overstates it: the integration is a convex flow program at fixed posterior, plus the easy half of Blackwell.
2. **There is no composition semantics.** Unified:61 defers composition to each model. The repo has no interface typing, composition operator, monotonicity or closure theorem. Censi has series, parallel and feedback with fixed-point closure; contract algebras have refinement-under-composition. So the framework cannot "predict how combining systems changes behavior" (Plan:183), except inside specific CTMC wirings (serial refresh, fan-out), which belong to other clusters.
3. **"Capability" is undefined.** Glossary:12 says "how to quantify or compare capabilities remains open". Unified:15 gives a one-line gloss. In practice capability = V, so it is not distinct from the achievable region, and Plan level 6 versus level 8 (capability vs task) collapses.
4. **The founding question is sidestepped.** Unified:20 cites Horsman et al. in one sentence, then fixes the interpretation via the task. Searching the snapshot for Putnam, Searle, triviality/pancomputationalism, Chalmers and Piccinini finds nothing; one note (Miłkowski) covers the mechanistic critique. The decoder is "unrestricted" (Unified:39; Task structure:7,32). That directly violates the Plan's own Phase II completion criterion, "without hiding computational costs in their encoders, decoders or external controllers" (Plan:144). With free decoders and freely chosen Hamiltonians, the triviality worry is live: in U2 the "computation" sits in the admissible energy function.
5. **"Computation" has silently become stationary inference.** Every theorem concerns a stationary memory estimating or predicting an exogenous Markov source. The repo has:
   - no input→output function evaluation on demand;
   - no finite-time or transient protocols (where Landauer and erasure live);
   - no algorithmic or complexity resources;
   - no reuse cycles;
   - no learning.

   Research statement:39 promised "open, finite-state stochastic input–output systems"; the delivered class is much narrower and is never re-justified as representative of computation.
6. **An overgeneralized sentence.** Task structure:73 says "locality of input interaction imposes a multiplicative information cost for a nonlinear task". This is proved only for parity of independent inputs, a character. For AND, majority or correlated inputs, the product formula does not hold. It should say "for parity".
7. **Audits are not independent.** Thermodynamic tracking bound:20 says "independently refereed", and Theorem register:22–32 says "audited" or "independent Claude referee", but these are other agents in the same pipeline. Unified:3 says correctly that they have "not received a separate referee". The notes are inconsistent on this.
8. **The prior-art comparison is thin where it matters most for a unified framework.** There is no engagement with:
   - resource theories (Coecke–Fritz–Spekkens; Chitambar–Gour), which appear only in the Plan's list;
   - contract-based design or assume–guarantee for physical systems beyond the probabilistic automata of Kwiatkowska et al.;
   - full abstraction / contextual equivalence, the original target;
   - Le Cam deficiency as the approximate tool;
   - Kamenica–Gentzkow, whose posterior-feasibility result (Bayes-plausible posterior laws) underlies the "posterior ensemble" framing.

   Boyd–Mandal–Crutchfield is waved off as "relevant but not identical" (Unified:99) without a theorem-level comparison.
9. **Unpriced resources make every design conclusion model-internal.** The repo acknowledges this (Unified:73, 93; Project goal:16). Joint coupling, branch preparation and labels, decoders, source maintenance and readout are free in U2 and U4, so "architecture separations" are separations of access assumptions.

## 4. Strongest and weakest parts

**Strongest:**
- U2 is a clean, fully analytic, mixture-robust separation. It explicitly refuses the "low work implies weak coupling" shortcut and is honest about scope.
- U1 is a correct and reusable reduction.
- The Joint-success encoding and strong-bisimulation check are a useful negative result: the repo tested and withdrew its own "existing frameworks can't express this" idea.
- Calibration language is generally good ("no novelty claim", "not a hardware ranking").
- The Project-goal diagnosis ("too many results, no spine") is accurate self-criticism.

**Weakest:**
- The framework layer itself has no definitions precise enough to carry a framework-level theorem and no composition algebra.
- The philosophy of computation is absent apart from citations.
- The narrowing to stationary tracking of telegraph signals was never argued to be representative of computation.
- Sections 8–15 of the "theory" note are a changelog of downstream results appended to the core, not an integrated theory.

## 5. Ambition vs delivery

The original conversation's ambitions were:
- physical neural networks and heterogeneous substrates (photonic, analog, neuromorphic, chemical, biological);
- computational phase diagrams;
- contextual dominance with a sound and complete abstraction α, i.e. α(A)⪰α(B) ⇔ A⪰_K B, which is the conversation's own stated "first major result";
- lifecycle and learning costs.

The Plan has 11 levels, 7 questions and 7 phases.

Rough tally of the 7 questions:

| Question | Status |
|---|---|
| Existence | Not addressed |
| Realization | Sidestepped |
| Capability | Partially addressed: posterior law / M_Z in one class |
| Resources | Partially addressed: mean work, activity, state count; no time, latency, precision, hardware or control |
| Suitability | Partially addressed: in-model task contrasts (parity vs value, present vs change detection) |
| Composition | Partially addressed: in-model serial/parallel CTMC wirings; not checked here |
| Optimality | Partially addressed: exact frontiers in tiny classes |

So 0 of 7 are fully addressed and about 4–5 are touched in a narrow class. By phase:
- Phase V (learning) and level 10: nothing.
- Phase VII domains: none in realistic form. There are toy RC and two-state chemical models; no digital, photonic, neuromorphic or quantum.
- Heterogeneity: the repo itself concludes U2 does *not* show heterogeneous substrates are useful.

The narrowing is sensible as an entry point. Finite stochastic thermodynamics gives principled, model-internal costs, and the Plan (§7) itself recommends finite-state stochastic systems. It is a poor proxy for the stated goal, for three reasons:
- the task class is passive inference, not computation;
- all interface costs that decide real architecture questions are set to zero;
- the five-day output is about 70 S/K/T-numbered results in sensing thermodynamics, a mature field (Still et al.; Barato–Seifert; Hartich; Ouldridge; ten Wolde).

The nearest delivery to the original "first theorem" (abstraction preserving dominance under composition) is the S16–S19 serial-refresh descriptor with an operational converse. That deserves to be restated as a restricted full-abstraction theorem; it is not checked here.

## 6. Recommendations

1. **Retitle honestly.** For example: "Thermodynamic resource frontiers for stationary inference by finite stochastic memories". Present the "unified theory" note as a notation and methodology appendix, and move the changelog in §§8–15 out of it.
2. **Prove one framework-level theorem of the original form.** Fix a typed context class K (e.g. serial compensated refresh plus fan-out, as an explicit composition operator on open CTMCs, or a Markov-category / Censi design-problem semantics with dynamical interconnection). Define ⪰_K and prove α(A)⪰α(B) ⇔ A⪰_K B for a stated α. S16–S19 may already contain the pieces. This would be a genuine contribution at the abstraction/semantics boundary.
3. **Prove the converse of thermodynamic Blackwell.** If memory access O_A dominates O_B for all tasks at equal heat and activity, must O_B be a garbling of O_A? Or is there a thermodynamic counterexample? Either answer is publishable-grade and is what a "unified" Blackwell–thermodynamics bridge would need. Also give an approximate Le Cam-deficiency version with heat.
4. **Price the interaction and the decoder.** Implement the three-body parity coupling from two-body interactions plus ancillas, with charged work, activity and states. Charge decoders, e.g. by a complexity or thermodynamic readout model. Then show whether U2 survives. Compare at theorem level with Kolchinsky–Wolpert 2021 (protocol constraints) and Wolpert–Kolchinsky circuit thermodynamics.
5. **Engage the implementation problem.** State which account is adopted (Horsman-style user-relative encoding with a tested theory). State what restricting decoder classes does to triviality worries. Add at least one non-inference computation: finite-time evaluation of a Boolean function with reuse, where Landauer/erasure costs appear, so the framework is tested on something recognizably computational.
6. **Recast mixtures and garbling as a resource theory.** Name the free operations (labeled randomness, garbling, compensated refresh), the monotones (heat, learning rate) and the convertibility preorder, then compare with Coecke–Fritz–Spekkens / Chitambar–Gour. That would place the framework relative to existing unifying formalisms instead of beside them.
7. **Get one external human referee** for U1, U2 and K8 before any novelty claim. Fix the wording on "independent" audits.

Not checked by me: K8 and the activity part of U1; the U1 rate-cap variant; the Access-constrained theorems; everything in Unified §§8–15; the cited 2026 papers; the PDF in the repo root.
