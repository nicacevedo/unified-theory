# Referee report, Cluster A (Track I: thermodynamic tracking and activity frontiers)

My own scripts are in `checks/A/check{1,2,3}.py` (in this review folder). I also reran the authors' `tracking_bound.py`, `tracking_frontier.py` and `track_i_frontier_audit.js`, and all of them pass.

## 1. Summary

The cluster studies a toy model. A finite-state device Z is coupled bipartitely to an autonomous Markov signal X, which is usually a symmetric binary telegraph. One heat bath and local detailed balance are assumed. The task is a one-time estimate of the current X from the current Z.

It shows three things:

1. **Work bound (T1).** Dissipation in the device, W/θ, is at least the learning rate, which is r·E[m atanh m] for the telegraph. Jensen's inequality then gives the MSE bound C ≤ F⁻¹(b), with F(v) = √v·atanh√v. A fast binary memory approaches this bound.
2. **Joint work–activity bound (K2/K8).** If the total device jump rate A is also limited, the bound becomes W/θ ≥ ℓ + V·atanh(V/2A). Here ℓ is the learning term and V is the total absolute probability divergence induced by the signal. For any finite posterior ensemble this bound is exactly attained by a passive device whose transitions transport probability from states where the signal adds mass to states where it removes mass. The device must be built from prepared, non-communicating branches if the ensemble needs a "quiet" state.
3. **Decision-theory layer.** Because the posterior is sufficient for one-time decisions (Blackwell), the design problem becomes a convex program over posterior ensembles. This gives state-count compression, a closed-form multiclass frontier and some rate-cap bounds.

Everything I checked is mathematically correct. Nearly all of it is a direct and fairly elementary combination of known pieces:

- the Horowitz–Esposito / Barato–Hartich–Seifert learning-rate second law;
- Dechant's (2022) minimum entropy production at fixed activity and fixed dp/dt, including his conservative (detailed-balance) minimizer;
- Jensen's inequality;
- Blackwell sufficiency;
- Carathéodory / time-sharing convexification.

The cluster is honest that it claims no novelty. Its main weaknesses are scale and framing:

- An 11.6k-word note spins out many near-trivial variants.
- Its "frontiers" are often attained only by non-ergodic prepared mixtures, which are really time-sharing.
- Its "audits" are by the same family of AI agents.

## 2. Results table

| ID | Plain statement | My verification | Significance | Novelty / closest prior work |
|---|---|---|---|---|
| T1 | W/θ ≥ r·E[m atanh m] ≥ r·F(C), so C ≤ F⁻¹(b). Strict for C>0. Supremum approached by a fast direct bit. | By hand (identity, Jensen, strictness, sharpness). Numerically: 3000 random 2–5-state devices (passive and driven, with parallel channels), 0 violations. | Modest | Step 1 is Horowitz–Esposito 2014 Eq. 11 and BHS 2014 Eq. 7. The Jeffreys form m·atanh m is BHS 2014 Eqs. 22–23. Jensen with F is a special case of known Jeffreys-vs-triangular-discrimination joint-range bounds (Harremoës–Vajda; Nishiyama 2022), and the BSC is extremal there. Fast-bit optimality within the bit is in Mancini–Marsili–Walczak 2015. Clean corollary, not a new principle. |
| T2 | b = F(C) + Jensen gap + σ_Z/r | By hand (identity) | Trivial | Bookkeeping |
| T3 | Future target: C_u = e^{−2ru}·C | By hand | Trivial | Becker–Mugler–ten Wolde 2015 structure |
| K1 | rC ≤ ΣJ·\|Δm\| ≤ 2A | By hand; numerically on random devices | Modest/elementary | Kinetic speed-limit style (Shiraishi–Funo–Saito 2018; Di Terlizzi–Baiesi 2019) |
| K2 | b ≥ inf_v v[atanh(C/v) + atanh(rv/2A)], plus the weaker closed forms | By hand (tilted Jensen, traffic, Cauchy–Schwarz/AM–GM for the C^{3/2} form). Numerically: no violations; quoted values 0.09464 and 0.13110 reproduced. | Modest | Direct sum of the learning rate and Dechant 2022 Eq. 38, σ* = 2χ*·atanh(χ*/χ) with χ* = V/2 on a complete graph |
| K3 | A prepared gated memory (quiet branch + direct bit) attains K2. Irreducible devices only approach it, with mixing time Ω(1/δ). | Gate algebra by hand. My own 4-state generator solve: C = 0.094636, A = 0.4375, b = 0.137327 exactly. Nonattainment argument read and plausible. | Modest | Time-sharing convexification (standard in information theory; concavification in Kamenica–Gentzkow 2011). The authors say so (frontiers:71). |
| K4 | Activity-only ceiling is min(1, 2A/r); not attained | By hand | Minor | Elementary |
| K5 | Direct bit is work-optimal iff A ≥ A_crit ~ 3r/(2C) | By hand (derivative at endpoint, small-a expansion). Numerically: A_crit = 22.2151 at C = 0.0625. | Minor | Follows from K2 |
| K6 | Classification: b ≥ v[atanh v + atanh(rv/2A)], attained by one bit | By hand | Minor | Follows from K2 |
| K7/K8 | Any finite posterior ensemble under (W, A) is feasible iff W/θ ≥ ℓ + V·atanh(V/2A). Product transport with passive energies E/θ = −log U + atanh(z)·sign(d) attains it. Irreducible attainment iff the compatibility graph is connected. Coarsening monotonicity. | By hand. Numerically: 300 random nonreversible 2–4-state inputs with 2–5-state devices, max error 3e-13 in stationary law, activity and work. Bound held on 3000 random devices. Irreducibility criterion read, not stress-tested. | Modest (the cleanest result in the cluster) | Lower bound = learning-rate decomposition + Dechant 2022 §V. Attainment = Dechant Eq. 42b (conservative forces −ln p + 2·atanh(q)·ψ, with ψ = ±½ on the complete graph). The authors' energy formula is exactly this. New only in that stationarity fixes dp/dt = signal divergence, plus the posterior / decision packaging. |
| K8 decision layer | Convex program W*(R,A); d+K+1 state compression; action-tuple compression; joint convexity in (R,A) | By hand (perspective convexity, Carathéodory) | Minor–modest | Blackwell 1953; Carathéodory support bounds in information design; posterior-separable costs (Caplin–Dean; Morris–Strack 2019; Hébert–Woodford) are a close structural analog, and none of these is cited |
| Multiclass closed form | W*/θ = k(d−1)t·log[(1+(d−1)t)/(1−t)] + 2k(d−1)t·atanh(k(d−1)t/A) | By hand (ℓ, V, symmetrization, small- and large-w asymptotics, large-d limit). Numerically: explicit α/β realization for d=3 and d=4 matches law, activity and work to 1e-15. | Minor | Symmetric specialization |
| Rate-cap bounds | R ≥ k(d−1)/(dk+K); LP versions; joint flow program; log 20 example | Per-state bound by hand. B formula and log 20 example by hand (activity 1.5, caps satisfied). | Trivial–minor | Occupation-measure LPs for continuous-time MDPs |
| Asymmetric telegraph | Same as K8 with L(ν), v = E\|m−m₀\| | Divergence and information-flow identity by hand; simple bound by hand | Minor | Specialization |
| I2 | Passive region with modulation cap: vH ≤ b and 4H ≤ δ | By hand (b = ½E[m·g] ≤ δv/4; gate span 4·atanh η; activity+modulation optimum z = tanh(δ/8)) | Modest; the most physically motivated addition | Not seen elsewhere, but elementary |
| I3 | v ≤ tanh(δ/4), b ≤ (δ/4)·tanh(δ/4) | Inequality chain by hand. Witness certificate (D_h > 9.0675e-6) **not checked**. | Minor | — |
| S5 | Fixed-graph version: ℓ + 2J_G·atanh(J_G/A) | Read | Not new | This is Dechant Eq. 38/42b verbatim; the authors concede it |
| K9 sentinel | C = A/r in a singular limit | By hand | Trivial | — |
| Ring counterexample | Same one-time law and mean resources, different past-target capacity (0.07613 vs 0.02941) | Reproduced numerically: 0.076126 and 0.029410 | Trivial (obvious) | — |
| Binary MI / Jeffreys note | C/2 ≤ I ≤ C·log 2; J ≥ 4F(C) | By hand; examples reproduced | Standard | Textbook |
| Molecular-switch work | P_chem = N·r·(q/u)·kT·log[(α₀+gu)/(α₀−gu)] | Formula by hand; q = 2/31 **not checked** | Standard | Seifert 2012 conventions |
| Chemical LNA, noisy retention | Linear-noise mapping; Blackwell ordering | Read; numbers **not checked** | Standard | Elf–Ehrenberg 2003; Blackwell 1953 |

## 3. Errors, gaps and overclaims

1. **No mathematical errors** in anything I reconstructed. One trivial numerical slip at `Tracking and activity frontiers.md:38`: "C ≤ 0.11677" should be 0.11676 (root = 0.116761).
2. **Non-independent audits presented as independent.**
   - `Thermodynamic tracking bound.md:20` says "independently refereed".
   - The Theorem register rows K2–K7 say "Proved, audited".
   - `Track I frontier audit.md:3` says "reconstructed independently of their author".
   - All of these are AI agents from the same family working on the same text. The audit's "281/281 passed" checks only constructed examples, not optimality.
3. **"Attained" frontiers are attained only by prepared non-ergodic mixtures** (frontiers:56–71; Activity-limited:7; register K3).
   - Ensemble-averaged budgets are being compared. Each realization uses b/p and A/p.
   - If budgets are per-device hard caps, the gated "frontier" is not feasible.
   - The irreducible approximation meets the budgets only as long-time averages, with mixing time growing like 1/δ.
   - The headline "38% savings" (frontiers:~484) is a time-sharing artifact of this accounting. It deserves a much more prominent caveat than a later paragraph.
4. **"Different resources favour different architectures"** (`Activity-limited tracking.md:64–67`; frontiers:509–518). This is largely a restatement that the work-only optimum sits at A = ∞ (γ → ∞), combined with time-sharing convexification. It is true, but it is not a structural insight about architectures.
5. **Jump-like vs diffusive overclaim** (frontiers:19; Activity-limited:25). "Activity limits therefore separate jump-like from diffusive substrates in a way that dissipation limits do not."
   - Activity measured as jump count is simply undefined (infinite) for diffusions. That is a definitional artifact.
   - Diffusions have their own kinetic constraints, such as a mobility / diffusion-coefficient bound or traffic analogs in TUR and speed limits. No separation has been shown.
6. **Novelty positioning is understated in places and incomplete in others.**
   - The Track I audit (line 81) checked Dechant only via the abstract and slides. The proof-closure note §6 later reads §§IV–V.
   - Even so, the notes describe K8's transport term and the passive construction as "closely related". In fact K8's passive energies are Dechant's Eq. 42b with the Kantorovich potential ψ = ±½.
   - The whole K8 lower bound is the sum of two known terms. The only additional observation is that at stationarity the device's required dp/dt equals minus the signal-induced divergence.
   - The decision-theory and convex-program layer omits the closest economics literature: information design, rational inattention with posterior-separable costs, and Morris–Strack.
7. **The accounting of W is easy to misread as a device cost.**
   - For passive devices all of W is supplied by whoever switches the signal's energy landscape. In sensing, that is the environment, not the sensor's fuel.
   - The notes say "W_tot = Q̇ into the device's bath" correctly. But "work budget" language (b as a budget the designer allocates) treats signal back-action as a designer-controlled resource.
8. **Physical demands of the attaining constructions are unpriced.**
   - The signal must impose arbitrary x-dependent energies (−θ·log U + …) and x-dependent topology / prefactors.
   - The energy gaps diverge near the high-accuracy limits (frontiers:323).
   - A three-way branch label must be read for free.
   - I2 is the only place where one interface constraint (modulation span) is priced.
9. **Bloat.** The κ-family, asymmetric telegraph, multiclass asymptotics, multiple rate-cap LPs and long caveat paragraphs dilute a result that could be stated in one page. Several sections are explicitly "not audited" (frontiers:11), yet the register gives them a status label that suggests they were.

## 4. Strongest and weakest parts

**Strongest.**

- **The posterior-ensemble characterization (K7/K8).** For the declared model class, the set of feasible one-time experiments under mean work and activity budgets is exactly {ensembles with W/θ ≥ ℓ + V·atanh(V/2A), V < 2A}. It is attained by an explicit passive device, and there is an exact irreducibility criterion.
  - It is correct; I checked it on random nonreversible inputs.
  - It is clean, and it makes the design problem convex.
  - It is a genuine, if modest, synthesis of stochastic thermodynamics and statistical decision theory.
- **I2 (modulation cap).** This is the most physically meaningful addition, because it prices an interface constraint and yields a real passive-vs-driven separation.

**Weakest / most inflated.**

- The activity-limited "architecture" narrative (sentinel and gating), which is time-sharing.
- The claim that activity separates substrates.
- The proliferation of variants presented as distinct results.
- The "audited / independently refereed" labels.

T1, the result the whole track is built on, is a two-line corollary of known results.

## 5. Conceptual and physical critique

**What the model leaves out.**

- Signal generation, and the signal's own dissipation for nonreversible Q.
- Readout, decoding and branch-label observation.
- Preparation and reset.
- Control of x-dependent topology.
- Finite-time and transient operation.
- Fluctuations of work and activity: only means are bounded, while real budgets are often pathwise or per-device.
- Multiple baths and chemical reservoirs.

**Whether the resources are physical.** Activity is not an energy. Real devices are limited by per-transition attempt rates and barrier heights, which is closer to the per-state cap K the authors treat separately. The total-activity budget is a modeling choice whose physical justification is not argued.

**Transfer to real devices.** Conclusions do not transfer without:

- evidence of bipartite coupling;
- evidence of local detailed balance at a known temperature;
- an exogenous telegraph-like signal;
- measured heat or work.

The notes state this honestly. The frontier is a benchmark for an idealized model, not a performance limit for hardware. The task (current-state, one-shot MSE or classification) also excludes the history and filtering tasks that matter for real sensing. Those are covered only by conjectures elsewhere.

## 6. What would most improve this cluster

1. **Compress the track.** Rewrite it as a single short paper-style note:
   - the model;
   - K8 as one theorem, stated as "learning-rate decomposition + Dechant Eq. 38/42b + stationarity", with explicit credit;
   - binary corollaries (K2–K6) as examples;
   - I2 as the physically motivated extension.
   Move the rest to an appendix.
2. **Replace "independently refereed / audited" labels** with "author-family check" until a human or truly independent review exists.
3. **Separate ensemble budgets from per-realization budgets.** State the frontier for each. Bound the per-device budget version, for example via the rare-gate family with explicit finite-window resource fluctuations. Also bound the mixing time of every near-frontier irreducible device (the conductance argument flagged as open).
4. **Add the missing prior art** and say precisely what is not implied by it:
   - information design / rational inattention (posterior-separable costs);
   - Van Vu–Saito 2023 PRX (optimal-transport unification);
   - Remlein–Weissmann–Seifert 2021 (optimality of conservative driving);
   - Matsumoto–Sagawa 2018 (sufficient statistics in sensory thermodynamics).
5. **Price at least one more interface constraint**, such as rate prefactor bounds k_max or barrier limits combined with the modulation cap. Then compare against a concrete physical sensor, such as a receptor with a given binding-energy range, to show the frontier is informative there.
6. **Drop or soften** the jump-vs-diffusion "separation" claim. Alternatively, derive a genuine diffusive analog using the diffusion-coefficient traffic term.

**Not checked by me:** the I3 interval witness certificate; the RC quadrature values; the biased-prior constant K(m₀) ≈ 0.59175 and the κ-family threshold numerics beyond the small-a expansion; the U1/lumpability material; the numbers in the molecular, chemical and retention notes; Chen–Limmer 2026; and the rare-gate convergence argument beyond reading it.
