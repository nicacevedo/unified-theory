# Constitutive ordering under finite slew: substantial witness improvement

22 December 2026. The established matched-load linear-transport model has nested projection difference R, additional modes C d'=G R x-(G+g)d, d(0)=0, and D_F=G integral <R F(x),d> dt, signed coarse-minus-refined net source work. The earlier affine iff theorem is for universal ordering over the stated family of refinements and waveforms, including two-child opposing pulses; it is not an iff for arbitrary bounded-bandwidth classes.

## Exact uniform idle gap

For opposing pulses of common positive duration h with 0<=m1<m2, k=(G+g)/C, work reversal occurs iff

    [(1-exp(-kh))^2/(kh-1+exp(-kh))] exp(-k Delta)>1+m1/m2.

Monotonicity and limit 2 of the ratio as h↓0 imply prevention of reversal for *every* positive h iff

    Delta >= (1/k) ln[2/(1+m1/m2)],

when arbitrarily short positive pulses are admissible. For the prior log-effort benchmark, exact interval [0.3101152,0.3101153] certifies the all-dwell gap threshold; the specific thresholds h=.1 -> Delta=.24386591 and Delta=0 -> h=.47964576 are numerical root evaluations (not separate interval-certified roots). No general stabilization under arbitrary inputs follows.

## Improved continuous bounded-slew witness

Set C=4, G=2, g=1, k=.75, equal child weights, F(x)=ln x. The input second coordinate remains x2=2 throughout. The first coordinate is continuous piecewise linear:

| stage | x1 at start | x1 at end | duration |
|---|---:|---:|---:|
| ramp | 2 | 3 | .10 |
| hold | 3 | 3 | .16 |
| ramp | 3 | 1 | .20 |
| hold | 1 | 1 | .11 |
| ramp | 1 | 2 | .10 |

Input range [1,3], max derivative magnitude 10 almost everywhere, duration .67. The derivative has finite jumps; this is a Lipschitz waveform, not continuously differentiable or strictly bandlimited. It starts and ends with common input (2,2). Let p=x1-2 and y=2 d_1. Then y'=p/2-k y, and D_F=(1/2) integral ln(x1/2) y dt. For each stage p=p0+s t,

    y(t)=y0 exp(-kt)+(1/2)[p0(1-exp(-kt))/k+s(t/k-(1-exp(-kt))/k^2)].

Numerical exploration (deterministic SciPy differential evolution on two dwell lengths with fixed ramp corners; not global optimization) found negative D at slew=10. The rounded dwell lengths above are independently certified, without reliance on numerical quadrature. Exact Fraction arithmetic and alternating series bound the exponential; log intervals use range-reduced atanh series. Use 64 equal composite-midpoint subintervals per stage. Since |p|<=1, |y|<=2/3, |y'|<=1, |y''|<=|s|/2+3/4 and x1>=1, the absolute second derivative of the work integrand is at most

    (1/2)[(2/3)s^2+2|s|+|s|/2+3/4].

The composite midpoint error is bounded by that constant times t^3/(24*64^2) per stage. Sum of errors <=4.722e-6 (outward rational enclosures of values and propagated terminal state). The final certificate is

    -0.000286101 < D_F < -0.000276657.

This is a strictly negative work difference and a 20,000-fold lower max slew than the preceding certified 200,000 example, with comparable absolute reversal margin, at a longer horizon. It compares declared waveform feasibility, not equal-deadline universal optimality or physical device cost. Terminal y is approximately -0.0034110463, so there is residual additional-mode energy; at equal inputs afterward it decays with zero projected differential source effort and no further modeled D_F. Exact finite-time complete state reuse is not established. Common-mode/source drive, reservoir restoration and readout are not priced. No dimensionful experimental validation.

## Classification targets

The prior near-affine additive bound D_F>=a E-sqrt(B E)>=-B/(4a)=O(-rho^4) remains a useful constraint when a>0 and finite horizon. Together with the uniform gap threshold and improved slew witness, this supports quantitative classification in amplitude, relaxation and rate-of-change. The exploration at slew 5 did not find reversal in the restricted five-stage family; it does not prove impossibility or a minimum slew threshold. Optimize at common output service, horizon, amplitude and normalization before comparing margins; avoid increasing absolute work by replicating devices. Fully loaded nonlinear transport and complete source/controller boundaries remain open. Generic energy ordering for all systems is not claimed.
