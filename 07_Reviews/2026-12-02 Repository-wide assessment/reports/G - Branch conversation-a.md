# Referee report G: branch conversation-a/foundations-2026-12-02 (5 commits, 925 added lines, new files only)

Snapshot: branch `conversation-a/foundations-2026-12-02` at 731a960 (main 6c4780d plus 5 commits). My scripts: `checks/G/G_check.py`, `lift2.py`, `lift3.py` in this review folder (run with Python 3 plus numpy, scipy, sympy, mpmath). The repository was not modified.

## 1. Plain summary

The branch asks when a driven Markov interface (input X, output Z, specified by its whole visible path law) can be replaced by a **passive** device. Passive means detailed balance at each fixed input, so the only work comes from the input changing device energies. The question is also what the replacement costs in work, coupling (input energy-modulation span B), rate cap K, state count and stored free energy. The branch does this in four steps:

- **A (exact):** Hidden states never help exact realization. Exact passive realization requires every fixed-input target generator to be reversible, and then the direct realization minimizes every resource at once.
- **B (prepared, finite horizon):** The minimal (initial free energy + work)/H tends to the target's excess entropy production rate w. The upper bound is a passive device running on a prepared "energy ledger"; the converse is a second-law / path-irreversibility bound. Log state count and energy span can be traded one-for-one.
- **C (stationary):** Any target can be approximated in local path TV by a stationary passive device with fixed rates, fixed modulation and bounded power, using O(log(H/ε)) states. A capacity lower bound of Θ(log 1/ε) holds in a joint regime.
- **D (headline):** For binary input the exact *relaxed* (K→∞) stationary power–modulation frontier is W_rel(B) = w + D(t*(B)) for B > Bmin, with a sharp zero-gap threshold Bcrit = w/(J t0). Below Bcrit, any fixed rate cap K gives a strictly higher cost (the "finite-speed price").

Overall the mathematics I checked is correct. The results are a coherent, modest advance inside a highly idealized model: kinetic gating is free, and hidden state count, graph degree and fabrication are unpriced. Most ingredients are standard, and several notes miss obvious prior art.

## 2. Results table

| Result | Statement (short) | My verification | Significance | Novelty |
|---|---|---|---|---|
| §1 correction (Stationary contextual substitution:10-17) | The stationary conditional-mean rate q̄ uniquely minimizes forward KL(P‖M_g) over homogeneous macro CTMCs; exact Pythagorean identity | Re-derived by hand: the expected jump counts and occupation times under P are flux-matched. **Correct**, so the old sentence is wrong | Small but real fix | Standard (KL projection onto a Markov family; Geiger et al.) |
| §2 D_H, filtering identity | H·E_lift − D_H = ∫E φ(r,a) ≥ 0 | Re-derived (the cross term vanishes by conditioning). Correct | Useful certificate hierarchy | Standard point-process KL |
| §3 4-state witness | Driven, nonreversible micro chain whose stationary projection is exactly a rate-2 symmetric bit; work (ln2+ln3)/2 | Checked by hand: the intertwining conditions hold, and the EP sum matches | Nice counterexample to "lift residual = cost" | Weak lumpability is classical |
| A1 | Direct realization minimizes states, activity, exit cap and K8 work simultaneously | Hand check | Low (immediate corollary, as the note admits) | Known ingredients |
| A2–A3 | Exact passive realization ⇔ each g_x is reversible; hidden states don't help | Proof sketch checked | Moderate | Kemeny–Snell plus reversible projection; **overlaps main's P1 forest lemma (not cited)** |
| A6 | Two-lag defect bound sqrt‖D‖/t ≤ ‖L‖ ≤ e^{2Kt} sqrt‖D‖/t; E_eq ≤ √m‖L‖ | Re-derived both inequalities (integral formula for the log, Gershgorin, Cauchy–Schwarz). Correct | Nice rate-floor-free certificate | Plausibly new as stated; techniques standard |
| B1–B2 | inf (F(0)+W/θ)/H → w; adjacent-block EP identity; observable certificate | Re-derived the identity (it is the Esposito–Van den Broeck 2011 balance); the script passes | Clean | The converse is Kawai–Parrondo–Van den Broeck / Roldán–Parrondo plus E–VdB 2011; the lift is Wang–Qian |
| B5 | Sharp leading-order trade-off between log N and energy span | Bound trivial; construction plausible; script passes | Moderate | Energy versus entropic "fuel" is known in spirit (information reservoirs: Mandal–Jarzynski 2012, Barato–Seifert 2014; Deffner–Jarzynski 2013) |
| C1–C4 | Stationary passive local-TV approximation with fixed caps; N = O(log((H+log 1/ε)/ε)) | Script passes; Lyapunov constants **not independently checked** | Moderate (closure of passive laws) | Hidden pump / flashing-ratchet mechanism is known; the quantitative form may be new |
| C5 | Θ(log 1/ε) capacity in a joint regime | Converse argument checked | Moderate | Probably new in this form |
| C7 | Reflection-defect floor Σ ≥ 2[−E f(A)f(B)]_+; ring example | Inequality and ring numbers re-derived (C(2τ) = −0.12293) | Modest; very loose (0.235 vs 4.16) | Related to Dechant 2023, Ohga–Ito–Kolchinsky 2023, Oberreiter–Seifert–Barato |
| **D2–D3 converse** | W/θ = w_c + D_in + D_dev ≤ BJt; minimal D_in at fine TV t is water-filling D(t) | **Independent:** 400 random passive chains satisfy W = EP, W ≤ BJt and W ≥ w_c + D(t) (minimum slack −1e−15). Water-filling equals a generic SLSQP optimum to 10 digits | Core of the headline | Generalizes main's Track I audit §4 (b ≤ (δ/4)tanh(δ/4)), uncited. The Jeffreys–TV minimum is Gilardoni-type |
| **D3–D5 relaxed frontier** | W_rel(B) = w + D(t*) for B > Bmin; Bcrit, Bmin | **Independent (mpmath, 40 digits):** Bcrit = 5.1371292153, Bmin = 4.1444720324, W_rel values and uninformative Bmin = 5.5868446188 all match D8 | Main result; exact within the model | Likely new as a formula; the mechanism resembles flashing ratchets / autonomous demons |
| **D4 lift (achievability)** | Passive reservoir lift reaches work → w at fixed K when strictly harvestable | **Independent reimplementation.** On A5 it reproduces convergence (pair TV 0.033 → 0.0015, work → 0.855). **On a new 2-state target the note's (η, δ) schedule fails** (pair TV 0.13–0.18, work 0.10–0.19 vs w = 0.236). In the proof regime δ = η^{3/4} it converges, slowly (TV 0.017 → 0.009, work 0.226 → 0.229) | Proof OK; numerics misleading | — |
| **D6 finite-speed price** | For Bmin < B < Bcrit, W_B(K) > W_rel for every finite K | Re-derived the balance, Pinsker and Markov-triple steps. **Independent:** the finite balance inequality holds on 400 random chains; the triple moment converges (7.18 → 7.79 → 7.86). In the D5 family d·γ → 0.52, i.e. the price scales as 1/K | Qualitatively solid; the quantitative bound is weak | Expected in spirit (finite-time Landauer ~1/τ; Shiraishi–Funo–Saito-type step). The Markov-triple moment trick is a nice touch |
| D7 | General-input zero-gap LP criterion | Not checked beyond reading | — | — |

## 3. Errors, gaps, overclaims

1. **Correction not propagated.** The branch only adds files. The incorrect sentence "It need not minimize the exact projected path KL" remains at `Constructive resource-preserving reduction.md:30` on main, on this branch, and on `research/interface-continuation-20261130`. Theorem register line 201 and the historical audit line 143 are not annotated either. AGENTS.md asks for revisions to be labelled in place.
2. **The D8 numerics are outside the proof regime** (`Stationary power coupling frontier…md:64,70,132`). The proof needs η/δ → 0 (δ = η^{3/4}). Every listed run has η/δ ≥ 1.25, so at the interface the shift jumps by several levels and some reverse channels are missing entirely. Convergence on A5 is target-specific: with the same schedule my 2-state target (g_0 = [[0,2],[1,0]], g_1 = [[0,1],[3,0]], q = 1) has the reservoir trapped at the interface (sd ≈ 3–5 levels) and O(0.15) visible error. The numerics therefore are not evidence for the general D4 construction. The proof itself appears sound, but convergence is slow (error ~η^{1/4}).
3. **The quantitative D6 bound is weak and its scaling is unstated** (`:111-117`). With C_K ∝ √M, the bound gives only d ≳ (2J(t−t0)/C_K)^4 ∝ K^{−2}, whereas the natural construction shows d ∝ 1/K. Line 16's "quantitative implicit bound" should say so. W_B(K) in the intermediate region and at B = Bmin are open, as admitted. So the physically relevant fixed-rate frontier is **unknown**: the "sharp frontier" is a quasi-static (K→∞) object.
4. **Missing internal prior work.** D2–D3 generalize main's `Track I frontier audit.md` §3–4 (I2/I3: b ≤ δv/4, v ≤ tanh(δ/4)); A2 overlaps main's P1 forest lemma (`Passive versus driven separation.md` §2). Neither is cited, and the new notes contain **zero markdown links**.
5. **Missing external prior art:**
   - Esposito–Van den Broeck 2011 (EPL 95, 40004), which is exactly the B2 balance.
   - Kawai–Parrondo–Van den Broeck 2007 and Roldán–Parrondo 2010 (observable KL ≤ dissipation).
   - Flashing/stochastically switched ratchets (Astumian–Bier 1994; Reimann 2002 review), Verley–Van den Broeck–Esposito 2014 (stochastic driving), and Mandal–Jarzynski 2012 and Barato–Seifert 2014 (information reservoirs, for B5).
   - Finite-time Landauer and optimal protocols (Schmiedl–Seifert 2007, Aurell et al. 2011, Proesmans–Ehrich–Bechhoefer 2020), for the 1/K analogy in D6.
   - Vu–Hasegawa speed limits; Dechant 2022 (minimum EP / Wasserstein); Reeb–Wolf 2014 (the finite-reservoir role of N in B5 is analogous but distinct).
6. **Unverifiable citations** (post-June-2026, beyond my knowledge cutoff):
   - Aznagulov arXiv:2609.14623 (`Finite-horizon…md:85`; `Stationary passive…md:104`).
   - The `hexagonmath.org/2611.00658v1` "preprint index" (`Stationary passive…md:106`), which is not arXiv and should not be relied on.
   - PMC13067933 (`Minimum resources…md:90`).
7. **Process language inside research notes.** "Conversation A/B" appears in the title and role text (`Stationary contextual substitution.md:1,3,6`).
8. **Idealization caveats are stated but easy to lose.** Free input-dependent kinetic barriers, an unbounded stable-energy span, and unpriced hidden state count and graph degree (D4 uses 49k states) all apply. "Passive" here includes an infinitely powerful autonomous input. These are honest in the text (`:134`) but should appear in any summary.
9. **Proofs are extremely compressed.** The D4 boundary-concentration lemma (`:79-82`), the C3 constants, B4 and D7 are not independently checked by me.

## 4. Strongest / weakest

**Strongest:**
- The D2–D3 converse together with D5 gives a clean, exactly solvable relaxed frontier. I verified it independently, including on random passive chains.
- The §1 correction is right.
- The D6 idea (the Markov-triple moment E[r s] = a a′ plus a fixed rate cap forces hidden exit rates to be constant) is elegant and correct in outline.
- A6 is a tidy operator inequality.

**Weakest:**
- The D8/C8 numerical "evidence" runs outside the proof regime and does not generalize.
- The quantitative D6 bound is weak.
- B1/B5 largely repackage known second-law and information-reservoir facts.
- Literature coverage of stochastic thermodynamics is thin, including the project's own prior results.

## 5. Relation to the project and merge-readiness

The branch directly targets the central substitution question: when a cheaper, undriven component can replace a driven one in a declared class of contexts, preserving the full visible path law and resources. It is the most direct formal treatment of that question in the repository. Context classes are limited to LDB-compatible loads that cannot see the hidden ledger (A4, B6, C6), with no uniform contextual power optimum.

It does not duplicate `research/interface-continuation-20261130`, which works on access-constrained equivalence, pulse access, memory order and cycle affinity. Both branches fork from main 6c4780d, and this branch adds new files only, so there are no textual conflicts.

**Not merge-ready as stated.** It can be merged as clearly labelled "author drafts" after:
- (a) propagating the §1 correction to `Constructive resource-preserving reduction.md:30` (main and research) and annotating the register;
- (b) adding theorem-register and research-journal entries plus links;
- (c) rerunning or relabelling the D8 numerics in the proof regime;
- (d) citing the Track I audit, P1 and the external prior art above;
- (e) removing the "Conversation" framing.

## 6. Recommendations

1. Apply the §1 correction in place, on both branches.
2. Recast D4 numerics with η/δ < 1/2, and report the counter-target failure as a warning about interface design.
3. Next research target: the fixed-K frontier W_B(K). Conjecture W_B(K) − W_rel = Θ(1/K), consistent with my d·γ ≈ 0.52 observation. Compare with finite-time Landauer scaling.
4. Price the hidden state count and kinetic gating before claiming physical relevance.
5. Get an independent proof audit of D4's boundary lemma and D6 before any novelty claim. Read Esposito–Parrondo 2015 (hidden pumps) and the ratchet literature in full.

**Not checked:** C3 explicit constants, the D4 boundary lemma in detail, D7, B4 martingale constants, the C5 compactness argument, A4, and all post-cutoff citations.
