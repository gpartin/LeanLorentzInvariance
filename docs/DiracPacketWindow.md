# Joint free Dirac packet bounds and fixed-boost refinement

## Preflight

The finish line is a smaller four-component bound at the original packet
event, a uniform certificate over a spacetime window, and a precise verdict
on refinement at fixed nonzero boost. The starting point is the V3.7
transverse free sector and [the axial and diagonal replay](DiracPacketReplay.md).
The linked replay records the exact governing equations and both canonical
authority hashes.

Use the exact centered force symbol for the spinor amplitudes. Keep both
native amplitudes in the corrected Fourier sums, and bound each omitted
phase tail independently. For the window, exploit the cancellation of the
common continuum phase and bound the two chart times and their difference.
Exclude fitted amplitudes, continuum propagation in place of native
propagation, and any change to the native mass or action.

Use the original three momenta, mode weights, step, and baseline event.
Check both basis preparations and a relative-phase mixture. Sample the axis,
face diagonal, and a direction with three nonzero components at rapidity
0.015. Use a box with x in [6, 8], y in [1, 3], and z in [4, 6] and a time
window [2, 4], including the original event. Validate the window geometrically
for every chart and verify a sample grid using rational enclosures and a
separately stepped native recurrence.

The native registers are complex Psi and chi. The prepared transverse
tangent carries two complex positions and a centered difference velocity,
from which the Dirac readout is reconstructed. This is a free-wave
comparison at external coordinates. Continuum momenta, boosts, and events
provide the reference. The calculation is scoped to those observables.

For the continuum question, hold physical cone speed, rest frequency, and
observation scales fixed. Test whether the fixed native gap and speed admit
a shrinking cell scale. Independently, hold a nonzero admitted reference
boost fixed on a rest mode and bound the residual in its exact C19
dispersion as the time step shrinks. Both tests must follow the actual
native inputs without assuming spacings that change the action.

## Packet results

The [joint certificate](../LeanLorentz/DiracPacketWindow.lean) derives the
centered velocity magnitude from the force symbol. It compares two
signed-phase reconstructions with their own exact native amplitudes. The
comparison takes the norm after the complex mode sums, and only the
analytic phase remainders add separately.

At the original event, for the first spin preparation and rapidity +0.015:

| Boost direction | Previous bound | Joint bound | Observed discrepancy |
| --- | ---: | ---: | ---: |
| Cube axis | 3.18526e-3 | 1.12317e-4 | 8.89595e-5 |
| Face diagonal | 4.28662e-3 | 8.99503e-5 | 6.66153e-5 |

The uniform theorem matches the reference momentum and event along the
same frame path. It bounds every event in the box via the recorded
inequalities on the first chart time and the difference between the two
chart times. The verifier derives the maximum time difference from the
boost and the box dimensions, with outward rounding. It checks eight
corners and the center at times 2, 3, and 4, for each of three directions
and three spin preparations. The mixed preparation supplies equal native
position magnitudes in relative quadrature.

| Boost direction | Largest sampled discrepancy | Uniform upper bound over the full window |
| --- | ---: | ---: |
| Cube axis | 1.18930e-4 | 3.25184e-4 |
| Face diagonal | 1.06430e-4 | 3.33288e-4 |
| Three-axis direction (2,1,2)/3 | 1.28514e-4 | 4.51022e-4 |

All 243 checks passed. Rational interval arithmetic encloses both the
analytical budget and the native modal outcome. A separate floating-point
replay steps the centered recurrence and checks each output component.

## Fixed boost and physical calibration

[The fixed-boost proof](../LeanLorentz/FixedBoostRefinement.lean) starts
from the reference boost of a massive rest mode. At any fixed nonzero
rapidity in the axial band, it has a nonzero native wave number k. The
C19 spatial symbol is 24(1 - cos k), and the continuum spatial term
is 12k². The resulting deficit is at least (119/120) k⁴ on |k| ≤ 1/2.
The time-step estimate proves that at least half that deficit remains
for sufficiently small centered time steps. The frequency tends to the
semidiscrete C19 value as the step tends to zero.

For rapidity +0.015, the rational replay encloses the semidiscrete
squared-frequency deficit at about 4.58125e-5. At step 1/400000 the
centered deficit is about 4.57446e-5. These figures compare the boosted rest
mode with its reference mass shell, in native squared-frequency units.

A separate limit theorem considers a common physical length per cell and
time per native time unit. If the native gap tends to 19 and the measured
rest frequency and cone speed tend to positive constants M and c, then
the cell length tends to c·19/(M·√12), which is positive. This remains true
even when calibration is imposed only in the limit. Thus this calibration
of the canonical free sector cannot realize a shrinking physical cell
with both quantities fixed. The proof addresses the specified free-sector
observables and common unit conversion.

## Red team

- The paired amplitude estimate uses the exact centered-force readout
  at preparation. Native phase rates remain under the signed remainder
  bound. The independent recurrence checks sample alignment and the
  inverse spin transformation.
- The window theorem is uniform only for matched reference events in the
  stated time and time-shift bounds. The stronger bounds at individual
  points are reported separately. The three-axis preparation checks the
  rotation, boost, and inverse rotation against the expected direction.
- The fixed-boost calculation keeps rapidity nonzero and keeps the lattice
  wave number of the boosted rest mode fixed. Shrinking the unboosted
  packet's momenta and time step had shown improvement on a finite ladder.
  The rest-mode calculation identifies the residual that the ladder
  could not resolve.
- Running both the point comparisons and the refinement diagnostic leaves
  the V3.7 action and the native coefficients at their pinned values.

Run `lake build`, `lake env lean checks/Stage7.lean`, and
`python -B experiments/verify_dirac_packet_window.py`.
