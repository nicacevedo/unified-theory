# An idealized conditional copy into a thermal bit

**Question:** What does one explicitly specified copy operation cost within a declared thermodynamic boundary? This is a limiting thought experiment, not a complete physical measurement cycle or a universal measurement cost.

## Starting state and protocol

Let A ∈ {0,1} be an externally available, fixed control value. The separate memory bit M starts independent of A, in equilibrium with equally energetic states, so P(M=0) = P(M=1) = 1/2. Let the bath temperature T be positive. For each fixed A, perform these ideal operations:

1. While in contact with the bath, quasistatically raise the energy of the memory state M ≠ A from 0 to Δ > 0; keep the matching state's energy at 0.
2. Isolate the memory from the bath and instantaneously return the raised energy to 0. The memory state does not change during this quench.
3. Reconnect it to the symmetric hold dynamics described in the [two-state memory note](Two-state%20memory%20retention.md).

The controller is assumed to know and hold A throughout the quasistatic operation. Its measurement, memory, control work and any back-action are outside this boundary. The protocol also assumes arbitrarily slow equilibration, perfect control and no work to isolate or reconnect. It therefore cannot be directly inserted into the finite-time sensor comparison without modeling how A remains available while copying occurs.

## Copy error and work

At the end of step 1 the probability that M differs from A is

    e_c = 1/(1+exp[Δ/(k_B T)]),    0 < e_c < 1/2.

The equilibrium free-energy change during the quasistatic raising step is k_B T log[2/(1+exp(−Δ/(k_B T)))]. During the isolated quench, mean work on the memory is −e_c Δ. Thus the mean net work delivered to the memory by this ideal conditional protocol is

    W_copy = k_B T [log 2 − H_b(e_c)],
    H_b(e) = −e log e − (1−e) log(1−e),

using natural logarithms and the convention 0 log 0 = 0. The formula holds for either fixed value of A, hence also after averaging over any distribution of A. As Δ approaches zero, error approaches 1/2 and work approaches zero; as Δ tends to infinity, error approaches zero and work approaches k_B T log 2. These are limits of this particular protocol, not costs mandated for all measurements.

The copy conditional channel is binary symmetric. If the initial copy error is independent of the hold process and the hold bit flips with rate κ for time h, the final error relative to A is

    e_total = e_c + (1−2e_c)[1−exp(−2κh)]/2.

This formula requires the assumed independent symmetric hold dynamics. It describes only the copy and hold, not the cost or time of establishing A or of later reading and reusing the memory.

## Information and work in this protocol

Immediately after copying, the mutual information in nats is I(A;M) = H(M)−H_b(e_c). Therefore the same work expression can be decomposed as

    W_copy/(k_B T) = I(A;M) + [log 2 − H(M)].

The first term is correlation with A; the second is the memory marginal's deviation from a uniform distribution. Both are nonnegative. Equality W_copy = k_B T I(A;M) holds when the memory marginal is uniform; an unbiased A is sufficient for that condition when e_c < 1/2. This is a bookkeeping identity for the stated initial equilibrium and protocol, not a claim that work equals information in every measurement process. Memory errors during the hold can reduce the correlation, and the copy's prior work is not automatically recovered.

## Accounting and literature

The final memory has equal energy levels, but it remains correlated with A. Preparing the next cycle's independent equilibrium memory and accounting for the controller require a specific reuse protocol; no additional fixed reset charge is assumed. [Sagawa and Ueda (2009)](../01_Literature/Sagawa%20and%20Ueda%202009.md) study measurement and erasure in thermodynamic memory models; their published erratum and associated comment are noted there. The present calculation follows directly from the explicitly stated equilibrium free energies, and makes no claim to improve or reproduce their general bounds.
