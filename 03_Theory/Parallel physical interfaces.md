# Parallel physical interfaces and the limits of resource-aware abstraction

**30 November 2026 UTC; baseline fdcc216.** S23–S25 extend the serial S16–S19 result toward the original physical-composition question. All claims concern stationary finite CTMCs, autonomous input X, physically observed symbol Z (a function of device state alone), positive thermal refresh kernels and explicitly compensated back-action. Work and activity are mean rates. Preparation, fabrication, intrinsic input maintenance, physical decoder and unmodeled propagation costs are excluded as before. Author derivations; independent review and novelty comparison remain necessary.

## S23. Exact parallel interface and operational converse

Let n distinct readers independently refresh at positive rates lambda_j from row-stochastic kernels K_j conditioned on the common Z. The clocks and fresh random draws are independent of the upstream process and each other. At one final observation instant define

    M_n(x,z_1,...,z_n;s_1,...,s_n)
        = Pr(X_0=x,Z_(-s_1)=z_1,...,Z_(-s_n)=z_n).

By conditioning on independent exponential last-refresh ages and the upstream trajectory,

    U_bank(x,v_1,...,v_n)
       = integral_[0,infinity)^n sum_z M_n(x,z;s)
          product_j [lambda_j exp(-lambda_j s_j) K_j(z_j,v_j)] ds.

This determines every bounded one-time decision loss at the labeled bank. Do not assume conditional independence of the readers given current X or Z: they share an input history. Individual reader work and activity still equal the S16 KL and inner-product contractions of the ordinary two-time transform T_Z(lambda_j). Total costs add since every child interaction-energy change is compensated and every resolved jump counted once. A further readout of the tuple generally needs up to 2n root observations to compute its two-time law.

Conversely, fix strictly positive invertible square K_j. Equality of the full labeled X/readers law for all independent positive rates implies equality of M_n: invert the tensor product of the kernels, divide by product_j lambda_j, and apply uniqueness of the multivariate Laplace transform, successively in each argument. Continuity of CTMC finite-dimensional probabilities removes exceptional null sets and covers coincident ages. Sufficiency follows from the displayed formula. This is an operational equivalence for these labeled tests, not minimal dimension or necessity for any restricted Bayes loss.

Known finite order provides an upper bound: for two chains with n_1,n_2 full states, equality of M_k for arbitrary ages through k=n_1+n_2-1 (and the input prior) implies equality for all k. Order times from oldest to newest; each word probability is a stationary row multiplied by matrices D_z exp(tQ), then by a current input indicator column, where D_z is the diagonal symbol indicator. Form block diagonal matrices for both chains and the signed initial row (p_1^T,-p_2^T). The reachable row spans for words of length <=k are nested; equality between successive spans implies invariance under all event/lag matrices. Starting at dimension one in dimension n_1+n_2, stabilization occurs by length n_1+n_2-1. Annihilation of every terminal column up to that length therefore implies annihilation for all words. This is a standard weighted-automaton equivalence argument, not a new automata theorem; it requires exact data for all lags and a bound on full hidden order.

## S24. Arbitrarily high temporal order matters even for one-time external-input inference

For odd n>=3, construct a hidden phase process on the n-cycle with phase jumps to each cyclic neighbor at rate 1/2. Its hidden tuple contains n signs. On either direction of the edge n-1<->0 redraw the tuple uniformly; other edges keep it. In A, draw uniformly from tuples of product +1; in B, draw all signs independently. The generators have reciprocal equal rates, flat energies, uniform stationary mass, activity 1, zero work. Output Y is the sign at the current phase.

All laws of at most n-1 samples of Y agree: conditional on phase path and redraws, any proper subset of a tuple is independent fair, and repeated indices refer to the same sign. For n distinct ordered samples the expected product in A is the probability that the n different phases of one unreplaced tuple are sampled; in B it is zero. The probability in A is positive, as the event of starting at 0 and making exactly one non-redraw forward jump in each interval has positive probability. Other phase/redraw patterns contribute zero or one, not negative values. Odd n excludes an all-even multiplicity product.

Adjoin to each chain the same independent-from-Y thermal memory M of fair telegraph X (flip rate r/2). M refreshes at gamma with alignment eta in (0,1); its fixed-input flip rate is gamma(1-eta X M)/2, energy -theta atanh(eta) X M, and source flips are compensated. Observe Z=M Y (a physical label of the upstream states; X jumps do not change it). Both upstream chains have equal work and activity and equal mixed laws M_k for k<n, including U and the entire pair law T. Their hidden phase state counts are n*2^(n-1) and n*2^n. If abstract state count is a resource, double A by adding a fair replica label redrawn on each existing phase jump, splitting each old rate into two reciprocal half-rate edges; the projection, exit rates, work and activity are unchanged. This does not establish equal hardware volume or fabrication cost.

Attach n independent identical binary thermal readers of Z, rate lambda>0, alignment beta in (0,1), with compensated energies and common final joint decoder. All proper subsets have equal mixed laws in A/B. In B all odd sampled-Y moments vanish; all even sampled-M moments conditional on X_0 are independent of X_0 by joint sign reversal. Therefore every conditional moment of the reader bank is independent of X_0 and the full bank's normalized MMSE capacity is zero.

In A,

    E[X_0 product_j R_j]
       = beta^n E_ages [ E(X_0 product_j M_(-s_j))
                          E(product_j Y_(-s_j)) ] > 0.

The M factor is strictly positive: condition on its independent Poisson refresh epochs, cancel even multiplicities of samples from the same epoch. An odd number of events remains, so the expected product with X_0 is eta to that odd power times an even telegraph moment. The latter is a product of positive exp(-r Delta) factors on consecutive paired ordered times, by Markov conditional expectation. The Y factor is nonnegative and positive for distinct ages, almost surely. Hence the simple product of reader signs correlates with X_0, giving positive MMSE capacity by Cauchy-Schwarz. The mathematical decoder needs no hidden state or age; its physical implementation is not priced.

All individual reader costs agree by S16 because T agrees; so do upstream costs. Thus no fixed finite mixed temporal order suffices for exact one-time tasks after arbitrary fan-out. Even uniformly bounded mean work/activity alone do not remove this exact obstruction: choose all lambda_j=1/n, fixed beta, so total reader activity <=1 and work/theta <=beta log((1+beta)/(1-beta)). Size, response times and the number of readers grow; the positive capacity need not be bounded away from zero. This is NOT a fixed-tolerance, fixed-latency or fixed-hardware complexity lower bound, or proof that such encodings are good designs.

**Exact n=3 witness.** r=1,gamma=2,eta=1/2,lambda=1,beta=1/2. Upstream W/theta=log(3)/6, activity=11/6, full joint state counts 48 and 96 (optionally equalized by lift). Let Q be upstream row generator, p stationary column, Z and X sign vectors. For k distinct readers define v_k(s)=E[1{upstream=s} product_(j=1)^k R_j]. Stationarity gives

    v_0=p; (k lambda I-Q^T)v_k=k lambda beta diag(Z)v_(k-1).

Each reader refresh replaces one factor by beta Z. The exact rational calculation gives common E[R_i]=E[X R_i]=0, E[R_iR_j]=c=8131/113832, E[X R_iR_j]=E[R_1R_2R_3]=0. The triple input moment is tau=40031/274790448 for A, zero for B. The common exponential autocorrelation P of Z is 8131/28458; each reader W/theta=log(3)(1-P)/4, activity=(1-P/4)/2. Final tuple density is (1+c sum_(i<j) v_i v_j)/8. A's exact capacity is

    tau^2 [1/(4(1+3c))+3/(4(1-c))]
      =104236579070167/4845901663391994003600 > 0,

approximately 2.1510e-8; B's zero. The effect is deliberately qualitative, not practically large. Run python 04_Experiments/check_parallel_interfaces.py (SymPy); the exact 48/96-state stationary and moment solves passed locally.

## S25. Finite feedforward networks

For a finite directed acyclic graph of compensated refresh modules, a node kernel may depend on a specified tuple of parent symbols. The joint access and corresponding energy compensation must be admissible physical operations. Use independent clocks and draws; each parent change is compensated for the energy of every affected child, preserving all prescribed rates. A node's individual resource cost is S16 applied to the pair law of its parent tuple.

Evaluate any finite set of observation queries by recursively conditioning on each node's last refresh before its queried time, then querying its parents at that time. If two queries reach the same node and refresh event, reuse the same draw. The recursion terminates at root observations, their number bounded by the sum of the numbers of root-to-queried-node directed paths (count a root query as one); reused events reduce it. Conditional on the independent clock histories, the joint observed law is a stochastic pushforward of the mixed root law at those times. The same argument applies to the two-time parent tuple needed for each resource contraction. Hence the full mixed trajectory law and root work/activity suffice for any such fixed finite graph; a finite order depending on the graph and queries suffices. Several roots require their joint law. This does not cover feedback, adaptive control, hard budgets or physical delays beyond the modeled modules.

If two roots' mixed laws through the required order differ by TV at most epsilon uniformly over times, common clock averaging and stochastic pushforward give <=epsilon discrepancy for all queried laws. Thus bounded one-time task risk differs by <=epsilon, and the summed added work and activity discrepancies are <=theta*epsilon sum_j lambda_j log(1/kappa_j) and epsilon sum_j lambda_j, respectively (kappa_j=min positive kernel entry). Add root discrepancies. No guarantee from finitely many noisy samples is inferred.

## Two proof gaps identified by the fdcc216 reviewer

1. Hidden-state K8 bound used in S20/S21: project full physical state h to z. The full input learning term is sum_(x,y,h) pi_x Q_xy phi(P(x,h)/pi_x,P(y,h)/pi_y), phi(s,t)=s log(s/t)-s+t. Joint convexity and homogeneity (log-sum) imply it is >= the projected term ell(U). Triangle inequality gives D(P)>=D(U); H_A is increasing on its finite domain. Applying full-state K8 gives ell(U)+H_A(D(U)) as a lower bound with total physical activity A. The observed projection need not be Markov. This is necessity, not attainment under hidden constraints.
2. S18 repeated-rate derivatives: at a distinct layer rate, j derivatives of the transfer rule at mu require upstream derivatives through j at mu and the ordinary value at the layer rate. At coincidence the analytic divided difference requires derivatives through j+1. Inductively all stage costs need initial derivatives through multiplicity minus one at each distinct listed rate. Include any final transform query rate in the list. This is a sufficient data bound, not stable numerical interpolation.

## Prior art and scope

The statistical ingredients are established: [Predictive Representations of State](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html), [Tzeng probabilistic automata equivalence](https://doi.org/10.1137/0221017), and elementary k-wise independence. [Censi co-design](https://arxiv.org/abs/1512.08055) already formalizes serial, parallel and feedback feasibility composition. The specific physical resource tests and reciprocal one-time-task counterexample are candidate contributions; they do not replace existing general theories. See the [literature-led research map](../05_Research_Journal/Literature-led%20research%20map.md) for closest physical antecedents and evidence limits. No claim of originality until full comparison and independent review.

## Review revision (30 November 2026, second agent; text above preserved)

An independent referee pass rebuilt the explicit 384- and 768-state chains (upstream plus three readers) in floating point. It reproduced c, τ, P and the capacity 2.151025e-8, and checked symbolically the S18 repeated-rate rule for three coincident stages. Every S23–S25 claim and the hidden-state K8 projection are **correct**. Required convention fixes:
1. **S25:** TV means half-L1; with L1 every constant doubles. The decision bound needs a loss with values in [0,1]; otherwise multiply by the loss range. The ε hypothesis must cover the root order needed by each parent-tuple *pair* law (up to twice the path count), not only the queried laws. The work constant log(1/κ) is right and can be tightened to log(1/κ) − H(K_i).
2. **Hidden-state K8:** state explicitly that input jumps leave the hidden coordinate h unchanged (autonomous X, no simultaneous moves) and that A counts every device jump, including hidden ones.
3. **S24 script:** it checks moments and capacity, not the stated upstream and reader work and activity values. The referee checked those by hand (log 3/6 and 11/6; log 3·(1−P)/4 and (1−P/4)/2).
4. **Novelty:** the order hierarchy and the N₁+N₂−1 bound are known automata/HMM facts (Tzeng 1992; Ito–Amari–Kobayashi 1992; continuous-time aggregated chains: Fredkin–Rice 1986, Rydén 1996). Verify Tzeng §3 for the exact N₁+N₂−1 wording before citing it. No stochastic-thermodynamics use of the parity construction was found in a targeted search.

**Fixed-tolerance follow-up:** [Noise-limited abstraction order](Noise-limited%20abstraction%20order.md) (S27) bounds the S24 effect. At bounded total reader coupling, order-k agreement is ε-sufficient with k independent of the number of readers.
