# External data validation and experimental feasibility — 2026-12-13 (UTC)

Scope: rare-pulse paper, review branch baseline 4904f6bbd84236b7d7c1338c8a821417e63696a0. No change to principal theorems, model classes, or certified witnesses. Distinguish external synthetic benchmark data, measured traces, numerical checks of our model, exact certificates, and future empirical validation. Source metadata/selected article sections inspected as stated below. No claim of experimental confirmation of the thermodynamic frontiers or independent expert proof review.

## External source register

| Source and persistent locator | Value / access status |
|---|---|
| Götz et al., kinSoftChallenge, Nat Commun 2022, doi:10.1038/s41467-022-33023-3; https://doi.org/10.5281/zenodo.5701310 | Record metadata, paper data availability/methods inspected. Three simulated cases and experimental archives including exp_dataset1_Fig5.zip; total about 12.3 MB; CC BY 4.0. Full archive downloads blocked. Independently accessible participant repository files analyzed below. Important critical follow-up doi:10.1038/s41467-024-47733-3 on limits of noise simulation; benchmark is not a faithful model of all photon statistics. |
| Celik et al., Deep-Channel, Commun Biol 2020, doi:10.1038/s42003-019-0729-3; https://github.com/RichardBJ/Deep-Channel | Repository-labelled biological trace analyzed (10001 samples). Article/repository descriptions distinguish annotated biological and simulated/semisynthetic records. Exact sample rate and biological conditions of the selected file not independently matched to Methods. No ground-truth state labels for analyzed file. |
| Si et al., Energy-efficient superparamagnetic Ising machine, Nat Commun 2024, doi:10.1038/s41467-024-47818-z | Published Fig.1, methods, source-data availability and hardware descriptions inspected. Approximate retention time 0.1 ms, read currents 1–20 microampere, acquisition hardware up to 2 MHz. Direct platform lead for telegraph state dynamics; these are not our measured attempt cost or transition rates. Source data not downloaded. Additional magnetic traces: https://zenodo.org/records/6767828 (article data availability lead; raw archive not inspected). Pocher et al. doi:10.1103/PhysRevApplied.22.014057 measurement-driven Langevin models and Adeyeye et al. doi:10.1103/PhysRevApplied.23.044047 exponential waiting-time generation are complementary primary-source leads. A driven first-passage timer is not automatically an independent stationary Poisson clock. |
| Quantum stochastic resonance of individual Fe atoms, Sci Adv 2021, doi:10.1126/sciadv.abg2616; https://doi.org/10.5281/zenodo.4705811 | Article time-trace conditions inspected; 51200 samples/s, constant-bias and periodically driven runs (15 mV DC, 5 mV AC, 1 kHz in illustrated driven case). Useful negative control for stationarity, classical-state reduction and timing dependence. Dataset indexed, raw archive inaccessible. Separate constant and driven conditions. |
| Barros, Whitelam, Ciliberto, Bellon, Learning efficient erasure protocols for an underdamped memory, PRE 111, 044114 (2025), doi:10.1103/PhysRevE.111.044114; https://doi.org/10.5281/zenodo.13829200 | Dataset metadata inspected: about 8.4 GB, CC BY 4.0, trajectory/work/reliability data, 2 MHz acquisition. Excellent physical write/reset proxy, not a realization of the manuscript's jump channels or collisions. Underdamped variables matter. Archive not retrieved. |
| Experimentally achieving minimal dissipation via thermodynamically optimal transport, Nat Commun 16, 10424 (2025), doi:10.1038/s41467-025-66519-9; https://doi.org/10.6084/m9.figshare.29859149; https://github.com/stoyabe/OptimalTransport | Results and Methods inspected: typically over 12000 repetitions, at least three particles per condition, 4 kHz camera. Finite-time transport/erasure work, speed and accuracy; relevant to omitted physical write duration and control. Not the pulse frontier. Raw trajectories inaccessible, code repository listing inspected, notebook not run. |
| Rojas-Arias et al., Inferring charge noise source locations from correlations in spin qubits, https://doi.org/10.5281/zenodo.18013360 (2025) | Data record metadata inspected. time_traces_L_R_J_full.csv, 736.5 kB, md5 1633f783ad133db281569ef2ad90981f, CC BY 4.0. Correlated noise is a valuable observation-channel misspecification test. Raw download blocked. |
| CMOS oscillator random telegraph noise under radiation, https://doi.org/10.3217/92dkj-78y77 (2025) | Metadata lead only, about 10 GB, dose-dependent measurements; use fixed-dose segments and do not pool nonstationary conditions. Lower priority. |

No exact same-device open dataset jointly measuring source truth, independent arrivals, marks, all memory states, resolved channel identities, preparation and write cost was found in this search. This is a search outcome, not a nonexistence theorem. External data access restricted: GitHub connector successfully read text blobs; container DNS/network and archive download attempts failed (including the small Zenodo experimental archive). Do not treat metadata as downloaded measurements.

## Direct external record checks

Pinned GitHub text blobs (master at retrieval; immutable blob identifiers):

ChristianGebhardt/Hidden-Markury, examples/sim_190628_100337_level1/dwellTimes_state_1.txt eb04016617f2129be795481d8809d935bf588cce and dwellTimes_state_2.txt 062db4b76f43acae7d471fb08bdd83f4674a32d9. These are external simulated sojourns, not experimental molecule records.

| State | n | mean s | CV (population convention) | 1/mean per s | nominal rate per s | fitted-exponential descriptive KS distance |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1059 | 3.991569745 | 0.979639625 | 0.250528004 | 0.250 | 0.033702688 |
| 2 | 1070 | 5.752239566 | 1.058722346 | 0.173845332 | 0.170 | 0.028270959 |

Fitted decay rate 0.424373336/s; fitted stationary prior (0.409651874,0.590348126) versus configured (0.404761905,0.595238095). Treat fitted KS distances as descriptive only: rate fitting on same data, censoring and within-trace dependence not modeled.

RichardBJ/Deep-Channel, Random datasets/raw unseen biological data.csv, blob 1c8f61500b04691074869028805cbb13fe474f76. All 10001 values parsed. Median threshold 0.477796, occupancy 0.499850015. For a stationary binary discrete-time first-order Markov chain with lag-one centered correlation lambda, lag-k correlation is lambda^k. The following estimates use global mean and prefix squared-deviation denominator, in sample lags, not seconds.

| Lag | Observed median-threshold autocorrelation | One-step extrapolation |
|---:|---:|---:|
| 1 | 0.969400055 | 0.969400055 |
| 10 | 0.790211646 | 0.732875835 |
| 20 | 0.675384011 | 0.537106990 |
| 50 | 0.411115882 | 0.211422893 |
| 100 | 0.166148677 | 0.044699640 |

At quartile thresholds -0.804325 and 1.15835, lag-100 observations 0.099628566 and 0.087900035 versus extrapolations 1.856737e-9 and 2.279240e-9. Threshold sensitivity and slow observed decay make a naive binary Markov reduction questionable. This is not a formal rejection test or proof of hidden states: colored measurement noise, nonstationarity, finite-record estimation and thresholding can all cause these discrepancies. Do not infer energetic quantities from these unlabeled currents.

Statistical routines were executed twice on retrieved connector contents. Optional Node >=18 HTTP reproduction script 04_Experiments/analyze_public_pulse_traces.js pins the blob hashes and checks returned raw bytes. Network wrapper not run in restricted environment.

## External-generator checks of Theorem 1 and shared identities

Executed 04_Experiments/validate_external_pulse_models.py, exact committed blob 0359d8064a35dff296f7db103df52f9e670919f3. Uses externally specified benchmark Q, not newly fitted or invented source rates. Configuration paths (under Hidden-Markury examples): sim_190628_100337_level1/Copy_of_simulation_level_1.cfg d881031b9700a6a1c0b9d04462eec46a88b4686b; sim_190628_145823_level2/Copy_of_simulation_level_2.cfg ef284402e14044d6bf503fb0d17afb6b620786b7; sim_190628_210308_level3/Copy_of_simulation_level_3.cfg 5d71c96723f92cf0f2b35debcd79def82191152f.

Gaussian donor-intensity means/variances from config converted into finite mark bins by explicit thresholds in code. This is an instantaneous independent conditional mark proxy, NOT reproduction of real frame integration, blinking, photobleaching or trace heterogeneity. Case 3 collapses four source states into two noisy marks. Three generators test asymmetric, nonreversible and partially observed examples. Scores full-posterior chi-square and KL (current-source MI), not binary squared-mode score for all Q. Ideal age integrals quadrature to 50 inverse real-part gap, numerical not interval-certified. Choose mark maximizing chi-square coefficient (also maximizes MI in these instances); no architecture optimization.

Fixed 25 labels (blank+24 rare stages), d=4 spectral gap, reciprocal ratio delta=.002, full-support reset with same delta, s=20 theta acquisition, theta=1, P_ref=1 theta/s, frequencies 1e-4,1e-6,1e-8,1e-10 per second. 12 stationary cases, R and C costs separately (24 cost evaluations). C background tree is detailed balanced; incoming unit equilibrium-relative preparation charged, no outgoing credit. R medium heat of resolved edges. No hardware cost measurement.

| Source states | selected mark ideal integral chi-square | selected mark ideal integral MI | slow decay rate per s | statistical benefit fraction chi-square / MI at f=1e-10 | normalized power efficiency R chi-square / MI | normalized power efficiency C chi-square / MI |
|---|---:|---:|---:|---|---|---|
| 2 | 1.73033884 | .89817665 | .42 | .886086/.861594 | .070601/.068649 | .073758/.071719 |
| 3 | 2.30252278 | .85088424 | .90 | .885222/.888710 | .057536/.057763 | .059554/.059789 |
| 4 | 17.4295545 | 6.42872281 | .0574332284 | .877071/.895032 | .059457/.060674 | .061641/.062903 |

Statistical fraction = G/(f rho_o I_o); power efficiency = G ln(P_ref/P)/(P I_o), theta=1. These are different quantities. At f=1e-4 R chi-square power fractions .019254,.016748,.017293; at f=1e-6 .037068,.030786,.031787; at f=1e-8 .054174,.044376,.045854. Even at very low f the fixed illustrative family retains less than 8% of the limiting thermodynamic coefficient, despite capturing 86–90% of the selected-mark statistical response. Finite internal costs, fixed noise, acquisition cost and finite-order discretization matter. Not a bound on the optimum at finite power, nor evidence that optimal physical implementations are close to the asymptotic limit. f=1e-10/s is not a practical acquisition rate.

200 seeded random full joint CTMCs (2–5 source states, 2–6 memory states, ten cases per pair, state-dependent reciprocal kernels, random positive Q/W/channel rows and f from 1e-6 to 1e-1). Independent full stationary solve vs centered Sylvester/age identity: max L1 error 2.213507155346406e-15. Max observed comparator L1/f^2 .01855370589504056. Minimum resolved pulse KL minus arrival KL per attempt .03924406621032786. Checks passed. Source-specific observed constant, not a uniform theorem over Q. Floating-point cancellation matters at tiny f. No new exhaustive proof or general collision-kernel test.

## Exact finite-power witnesses and experimental design

Reran check_reduced_certificate.py (blob e12453699ed7f0a32e70f40af2547d4b5bcf429d) and executed 04_Experiments/estimate_pulse_detection_effort.py (blob e8967046c2b261f515ae2678a947de402c58ee70). Both standard-library exact arithmetic for the stationary and Poisson-equation computations. For known oracle decoder m_i, score s(y,i)=2 y m_i - m_i^2 has expectation C. With stationary six-state generator Q, solve -Qg=s-C, pi g=0 exactly. Long-time asymptotic variance of time average is Sigma=2 sum pi(s-C)g; independent snapshot variance is V=sum pi(s-C)^2. Gap Delta=C-U2 compares fixed witness to certified universal upper bound at budget 1e-4 r theta. Illustrative duration T=1.96^2 Sigma/Delta^2 (r=1 in certificate) and independent snapshots N=1.96^2 V/Delta^2. This sets a normal-approximation two-sided 95% half-width equal to the gap, not 95% power, finite-sample guarantee, optimal estimator lower bound or actual experimental detection. Assumes known decoder, true stationary law/model, known power, continuous measurements without error. Rate r is source correlation decay rate.

| Witness | rare probability | gap squared score | asymptotic variance r=1 | N | rT | expected attempts fT |
|---|---:|---:|---:|---:|---:|---:|
| R | 2.366067565e-6 | 7.0684372e-9 | 1.418045734e-6 | 1.143894394e11 | 1.090324003e11 | 329932 |
| C perfect | 2.605747141e-6 | 5.283237052e-8 | 1.577803895e-6 | 2.277898819e9 | 2.171525691e9 | 7231 |
| C eta=.99 + .7 theta overhead | 2.543146852e-6 | 2.953417028e-8 | 1.520742258e-6 | 7.013670680e9 | 6.697584600e9 | 21767 |

Power upper bounds R 9.996125287220671e-5, C 9.975073631666203e-5, C noisy 9.966883798093308e-5 in r theta. Additional fixed nonnegative per-attempt overhead that fits unused certified budget (B-Pupper)/f: at least .0128 theta, .0748 theta, .1018 theta, respectively (rounded down; last in addition to .7). This assumes unchanged witness dynamics, original accounted costs and same two-label model class with nonnegative added charges. No claim of maximal tolerable overhead or optimized robustness to overhead. The residual budget is small. The claim is not experimentally demonstrated.

## Disposition for paper

Do not add new principal theorems or claim empirical validation. Retain exact finite-power separation as a mathematical certificate. External benchmark checks belong to optional reproduction/supplementary numerical validation. A limited discussion of model applicability and experimental difficulty is justified. A 3-stage empirical program: (1) fit and held-out test CTMC or richer hidden-state source from actual stationary traces, explicitly account for censoring/time resolution and uncertainty, test dwell, lag, stationarity and observation noise; (2) independent Poisson resampling/replay with preregistered kernels and decoder, record all attempts, compare predicted occupancy/benefit and quantify finite-sample errors, no thermodynamic claim from software replay; (3) actual reciprocal or collision implementation, calibrated cost of acquisition, writing, resetting, control and readout, distinguish thermal versus system energy, matched rate/size and power definitions. Evaluate costs of excluded components separately. A real experiment need not attempt the tiny certified gaps first: start at measurable f/r to establish model and cost accounting. Use independent experimental units, not random splitting of adjacent samples; avoid circular ground truth from fitted HMM. No transfer of binary theorem to non-Markov coarse readouts without proof.

Reproduction: from root, run python 04_Experiments/validate_external_pulse_models.py (NumPy/SciPy scoped environment), python 04_Experiments/estimate_pulse_detection_effort.py 04_Experiments/check_reduced_certificate.py, optionally node 04_Experiments/analyze_public_pulse_traces.js with network. Primary certificate remains unchanged. No new PDF revision, no merge, no source archive redistribution, no external outreach. Qualified independent proof review and editorial decisions remain outstanding.
