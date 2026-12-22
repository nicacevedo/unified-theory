# Rare-pulse formal verification — work in progress

Frozen manuscript: 59f2919eb8e9f5b65879e6e4cf15bafbf2c0c21f.
No change to manuscript. This package begins L0–L2 in the parent LEAN.md.
**Status (2026-12-22):** the complete project builds with Lean v4.34.0, the listed
declarations use only propext, Classical.choice and Quot.sound, and leanchecker
replays every module. See [local-run-2026-12-22.md](local-run-2026-12-22.md).
This verifies the listed statements only. Theorem 4 is **conditional**: for a
stationary two-label memory the entrance and resolvent inequalities and
the source-loss part of the power inequality are derived. The pulse-cost lower
bound (`PulseBound`) and the accounting inequality 20x + ℓ + pulse charge ≤ b are
still hypotheses, and the witness charge formulas are definitions. Theorems 1–3 are not formalized.
Earlier failed attempts: [ci-attempt-1.md](ci-attempt-1.md) and GitHub run of
4b77ab0 (two proof-script errors, repaired in 3307661 without changing a statement).

## Reproduce

From this directory, with elan installed using the official Lean setup guide:

```sh
lean --version
lake --version
lake exe cache get
bash verify.sh
```

Lean v4.34.0 is selected for compatibility with mathlib commit
5ed2965256430c3649e86755f9576b54eca72435. The manifest is assembled from
that commit's upstream lake-manifest.json and pins all transitive revisions;
it was successfully resolved in the first GitHub Actions attempt. Do not silently
update it. This toolchain predates lake check --paranoid; the runner uses
leanchecker, and explicit transitive axiom checks. The project must compile
without placeholders, native evaluation axioms, or strengthened hypotheses.
GitHub workflow is scoped to this review branch, read-only, 30-minute timeout.
No repository secrets are required.

## Independent check and quantitative results

Run `python -I -S independent_certificate.py`. With `--emit` it regenerates
the exact joint probabilities in WitnessData.lean. Source of the reconstruction:
the two stationary equations in Appendix D. It does not import any code from
the original checker. The two 3x3 linear systems are solved by determinants,
not by six-state Gauss–Jordan elimination. Every candidate is then substituted
back in both source layers' original stationary equations. The weaker
Mathlib-style remainder bound (omitting the factor 21) is used rather than the
paper's tighter tail. This is a deliberately independent conservative variant.

All 100 cells per model and all three witnesses passed on CPython 3.12.16
with assertions enabled; see independent-run.txt. The resulting uniform gap
coefficients, using the outward-rounded table bounds, are at least
3.47e-9, 2.64e-8 and 1.47e-8 respectively. These slightly weaker than the
manuscript's coefficients are sufficient for strict separation at every
finite horizon. Absolute lower gaps multiply these numbers by exp(-2 r tau).
The original sharper certificate and precise numbers remain unchanged.

## Claim-level scope

| Manuscript location | Candidate declaration(s) | Limitation / required follow-up |
| --- | --- | --- |
| Appendix C partition deficit and Cauchy | partition_deficit, zero_end_deficit, partition_cauchy (namespace RarePulse) | Algebraic finite list only, not order converse/attainment. |
| D2 Taylor lower/upper, dyadic scaling, reciprocal | logSeriesBounds, log_dyadic, log_reciprocal, rational_series_sound, dyadic_interval_sound, rational_log_sound, flux_bound | Candidate real-cast/dyadic soundness bridge included; weaker valid tail. |
| D2 continuous domain | closed_cells, psiR_mono, psiC_mono, ratio_upper, pstar_anti, tzero_mono, quadratic_cell, ratio0_mono, two_branch_envelope | Domain and individual monotonic/ratio facts, plus abstract envelope combination. Used by envelope_bounds below. |
| D2 finite rational inequalities | log_two_bound, cellsR, cellsC | Exact rational cell formula and domain certificate; not by themselves the real-valued universal converse. |
| D3 witnesses | witness0_certificate, witness1_certificate, witness2_certificate | Stationarity, row sums, reciprocal support, Gibbs balance, exit cap, log-domain checks, rational upper charge and moments. Real-logarithm version: realCost_le below. Physical charge interpretation remains a premise. |
| D2, Eq. (env), continuous domain | envelope_bounds, score_le_env, two_label_converse | env < U_C and env·R₀ < U_G for every real 0 ≤ z < 1. The scalar inequalities in `TwoLabelScalars` (entrance, resolvent, total power, 0<z<1, 0<p≤1/2) imply C ≤ env. Those inequalities are assumptions here; all but power are derived from the model in the next row. z = 0 is handled there. |
| D1, stationary two-label model | postLaw_source, bias_lt_one, entrance_bound, resolvent_bound, model_figures, model_info, reset_model, reset_attains | `TwoLabelModel` is Eq. (stat) for the fair source at r=1 with any finite mark alphabet, mark law, per-mark kernels and generator. Gives z<1, 2w/(1-z) ≤ x and w ≤ x/[2(1+x)], and identifies C and I(Y;M) of the joint law with the scalar expressions. The bounds hold for every occupied label; the mass ≤ 1/2 condition is not needed. The reset example shows the model is satisfiable and the resolvent bound is attained; it carries no power claim. |
| D2 information ratio | phi_upper, twoLabelInfo_le | Φ(m) ≤ m²R₀(z) for 0 ≤ m ≤ z < 1, from the power series and log 2 < 0.694; hence G₀ ≤ C·R₀(z) for a two-label fair-source law. |
| D3 with real logarithms | phi_lower, realCost_le, infoG_ge | Charge formulas evaluated with Real.log are below the budget; I(Y;M) ≥ A₁+A₂ for the exact witness law. |
| Theorem 4, conditional | separation, separation_reciprocal, separation_collision, separation_collision_noisy | Each witness exceeds every competitor satisfying `TwoLabelScalars` in squared score (by 2·gap) and in I(Y;M) at τ=0 (by gap). |
| Theorem 4 for the model, conditional on power | model_converse, model_separation | Includes empty labels and zero bias. Premise on the competitor: `PowerBound`, reduced further in the next row. |
| Appendix A/D, source loss ℓ | labelLoss_eq, sourceLoss_nonneg, sourceLoss_ge, sourceLoss_closed, powerBound_of_pulse, model_separation_of_pulse | From the definition of ℓ: each occupied label contributes exactly (mass)(bias)atanh(bias), so ℓ ≥ w·atanh z with equality only if the other label contributes zero; the displayed closed form follows when both labels are occupied. Not proved here: that ℓ is the relative-entropy contraction rate, or that the physical charge decomposes as assumed in `powerBound_of_pulse`. |
| D4 horizon | endpoint_gap, horizon_gap | Explicitly conditional on normalized witness/competitor series inequalities. Positivity for finite tau only. |
| D1 and rest of Theorems 1–4 | None | Not formalized; existing mathematical proof and independent specialist audit remain necessary. |

The Lean declarations are under the RarePulse namespace (not sub-namespaces
named by the files). verify.sh
requires the named reports and allows only propext, Classical.choice,
Quot.sound; Arithmetic proofs now request norm_num, which constructs proof terms rather than using native_decide. If build
fails, retain the failed log, repair the formalization, and rerun. Do not
change the scientific premises merely to make the code pass.

## Independent mathematical derivation of the finite check

Put p=U_-+U_+ and b=U_+-U_-, where U_y is a joint row vector, with
source marginal 1/2. For the two-state source with rate 1/2 in each direction,
sign flips contribute zero to the marginal equation and -b to the signed
equation. Reset attempts add x[(k_-+k_+)/2-p] and
x[eta(k_+-k_-)/2-b] respectively. Thus
p(xI-W)=x(k_-+k_+)/2 and b((1+x)I-W)=x eta(k_+-k_-)/2.
Recovered U_±=(p±b)/2. Direct balance checks are independent of invertibility
of the method used to obtain candidates. Positive off-diagonal paths and
positive resets give irreducibility. For collision preparation, the tree
stationary Gibbs probabilities are proportional to (1,delta*x*lambda/d2,
x*lambda/d2); checking both oriented flows gives detailed balance.

For z in [l,h] within [0,1], with p* defined as in Eq. (env), p* is
nonincreasing and t0 nondecreasing on [0,1). The clipped psi_R and psi_C are
nonnegative and nondecreasing (for t>=1 derivatives are
(log t+t-1)/t² and (t-1)/t² respectively). Both atanh z and its lower
certified log interval at l are nonnegative; hence (1-z)atanh z >=
(1-h)atanh l. The maximum of z(1-z) over [l,h] occurs at its midpoint
peak 1/2 if contained, otherwise at the closer endpoint. Consequently
every numerator is replaced by an upper bound and each positive
denominator factor by a lower bound, including 1-p*. R0 is nonnegative
and nondecreasing (all coefficients positive). The rational bound
for a cell is therefore a bound on its entire interval, not a sample.
Zero bias is separately zero. z=1 is excluded in the paper; the final
closed cell still covers z<1 and evaluates logs only at its left end.
The weaker series remainder follows by bounding all omitted denominators
below by 1 (or using the Mathlib tail). Range reduction and reciprocal
negation preserve inequalities; multiplication by signed heat flux
takes the larger endpoint. No floating-point quantity is an input.

These observations independently check D2–D4 arithmetic and monotone
directions, **conditional on** D1's analytical inequalities and the model
charge identities. The rational-to-real
log bridge, the continuous envelope and the conditional separation are now
proved in Lean. The next formal target is
`PulseBound` for R (forward/reverse flow) and C (conditional KL), and the accounting
inequality, from explicit charge definitions.
The physical accounting stays a modelling premise. Nothing here
implies novelty, empirical applicability or independent peer review.
