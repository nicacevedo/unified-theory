# Historical foundations and prior-art audit (through 2019)

**30 November 2026; baseline 0237898, followed by a1016b1.** Purpose: trace the original research question (task-sufficient representations, necessary physical complexity, admissible minimum-cost realization and composition) to seminal sources, including obscure older journals. This is a targeted historical bibliography and conceptual audit, not an exhaustive systematic review or a claim that every listed original was read in full. The cutoff is 31 December 2019. Primary records/abstracts and accessible excerpts were searched; the status codes below distinguish particularly relevant retrieved records (R), bibliographic reading leads (L), and sources with accessible text/excerpts (T). T does not mean every proof was checked. Some records have access barriers. Publication dates are original dates, not dates of digitization. Search exact titles through JSTOR, Project Euclid, IEEE Xplore, publisher archives, university repositories, WorldCat, zbMATH and MathSciNet. For older Soviet work also search translated journal titles, original Russian and Zentralblatt. No inferred DOI for uncertain references.

## 1. The conceptual spine predates modern physical computing

Ashby and Conant already connect regulation, necessary variety and simple internal models; Shannon 1938 already optimizes alternative physical switching realizations. Statistical decision sufficiency, positive realization, behavior equivalence, dissipative interconnection and model reduction all have independent mature foundations. Our restricted contribution must be a theorem connecting those pieces to a declared physical task/resource region, not a claim to have invented them.

| Source | Status | Relevance and limits |
| --- | --- | --- |
| Wiener (1948), *Cybernetics: Or Control and Communication in the Animal and the Machine* | L | Feedback and communication across physical and biological systems; no universal minimum physical task cost. |
| Ashby (1952), *Design for a Brain*; (1956), *An Introduction to Cybernetics*, chapters 10–13 | T | Requisite variety and regulation; variety is not thermodynamic work or hardware count. |
| Conant and Ashby (1970), Every good regulator of a system must be a model of that system, IJ Systems Science 1, 89–97, [DOI](https://doi.org/10.1080/00207727008920220) | R | Close conceptual precedent; conditional theorem, not need for complete simulation. |
| Shannon (1938), A symbolic analysis of relay and switching circuits, Trans AIEE 57, 713–723 | T | Boolean realization and minimizing switching elements. |
| Shannon (1941), Mathematical theory of the differential analyzer, J Math Phys 20, 337–354, [DOI](https://doi.org/10.1002/sapm1941201337) | R | Analog computation; not a stochastic thermodynamic comparison. |
| Turing (1936), On computable numbers, with an application to the Entscheidungsproblem | L | Computability, not resource-efficient physical realization. |
| McCulloch and Pitts (1943), A logical calculus of the ideas immanent in nervous activity | L | Neural circuit realization. |
| von Neumann (1956), Probabilistic logics and the synthesis of reliable organisms from unreliable components, in *Automata Studies* | T | Noisy physical components and reliable computation. |
| Horsman et al. (2014), When does a physical system compute? Proc R Soc A 470, 20140182 | R | Abstraction-representation framework; task-dependent physical implementation. |

## 2. Statistical experiments, value, inference and control

| Source | Status | Relevance |
| --- | --- | --- |
| Fisher (1922), On the mathematical foundations of theoretical statistics, Phil Trans R Soc A 222, 309–368 | L | Sufficiency. |
| Halmos and Savage (1949), Application of the Radon–Nikodym theorem to the theory of sufficient statistics, Ann Math Stat 20, 225–241 | R | Measure-theoretic sufficiency. |
| Blackwell (1951), Comparison of experiments, Second Berkeley Symposium; (1953), Equivalent comparisons of experiments, Ann Math Stat 24, 265–272, [DOI](https://doi.org/10.1214/aoms/1177729032) | R | Decision equivalence and garbling. |
| Bahadur (1954), Sufficiency and statistical decision functions, Ann Math Stat 25, 423–462 | R | Decision sufficiency. |
| Le Cam (1964), Sufficiency and approximate sufficiency, Ann Math Stat 35, 1419–1455 | R | Approximate decision equivalence; no pricing of physically admissible channels. |
| Shannon (1948), A mathematical theory of communication; (1959), Coding theorems for a discrete source with a fidelity criterion, IRE National Convention Record | R | Information and distortion. |
| DeGroot (1962), Uncertainty, information, and sequential experiments, Ann Math Stat 33, 404–419 | R | Note: this is an article, not a book. Task/decision-relative information. |
| Stratonovich, 1960s work on value of information; monograph *Teoriya informatsii* (1975, Russian) | L | Locate original editions/translations; do not assert exact theorem priority or date without checking originals. |
| Howard (1966), Information value theory, IEEE Trans Systems Science and Cybernetics | L | Decision value. |
| Csiszár (1967), Information-type measures of difference of probability distributions and indirect observations, Studia Sci Math Hungar 2, 299–318 | R | f-divergence contraction. |
| Tishby, Pereira and Bialek (1999), The information bottleneck method, Allerton | L | Task-relevant information compression, not physical work. |
| Kolmogorov (1941), Interpolation and extrapolation of stationary random sequences; Wiener (1949), *Extrapolation, Interpolation, and Smoothing of Stationary Time Series* | L | Optimal filtering from temporal statistics. |
| Kalman (1960), A new approach to linear filtering and prediction problems | L | State estimation. |
| Wonham (1965), Some applications of stochastic differential equations to optimal nonlinear filtering, SIAM J Control 2, 347–369 | R | Finite-state continuous-time filtering; benchmark for history-dependent sufficient representations. |
| Witsenhausen (1968), A counterexample in stochastic optimum control, SIAM J Control 6, 131–147 | R | Nonclassical information structures; joint control/communication can invalidate componentwise design. |
| Tatikonda and Mitter (2004), Control under communication constraints, IEEE TAC 49, 1056–1068 | R | Communication resources for control; a natural bridge to later feedback work. |

## 3. Hidden Markov, positive and linear realization; state lower bounds

| Source | Status | Relevance |
| --- | --- | --- |
| Blackwell and Koopmans (1957), On the identifiability problem for functions of finite Markov chains, Ann Math Stat 28, 1011–1015, [JSTOR](https://www.jstor.org/stable/2237062) | R | Observable word probabilities and identifiability. |
| Gilbert (1959), On the identifiability problem for functions of finite Markov chains, Ann Math Stat 30, [JSTOR](https://www.jstor.org/stable/2237409) | R | Distinct internal stochastic realizations. |
| Heller (1965), On stochastic processes derived from Markov chains, Ann Math Stat 36, 1286–1291 | R | Finite stochastic realization; inspect cone conditions before any novelty claim. |
| Carlyle and Paz (1971), Realizations by stochastic finite automata, J Comput Syst Sci 5, 26–40; Paz (1971), *Introduction to Probabilistic Automata* | R/L | Finite rank versus stochastic realizability. |
| Eckart and Young (1936), The approximation of one matrix by another of lower rank, Psychometrika 1, 211–218 | R | Quantitative rank obstruction. |
| Kalman (1963), Mathematical description of linear dynamical systems, SIAM J Control 1, 152–192 | R | Minimal realizations. |
| Ho and Kalman (1966), Effective construction of linear state-variable models from input/output functions, Regelungstechnik 14, 545–548 | R | Hankel realization; locate scans in German journal archives. |
| Benvenuti and Farina (2004), A tutorial on the positive realization problem, IEEE TAC 49, 651–664, [DOI](https://doi.org/10.1109/TAC.2004.827753) | R | Minimal positive dimension can exceed algebraic dimension. |
| Mayo and Antoulas (2007), A framework for the solution of the generalized realization problem, Linear Algebra Appl 425, 634–662, [DOI](https://doi.org/10.1016/j.laa.2007.03.008) | R | Loewner divided differences, realization ranks; direct basis for new state bound. |
| Crutchfield and Young (1989), Inferring statistical complexity, PRL 63, 105–108; Shalizi and Crutchfield (2001), Computational mechanics: Pattern and prediction, structure and simplicity | L | Predictive equivalence and causal states. |
| Tzeng (1992), A polynomial-time algorithm for the equivalence of probabilistic automata, SIAM J Comput 21, 216–227 | L | Finite word-equivalence arguments. |
| Littman, Sutton and Singh (2001), Predictive representations of state, NeurIPS | L | Action-conditional prediction. |

## 4. Reduction, memory and approximation

| Source | Status | Relevance |
| --- | --- | --- |
| Burke and Rosenblatt (1958), A Markovian function of a Markov chain, Ann Math Stat 29, 1112–1122 | R | Markov functions. |
| Kemeny and Snell (1960), *Finite Markov Chains* | R | Lumpability. |
| Simon and Ando (1961), Aggregation of variables in dynamic systems, Econometrica 29, 111–138 | R | Nearly decomposable systems. |
| Zwanzig (1961), Memory effects in irreversible thermodynamics, Phys Rev 124, 983–992; Mori (1965), Transport, collective motion, and Brownian motion, Prog Theor Phys 33, 423–455 | R | Projection induces memory; do not equate reduced variable dimension with Markov realization size. |
| Rogers and Pitman (1981), Markov functions, Ann Probab 9, 573–582 | R | Intertwining. |
| Kesidis and Walrand (1993), Relative entropy between Markov transition rate matrices, IEEE TIT 39, 1056–1057, [1992 technical report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/2025.html) | R | Direct antecedent of path hazard KL. |
| Buchholz (1994), Exact and ordinary lumpability in finite Markov chains, J Appl Probab 31, 59–75, [DOI](https://doi.org/10.2307/3215235) | R | Stationary and transient aggregation. |
| Deng, Mehta and Meyn (2011), Optimal Kullback–Leibler aggregation via spectral theory of Markov chains, IEEE TAC | R | KL aggregation. |
| Katsoulakis and Plecháč (2013), Information-theoretic tools for parametrized coarse-graining, [preprint](https://arxiv.org/abs/1304.7700) | R | Path-space model approximation. |
| Geiger, Petrov, Kubin and Koeppl (2015), Optimal Kullback–Leibler aggregation via information bottleneck (title corrected 30 Nov 2026; doi:10.1109/TAC.2014.2364971), IEEE TAC | R | Task/information compression via aggregation. |
| Larsen and Skou (1991), Bisimulation through probabilistic testing, Information and Computation 94, 1–28 | R | Operational equivalence. |
| Ferns, Panangaden and Precup (2004), Metrics for finite Markov decision processes, UAI | R | Quantitative behavioral similarity. |
| Girard and Pappas (2007), Approximation metrics for discrete and continuous systems, IEEE TAC 52, 782–798 | R | Approximate simulation and bisimulation. |

## 5. Physical noise, switching and thermodynamics

| Source | Status | Relevance |
| --- | --- | --- |
| Einstein (1905), Brownian motion; Johnson and Nyquist (1928), thermal agitation in conductors, Phys Rev 32 | R/L | Fluctuations and transport. |
| Onsager (1931), Reciprocal relations in irreversible processes I/II, Phys Rev | L | Force/flux response. |
| Kramers (1940), Brownian motion in a field of force and the diffusion model of chemical reactions, Physica 7, 284–304 | R | Barrier-limited rates; not a universal exact rate law. |
| Callen and Welton (1951), Irreversibility and generalized noise, Phys Rev 83, 34–40; Kubo (1957), Statistical-mechanical theory of irreversible processes I | L | Fluctuation–dissipation. |
| Brillouin (1951), Maxwell's demon cannot operate: Information and entropy I, J Appl Phys 22, 334–337 | R | Early information thermodynamics. |
| Landauer (1961), Irreversibility and heat generation in the computing process, IBM J Res Dev 5, 183–191 | R | Logical irreversibility, not universal per-operation dissipation. |
| Keyes and Landauer (1970), Minimal energy dissipation in logic, IBM J Res Dev 14, 152–157 | R | Physical switching. |
| Bennett (1973), Logical reversibility of computation; (1982), The thermodynamics of computation—a review; (1989), Time/space trade-offs for reversible computation | R/L | Logical versus physical resources; reversible time/space. |
| Landauer (1987), Energy requirements in communication, Appl Phys Lett 51, 2056–2058 | R | Historical physical communication limits. |
| Schnakenberg (1976), Network theory of microscopic and macroscopic behavior of master equation systems, Rev Mod Phys 48, 571–585 | R | Network currents, cycle affinities. |
| Hill (1977), *Free Energy Transduction in Biology* | R | Molecular cycle thermodynamics. |
| Salamon and Berry (1983), Thermodynamic length and dissipated availability, PRL 51, 1127–1130 | R | Finite-time thermodynamics. |
| Schmiedl and Seifert (2007), Optimal finite-time processes in stochastic thermodynamics, PRL 98, 108301 | R | Minimum dissipation for physical transformations. |
| Seifert (2005), Entropy production along a stochastic trajectory and an integral fluctuation theorem, PRL 95, 040602; (2012), Stochastic thermodynamics, fluctuation theorems and molecular machines, Rep Prog Phys 75, 126001 | L | Stochastic thermodynamics. |
| Esposito (2012), Stochastic thermodynamics under coarse graining, Phys Rev E 85, 041125 | R | Hidden dissipation and coarse graining; distinguish effective replacement from inferred original dissipation. |
| Diaconis and Saloff-Coste (1996), Logarithmic Sobolev inequalities for finite Markov chains; Bobkov and Tetali (2006), Modified logarithmic Sobolev inequalities in discrete settings | R | Entropy decay; candidate bounds on stationary information-maintenance cost. |
| Horowitz and Esposito (2014), Thermodynamics with continuous information flow; Barato, Hartich and Seifert (2014), Efficiency of cellular information processing; Hartich et al. (2016), Sensory capacity and efficiency of information processing | previously reviewed | Direct prior art for K8 learning cost. |
| Shiraishi, Funo and Saito (2018), Speed limit for classical stochastic processes | previously reviewed | Activity, entropy and speed. |

## 6. Network physics, chemistry, and biological loading

| Source | Status | Relevance |
| --- | --- | --- |
| Paynter (1961), *Analysis and Design of Engineering Systems* | L | Bond graphs, power ports. |
| Willems (1972), Dissipative dynamical systems, part I general theory, Arch Rational Mech Anal 45, 321–351, [DOI](https://doi.org/10.1007/BF00276493) | R | Storage/supply and neutral interconnection. |
| Oster, Perelson and Katchalsky (1971), Network thermodynamics, Nature 234; (1973), Network thermodynamics: Dynamic modelling of biophysical systems, Q Rev Biophys | R | Cross-domain energy-consistent networks. |
| Horn and Jackson (1972), General mass action kinetics, Arch Rational Mech Anal 47, 81–116 | R | Chemical structural constraints. |
| Hopfield (1974), Kinetic proofreading, PNAS 71, 4135–4139, [DOI](https://doi.org/10.1073/pnas.71.10.4135); Ninio (1975), Kinetic amplification of enzyme discrimination, Biochimie 57, 587–595 | R | Physical complexity/reliability and driven chemistry. |
| Berg and Purcell (1977), Physics of chemoreception, Biophys J 20, 193–219, [DOI](https://doi.org/10.1016/S0006-3495(77)85544-6) | R | Sensing accuracy and physical observation resources. |
| Hjelmfelt, Weinberger and Ross (1991), Chemical implementation of neural networks and Turing machines, PNAS 88, 10983–10987 | R | Chemical computation realizability. |
| Bialek and Setayeshgar (2005), Physical limits to biochemical signaling, PNAS 102, 10040–10045 | R | Accuracy and molecular fluctuations. |
| Soloveichik, Cook, Winfree and Bruck (2008), Computation with finite stochastic chemical reaction networks, Natural Computing 7, 615–633 | R | Chemical computation capability. |
| Del Vecchio, Ninfa and Sontag (2008), Modular cell biology: Retroactivity and insulation, Mol Syst Biol 4, 161, [record](https://pmc.ncbi.nlm.nih.gov/articles/PMC2267736/) | R | Downstream load changes upstream dynamics. |
| Anderson, Craciun and Kurtz (2010), Product-form stationary distributions for deficiency zero chemical reaction networks, Bull Math Biol 72, 1947–1970 | R | Structural stationary realization. |
| Qian, Winfree and Bruck (2011), Neural network computation with DNA strand displacement cascades, Nature 475, 368–372 | R | Concrete chemical implementations. |
| Barton and Sontag (2013), The energy costs of insulators in biochemical networks, Biophys J 104, 1380–1390, [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC3602777/) | T | Direct prior art for price of preserving modular dynamics. |
| Govern and ten Wolde (2014), Optimal resource allocation in cellular sensing systems; Sartori et al. (2014), Thermodynamic costs of information processing in sensory adaptation; Rao and Esposito (2016), Nonequilibrium thermodynamics of chemical reaction networks | previously reviewed/R | Energy/time/molecular resources and chemical work. |

## 7. Noise, physical complexity, and composition

| Source | Status | Relevance |
| --- | --- | --- |
| Ahlswede and Gács (1976), Spreading of sets in product spaces and hypercontraction of the Markov operator, Ann Probab 4, 925–939 | R | Noise contraction. |
| Pippenger (1988), Reliable computation by formulas in the presence of noise, IEEE TIT 34, 194–197 | R | Noisy computation. |
| Evans and Schulman (1999), Signal propagation and noisy circuits, IEEE TIT 45, 2367–2373 | R | Information propagation and circuit depth. |
| Thompson (1979), Area-time complexity for VLSI, STOC; Hong and Kung (1981), I/O complexity: The red-blue pebble game, STOC | R | Explicit hardware/communication resource models. |
| Prouff and Rivain (2013), Masking against side-channel attacks: A formal security proof, EUROCRYPT | L | Noise and hidden higher-order dependencies. |
| Haramaty, Lee and Viola (2017), Bounded independence plus noise fools products, CCC | R | Direct antecedent for S27 noise damping. |
| Polyanskiy and Wu (2017), Strong data-processing inequalities for channels and Bayesian networks, in *Convexity and Concentration* | R | Network contraction; study before merging-DAG novelty. |
| Censi (2015), A mathematical theory of co-design | previously reviewed | Monotone feasibility and composition; not physical component synthesis. |
| Dambre et al. (2012), Information processing capacity of dynamical systems; Maass, Natschläger and Markram (2002), Real-time computing without stable states; Jaeger (2001), The echo state approach to analysing and training recurrent neural networks | previously reviewed/L | Reservoir capacity, fading memory; not thermodynamic optimality. |
| Pour-El (1974), Abstract computability and its relation to the general purpose analog computer, Trans AMS 199, 1–28; Blum, Shub and Smale (1989), On a theory of computation and complexity over the real numbers, Bull AMS 21, 1–46 | L | Continuous computation models and resource assumptions. |
| Boyd, Mandal and Crutchfield (2018), Thermodynamics of modularity, PRX 8, 031036 | previously reviewed | Local operations and dissipation. |

## 8. Historical audit of claims

| Project claim | Already established foundation | Distinct question still worth pursuing |
| --- | --- | --- |
| Posterior sufficiency and compression | Fisher, Blackwell, Le Cam, rate distortion | Physical constrained cost of a task-sufficient representation |
| K8 | Information thermodynamics + Schnakenberg currents + modern Dechant transport | Stationary inverse task optimization, exact realization/constraints; novelty not cleared |
| S16–S19 | Resolvents, stochastic realization, thermal copying | Explicit physical resource probes and operational equivalence |
| S23–S27 | Heller, automata, k-wise independence/noise, bisimulation | Physical accuracy/resource scaling and admissible temporal witnesses |
| Constructive reduction (0237898) | Lumpability, path KL, coarse-grained entropy | Combined physical replacement and downstream resource/error guarantee. Corrected 3 Dec 2026: flux matching also minimizes exact forward projected-path KL over homogeneous macro CTMCs with common initial macro law, not merely the lift-based upper bound (standard Markov likelihood projection; see revised reduction note). |
| Loaded vs insulated (a1016b1) | Retroactivity, dissipative interconnection | Exact matched task/resource comparison within declared thermal model |
| State-complexity theorem (a1016b1) | Spectral theory, Loewner rank and low-rank approximation | Matching worst-case order in normalized physical resource-probe tolerance, with bounded root activity/rate, but exponentially broad time range |

Historical and recent prior art are complementary, not competing. Modern Maekawa et al., Dechant, Tojo et al., Geiger/Hilder–Sharma and communication literature must still be compared at theorem level. A full source audit of the oldest rare papers and a search of pre-2019 spectral approximation of completely monotone functions, Stieltjes transfer functions, quadrature and passive network synthesis are especially important before claiming the state-complexity scaling is new.

## 9. Terminology and paper recommendations

Use task loss, sufficient statistic, statistical experiment, behavioral equivalence, positive realization, strong/weak lumpability, Markov approximation, path-space divergence, physical port, retroactivity, insulation, dissipative interconnection, local detailed balance, resource feasibility/Pareto frontier. Avoid inventing names for existing ideas. Distinguish abstract state count, predictive dimension, hardware volume, latency, activity, mean dissipated work and coupling strength.

Paper I: stationary task-constrained physical realization and its exact resource frontier; use established transport and learning-rate results with explicit attribution; include a small matched co-design/loading illustration, not a universal architecture ranking. Paper II: physical context equivalence, approximate reduction and quantitative necessary state complexity; the new normalized-probe Theta(1/epsilon) result is a useful focused target, not a task-accuracy theorem or fixed-bandwidth result. The papers should share a physical boundary and a concise statement of the main question, not duplicate the full project notebook.

## 10. Next bounded targets

1. Independently review the two new bridges and prior reduction. Check spectral quantile endpoint convention, positive realization, normalization, rate window, and strict work bounds. No new general theorem should be inferred from tests.
2. Prove or disprove stronger state-complexity scaling at fixed reader rate range and absolute work-rate tolerance. Classical rational approximation, quadrature, Hankel singular values, positive realizations and RC network synthesis are the first tools to consult.
3. Connect state complexity to **nontrivial task accuracy** (informative autonomous input) rather than only resource probe accuracy. Use finite families of task/readout tests and physically admissible replacements; avoid free hidden labels.
4. Develop loaded versus insulated interface optimization with actual admissible power ports and physical controls, leveraging Willems and retroactivity theory. A real chemical/circuit comparison requires chemical reaction and circuit kinetic constraints, not only arbitrary Markov rates.
5. Complete the novelty gate and separate focused manuscript drafts. No need to finish all of cybernetics, control, or thermodynamics before publishing a well-scoped result.

This historical audit is a research map, not a complete review of every citation. Particularly request library access to Heller/Carlyle–Paz, original Stratonovich sources, Ho–Kalman scans, original network thermodynamics articles, Keyes/Landauer, and historical analog/chemical realization texts if full text is unavailable. Do not present search hits or bibliographic leads as full-proof comparisons.

## 11. Fixed-bandwidth follow-through

Further historical antecedents: Tchakaloff (1957), Formules de cubatures mécaniques à coefficients non négatifs, Bull Sci Math 81, 123–134; Schechter (1959), On the inversion of certain matrices, Mathematical Tables and Other Aids to Computation 13, 73–77; Golub and Welsch (1969), Calculation of Gauss quadrature rules, Math Comp 23, 221–230, [original journal scan](https://www.ams.org/journals/mcom/1969-23-106/S0025-5718-69-99647-1/S0025-5718-69-99647-1.pdf). The fixed-bandwidth result in [Classical realization and physical loading](../03_Theory/Classical%20realization%20and%20physical%20loading.md) C closes the narrow fixed-bandwidth target for reversible fair-binary roots and probe band [3,6]. Positive moment matching and Cauchy conditioning give logarithmic worst-case state complexity for normalized and absolute incremental work-rate tolerance. The operational physical statement is the candidate contribution, not classical approximation theory. A full Stieltjes approximation/passive synthesis comparison remains outstanding.
