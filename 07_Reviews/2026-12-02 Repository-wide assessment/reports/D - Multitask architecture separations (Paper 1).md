# Referee report, cluster D: multitask architecture separations ("Paper 1")

Scope: `06_Manuscripts/Task-dependent resource frontiers.md` §§1–7 (the manuscript), Referee handoff, the theory notes for S1–S15, the four review journals, and the four scripts. All paths below are relative to the research snapshot (branch `research/interface-continuation-20261130` at a7ce0db, which contains main up to 6c4780d). My own code is in `checks/D/` (in this review folder) (s3.py, plp.py, jlp.py, s8b.py, s12.py, s6.py, leak.py, leak2.py). I used Python 3 with numpy, scipy, sympy and mpmath.

## 1. Plain summary

The core mathematics checks out. I built the S3 four-state integrated device myself from its description and confirmed every number exactly with sympy:
- stationary masses 5/32 and 1/32;
- posterior (a,b,c) = (1/2,1/2,1/2) and capacities 1/4, 1/4, 1/4;
- activity exactly 20;
- heat = source work = ½ln(205/39) = ½ln5 + atanh(1/40) = 0.8297241665;
- device entropy production atanh(1/40).

The lower-bound side is also correct:
- F(s) ≥ 0.7s + s² holds on [0,1); the minimum of the truncated series g is 0.72066 at s ≈ 0.661.
- The step from that inequality to w ≥ 0.85 is sound: every local or parity atom satisfies L ≥ 0.7(k1+k2) + 2k12, then you average.

S7′ (0.8762675 for H/P), S8b, S12 and S15 all reproduce. All four scripts run in under 1 second and pass. The 691-box Bernstein certificate does what is claimed, and I found no soundness bug in it.

The significance is modest and the framing is inflated:
- **The gap is small.** The separation is about 0.047 k_BT per input correlation time, about 5%.
- **It is entirely a "learning-rate" effect.** It exists already with unlimited activity: the J work-only value is about 0.805 against about 0.876 for P/H.
- **It depends on how the classes are defined.** Demands are averages over visible prepared mixtures, so the specialist optimum time-shares: about 38% of runs use a local pair, about 62% a parity-only bit.
- **It is fragile under leakage.** In the S12 family it survives kinetic leakage only up to ε ≈ 1.6×10⁻³, which means the gating needs about 600:1 selectivity.
- **Excluded costs swamp it.** A fixed readout (S15) adds about 3 k_BT per correlation time. The explicit communication model (S13) costs more than 134.

The underlying mechanism is simple. A memory whose two bits have positively correlated errors reads parity better than independent sensors at the same marginal accuracy. Kinetic gating produces those correlated errors more cheaply than adding a parity specialist.

The math is publishable as a short, focused paper (PRE, J. Stat. Mech. or NJP level), provided it is rewritten. In its current form the manuscript would be rejected for presentation and scope reasons, not correctness.

## 2. Results table

| Result | Statement (short) | My verification | Significance | Novelty (my judgement) |
|---|---|---|---|---|
| K8 identity (used by S3) | W/θ = ℓ + σ_Z; W/θ ≥ ℓ + V·atanh(V/2A), and this is attainable | Checked on the S3 witness: heat = ℓ + σ_Z exactly. Binary and parity normalisations ℓ = f(a), 2f(s) re-derived. General proof not re-proved line by line | Foundation | ℓ is the learning rate / information flow (Barato–Hartich–Seifert 2014; Horowitz–Esposito 2014). The transport term is Dechant 2022 / Vu–Saito. Manuscript concedes this |
| S1/S8a posterior program | Exact minimum over posterior measures; ≤ d+K+1 atoms | Logic read and sound. Grid LP gives J work-only ≈ 0.80472 (consistent with the witness L = 0.80472) and J(α=20) ≈ 0.8266 < 0.8297 | Useful reformulation | Structurally Bayesian persuasion / rational inattention with a posterior-separable cost plus a nonseparable traffic term (Kamenica–Gentzkow 2011; Caplin–Dean–Leahy). **Not cited anywhere in the repo** (grep). Blackwell is cited |
| S2 L/P frontiers | Exact atom programs; local sufficiency when d12 ≤ d1·d2 | Atom normalisations re-derived. Grid LP gives P work-only ≈ 0.87629 at d = ¼ | Clean | Incremental |
| **S3** | Integrated witness w = 0.829724 at α = 20; every P needs w ≥ 0.85 | **Verified exactly**, both sides. Rational enclosures at Simultaneous:88 also check (log5 < 13/8; atanh(1/40) ≤ 40/1599) | Correct but small (2.4% margin to the 0.85 bound; true P optimum ≈ 0.8763) | Concrete certified example; likely new as a specific statement. Qualitatively anticipated by cooperative sensing (Ngampruetikorn–Schwab–Stephens 2020) and modularity dissipation (Boyd et al. 2018) |
| S4/S6 hybrid | Exact q-recursion; C_i ≤ S_i(u); w ≥ ΣF | Independent 32-state generator: 400 random parameter sets, min(S−C) = 1.6e-5 > 0 and min(W − bound) > 0. Reproduces the S4 candidate (1.0767). certify_hybrid passes (48,000 nonneg monomials) | Needed for S7′ | Technical |
| S7′ | Every H/P mixture needs w ≥ 0.8762675 | review_hybrid_tight passes: 36 leaves, negative control refuted at 0.8766275. Grid LP: H ≈ 0.87644, P ≈ 0.87629 (upper estimates) | Bracket of about 1e-4 is tight | Technical |
| S8b | lim α(w_L − w0) = (a+b)²/2; J beats L at large finite α | Limit proof checked (F″ ≥ 2/3, Jensen → concentration, H_α(v) ≥ v²/2α). LP: square-graph 2J = a+b; complete graph = D for (0.6,0.6), (0.5,0.3), (0.8,0.2) | The J gain comes **only** from two-bit jumps counted as one unit of activity (complete graph) | Minor |
| S11/S12 | Additive energies suffice; leakage law (1,t,t,th)/N; c − a² = 4t(h−t)/N² | Formulas match a full 16-state generator for ε = 0…1. Algebra for c − a² re-derived | "Robustness" is very narrow: the best single-branch design loses to 0.8763 at ε ≈ 0.0016 (0.8619 at 1e-3, 0.8748 at 1.5e-3, 0.8857 at 2e-3) | Kinetic gating / facilitation is classical |
| S14 | Readout capacity attenuation, work and activity | Not re-derived independently; the script's internal consistency passes | Standard resolvent / PASTA bookkeeping | Low (copying and bipartite literature) |
| S15 | Every J0 mixture needs ≥ 3.5898; a P0 witness gets < 3.5857 | Script runs (0.6 s): 691 leaves, depth 19. Certificate logic audited (see §3). Feasibility bound 121/361 re-derived | Certified gap 0.004 on about 3.59 (0.1%); per the review the true gap is about 0.014. Only J0, not J | Low |

## 3. Errors, gaps and overclaims

No mathematical error found in S3, S7′, S8b, S12 or S15. The issues are interpretation, scope and presentation.

1. **"Simultaneous" demands are ensemble averages** (Simultaneous:7; manuscript:17, 66). With visible prepared mixtures, P meets the "simultaneous" demands by time-sharing. In the optimal P portfolio, about 62% of runs carry zero information about x1 or x2. Under a per-realization demand (every branch meets all three capacities), P reduces to single local pairs with w ≥ 2F(½) = 1.2465. Against the 0.8297 witness that is a far larger and more meaningful separation. The averaged convention makes the headline effect small and makes it depend on the classes. This is the most important modelling objection.
2. **The S3 interpretation** (Simultaneous:88, "advantage of integrating information within a device"; Certified:92). The mechanism is error correlation (c = ½ > ab = ¼) produced by kinetic gating: a double mismatch is frozen and a single mismatch is corrected fast. This is better described as "interacting versus non-interacting sensors". P also gets a parity input for free, while J must compute it physically. The classes are asymmetric in both directions.
3. **Overclaim about leakage** (manuscript:7 "survives positive leakage"; :94 "finite robust kinetic separation"). The separation holds for ε up to about 1.6×10⁻³ in this family; my SLSQP check (leak2.py) is not certified. The selectivity this needs is not free, and its cost is excluded. "Robust" should be replaced by the explicit threshold.
4. **S8b overclaim** (manuscript:80, "general structural distinction, not limited to …"). The strict J > L improvement uses diagonal jumps that change two bits in one counted event. :74 admits this, but :80 generalises it. Whether J improves on L with single-bit flips only (square graph) is not established.
5. **Effect size against excluded costs** (manuscript:84, Simultaneous:88). Δw ≈ 0.0465 is smaller than every modelled implementation cost elsewhere in the repo: the S13 flag implementation costs over 134 extra and over 4000 jumps; the S15 readout about 3.6. The manuscript says this (Simultaneous:111), but the abstract does not.
6. **"Independent" review language** (manuscript:84 "independently reconstructs"; :3; Certified:101 "were checked and are correct"). These are same-pipeline AI reviews. My check is the first that rebuilds the S3 generator and the S6 domination with separate code, and it agrees.
7. **S15 framing** (manuscript:7 "certified opposite comparison"; :102). S15 compares all of J0 with one P0 witness, while S3 compares one J witness with all of P/H. They are not mirror images. The 0.004 certified gap amounts to readout pricing of upstream symbol changes plus 66% idle time-sharing. The scoping at :104 is correct; the abstract wording still invites a misreading.
8. **S15 script gaps** (`04_Experiments/certify_interfaces.py:91–93`). The script does not assert positivity of D, A = D(1+3t) and N̄ on the open square. Positivity of A is needed for the tangent step; positivity of N̄ is needed for the log 77 lower bound. All are true: the factors are evidently positive, and N̄ ≥ 0 follows from H ≤ 1. Tangent-line integers are exact because zz = lcm of the denominators, so no rounding issue. The degree-(8,8) Bernstein subdivision is standard and the coefficients are exact.
9. **Citation issues.**
   - The 2020 Nat Commun paper is cited without authors (manuscript:13, :197). It is Ngampruetikorn, Schwab and Stephens.
   - The learning-rate literature is missing from the manuscript's reference list (Barato–Hartich–Seifert 2014; Hartich–Barato–Seifert 2016 "sensory capacity"; Brittain–Jones–Ouldridge 2017), as are Vu–Saito (PRX 2023 / PRL 2023) and the information-design / rational-inattention literature.
   - I did **not** re-open the primary sources this session; novelty judgements come from my knowledge of the literature.
10. **Scope creep and status noise** (manuscript:106–167, :175–219). §8 (S16–S26) is a different paper. Revision logs, commit hashes and review gates sit inside the manuscript body.

## 4. Strongest and weakest points

**Strongest**
- S3 is exact, elementary and fully verifiable by hand: a four-state passive device with explicit rates 41 and 39/5.
- The S6/S7′ certificates are rigorous computer-assisted proofs with a negative control. The H/P bracket is about 1e-4.
- The inverse-design posterior program (S1/S2) cleanly separates "what information" from "what dynamics".
- The authors are scrupulous about scope; S15 is a real self-falsification test.

**Weakest**
- The architecture classes are ad hoc, and the averaged-demand convention lets specialist portfolios time-share.
- The effect is small and comes from the learning term alone; finite activity barely matters.
- Leakage robustness is about 10⁻³.
- The physical significance is unassessed and, by the repo's own models, swamped by interface costs.
- Novelty sits in a worked example, not a general theorem. The general machinery is learning rate plus Dechant transport plus a Bayesian-persuasion-type convexification.

## 5. Would a referee accept it?

**As written: no**, for any journal. The reasons are form and focus, not errors:
- 26+ "S" results across a 219-line wall of text;
- no figures, inline ASCII math, and nonstandard shorthand;
- caveats repeated in every paragraph;
- internal review history inside the manuscript;
- the abstract spans what should be two or three papers.

A physicist referee would also say:
- K8 is the learning-rate bound plus known minimum-dissipation transport;
- the classes are tailored, and averaging demands over prepared mixtures is unphysical;
- 5% of k_BT per correlation time is not a design-relevant margin when gating and readout cost orders of magnitude more;
- the general lesson (interaction or cooperation lowers the energetic cost of correlated targets) is already known qualitatively.

A mathematician referee would accept the certificates but find the content to be an example.

**Realistic venue after a rewrite.** A short paper titled something like "Thermodynamic cost of simultaneous inference: correlated-error memories versus specialist sensors", built on S1/S2 + S3 + S7′ (+ S12 with an honest threshold), could fit:
- PRE or J. Stat. Mech. as a regular article;
- NJP or J. Phys. A if the posterior program is framed as a general tool with the information-design connection.

PRL / PRX / Nature-family: no. S14–S26 belong in a separate interface paper, where formula-level novelty risk is high.

**Is the writing style an obstacle?** Yes, a major one. The density and the caveats hide a simple, correct core. A referee would struggle to find the main theorem.

## 6. Recommendations

1. **Re-centre on one theorem.** S1/S2 program, the S3 separation, and S7′ extending it to H. State one theorem with explicit quantifiers. Move S8b and S11–S15 to a "robustness and limits" section or an appendix. Drop §8.
2. **Add a per-realization (no time-sharing) demand version.** P and H then need w ≥ 1.2465 (L) or about 1.04 (single H, uncertified). Report both conventions. This turns a 5% effect into a 25–50% one and removes the main modelling objection. The H single-branch lower bound would need a new certificate.
3. **Report the leakage threshold** (about 1.6×10⁻³ for the S12 family, to be certified) and the selectivity it implies. Replace "robust".
4. **Explain the mechanism in one paragraph:** correlated errors raise parity capacity at fixed marginal capacity, and gating produces them at a learning-rate cost below what a separate parity sensor needs. Give the hand-derived numbers (L = ½ln5 versus the 0.876 P optimum).
5. **Cite and compare:**
   - learning-rate thermodynamics (Barato–Hartich–Seifert 2014; Hartich et al. 2016; Brittain et al. 2017);
   - Vu–Saito minimum-dissipation / topological speed limits;
   - Bayesian persuasion and rational inattention for the posterior convexification and the Carathéodory atom bound;
   - Ngampruetikorn et al. 2020 (with authors);
   - Boyd et al. 2018 modularity dissipation, with an explicit statement of how S3 differs.
6. **Add assertions** for D, N̄ > 0 in certify_interfaces.py. Unify the scripts into one reproducibility package.
7. **Remove all review, commit and status language** from the manuscript body. Add figures: the frontier, the witness generator, and the S12 leakage curve.
8. **Before claiming physical relevance,** compare Δw with a modelled cost of implementing the gating (S13 suggests it is orders of magnitude larger). Otherwise present this as an abstract thermodynamic-inference result.

**Not checked:**
- the general K8 proof (irreducibility, boundary and compactness details) and §2 items 3–5 line by line;
- S9/S10 and S13 beyond the script output;
- S14 formulas independently;
- the J optimum beyond grid LP;
- primary-source reading for the novelty comparison (from memory only);
- a certified leakage threshold (numerical only).
