# Constitutive work ordering: proof audit and bounded-waveform witness

Status: reconstructed proof for the specified linear transport coordinate and matched proportional loads (snapshot entries 3,4,5,6). Not a statement about all electrical or chemical mechanisms. Net source work means signed energy delivered by the input reservoirs or sources, not total physical expenditure.

Let R be the difference of two nested weighted orthogonal projections representing refinement modes. Additional-mode response d(0)=0 satisfies C d'=G R x-(G+g)d, C,G>0,g≥0; D_f= W_coarse-W_refined=integral G <R f(x),d> dt. Inner product uses fixed weights; input x lives in an interval of the physical transport coordinate, f is its conjugate effort. The work identity assumes the matched loads/weights and initial hidden differences of the earlier model. Other loading and boundary conditions need a new identity.

For f(x)=a x+b, R kills constants. Multiply the response equation by d and integrate to get

    D_f=a E,
    E=C||d(H)||²/2+(G+g) integral ||d||² dt ≥0.

Thus affine f with a≥0 suffices. Negative affine slope fails for any nontrivial differential excitation. For necessity among continuous f on an interval, nonaffinity implies a triple x0,x0+l,x0+2l of equally spaced admissible points for which the two adjacent chord slopes differ (otherwise midpoint equality, continuity, and dyadic interpolation imply affine). Set m1<m2 by labeling the chords, and drive two equal-weight child inputs with differential vector v then -v, ||v||²=l²/4. Arrange the first chord for m1 and second for m2 by orientation, so R f equals m1 v then -m2 v. With stage duration h and k=(G+g)/C,

    J=G²/C [h/k-(1-exp(-kh))/k²],
    B=G²/(C k²)(1-exp(-kh))²,
    D_f=||v||² [(m1+m2)J-m2 B].

As h→0, B/J→2, hence D_f/(||v||² J)→m1-m2<0. Any horizon allowing sufficiently short two-pulse inputs admits a negative witness, without unbounded amplitude: the triple can be within the declared bounded interval. For a prescribed fixed slew/bandwidth bound, the necessity proof does not automatically work. Nor does it establish ordering for unequal constitutive laws, unmatched loading or nonzero added-mode initial energy.

## New finite-dwell / gap criterion

Insert an idle interval of duration Delta with differential drive zero between the pulses. No differential effort acts during the gap; the additional mode decays, so the cross term B becomes B exp(-k Delta). For 0≤m1<m2,

    D_f<0 iff [(1-exp(-u))²/(u-1+exp(-u))] exp(-k Delta) > 1+m1/m2,
    u=k h.

The dwell ratio is strictly decreasing from 2 to 0: its derivative has the sign of 2u exp(-u)+exp(-2u)-1 = 2 exp(-u)(u-sinh u)<0. This establishes a unique dwell threshold at zero gap and a finite gap threshold whenever the zero-gap value exceeds 1+m1/m2. Thus a finite memory of the added mode, not nonlinearity alone, controls reversal in this benchmark. One can use the threshold predictively without simulating the full network. Other slopes can be handled directly by the signed expression rather than this positive-slope criterion.

For chemical ideal-dilute effort f=ln x, normalized C=4,G=2,g=1, two equal-weight children, x=(3,2) then (1,2), h=.1, m1=ln(3/2), m2=ln 2. Rational interval arithmetic certifies D≈-0.000268842776492281 (theta-normalized work); gap .1 gives negative, .3 gives positive. For comparison an affine electrical effort gives D≥0 with the same response law. This is a model constitutive effect, not an empirical chemical-versus-electrical advantage.

## New bounded-slew counterexample

Restrict all inputs to [1,3]. Set x to the preceding discontinuous pulse, augmented with reference inputs (1,1) for length ell before and after (zero added-mode drive and effort there). Let y replace both edge jumps with linear ramps of length ell and the central jump by a centered ramp of length ell. Then integral ||x-y|| dt≤2 ell; max coordinate slew≤2/ell. For all such waveforms max ||R x||≤1, max ||R ln x||≤1, and the logarithm's Lipschitz constant ≤1. More generally if M_x, M_f bound the projected drive and effort, and L_f is a Lipschitz constant, solving the response ODE in convolution form gives

    |D_f(x)-D_f(y)| ≤ G²/(G+g) (M_x L_f+M_f) integral ||x-y|| dt.

Proof: split integrand difference into changed effort times d_x and effort at y times (d_x-d_y). The convolution kernel has L1 norm G/(G+g), bounding both sup ||d_x|| and integral ||d_x-d_y||. Thus with ell=1e-5 and horizon .20002, max slew≤200000 and |D_f(x)-D_f(y)|≤16 ell/3. The certified negative discontinuous D implies D_f(y)<-0.00021. This removes the infinite-slew objection for one explicitly bounded waveform, not for arbitrary realistic slew constraints or hardware. Input actuation costs and reservoirs' restoration are not modeled.

## Near-linear response

If R f(x)=a R x+R b(x), a>0, write B0=integral G² ||R b(x)||²/(G+g) dt. By Cauchy-Schwarz and E≥(G+g) integral ||d||²,

    D_f ≥ a E - sqrt(B0 E) ≥ -B0/(4a).

For smooth f on an amplitude radius rho around a fixed operating point with bounded second derivative, b=O(rho²), hence additive violation O(rho⁴) at fixed horizon/parameters. It does not establish relative order at small E or when the local slope vanishes.

## Physical boundaries and literature

Affineness is in the physical coordinate x for *linear transport* and its effort-flow pairing. Affine unit changes preserve the classification; arbitrary nonlinear reparametrizations generally change the transport equation, weights and conjugate flow. Transforming the full physical pairing consistently preserves physical work, not the bare equation f(x)=ax+b in arbitrary coordinates. For a resistor x is the appropriate voltage/transport coordinate in the matched model; for ideal dilute chemical diffusion x is concentration with chemical potential proportional to log x. Finite chemical/supply reservoirs, nonlinear kinetics, pump energy, losses, readout and controller can change total resource order. Negative D is net source-work reversal, not negative entropy production. Established bond-graph effort-flow formulations and dissipativity theory already supply the underlying bookkeeping; the candidate contribution is the exact universal ordering condition and its finite-waveform obstruction under this particular transport and refinement model. Full theorem-level external novelty clearance and comparison with nonlinear passivity/interconnection literature remain open.
