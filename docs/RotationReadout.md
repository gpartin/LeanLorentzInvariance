# Stage 6 rotation of a material optical readout

## Design and preflight

Prior results are V405-LORENTZ006-WAVE-CLOCK-RANGING-20261212,
V405-LORENTZ007-FREE-WAVE-REFINEMENT-20261212 and
V405-LORENTZ007-BOUNDED-VACUUM-CERTIFICATE-20261213. The open layer is the
directional light frequency after using a matter clock and matter fringe
ruler together. The older runs checked a common speed and Doppler to
about 0.53 percent and 0.00120. This test targets the smaller C19 rotation
split on a steady optical carrier with the same material readout.

The finish line is a signed prediction and its wavelength order in Lean,
a live rest comparison, and a live comparison with a moving receiver.
Both fields follow the exact V3.7 centered update. The optical record
comes from the Stage 6 aligned matter force with its local onsite term
removed. Use two initially prepared matter quadratures, the ruler
intensity beat, a stationary matter clock, and a freely moving matter
clock. Keep all six complex components live once initialized. Exclude
a calibrated light speed, an imposed receiver trajectory, a readout of
optical chi in the measured ratio, and substitutions for the native force.

The prepared reference has optical wave number q along a cube axis or a
face diagonal and a ruler made from matter carriers with projections
+q/2 and -q/2. Rotate the preparation including its internal polarization.
Use q = 0.45, 0.225 and 0.1125 and launch momenta 0 and +/-0.45 for the
receiver. Compare both optical signs. Use a common clock reference,
estimate wavelength and motion from the observed fringes, and measure
optical cycles per clock cycle. Recover the rest-referenced carrier
count by adding the measured signed phase due to motion over the
fringes. Lean models the matched plane-carrier ideal.

Live acceptance requires matched measured wavelengths, a detectable
matter record, the predicted positive axis-to-diagonal split at each
wavelength, and agreement within 15 percent of that split under time
step, amplitude and box controls. Preserve any failed controls or
insufficient-precision result. A dark run qualifies the material pickup.
The stable prediction concerns phase rates of prepared light. It is
distinct from the older round-trip group-delay estimator.

Each cube evolves complex Psi and chi. The comparison uses a live
material receiver, phase clock counts, and live fringe counts. The
continuum reference is an isotropic optical frequency at fixed wavelength.
Lattice coordinates locate the sampling apertures and remain reported
as diagnostics. This is a finite preparation and native wavelength
ladder. It carries no physical length calibration.

[Stage 1](Stage1.md) gives the two equations and their action. The
framework authority is v40.5/FlatV37 with chi0=19, B=1, kappa=19.
SHA-256 of the governing specification is
57b5efb0c7a2121d3c7c0f8bdf1db5f8d5d82b0e47b166c90dded42c4a61cb33.
SHA-256 of the lock is
aa0c54a4adb7a4cc34732a7f4ed6f0c84dc24c1792cdfc629b66cb1da963bc76.


## Readout resolution check

The first precision probe used strengths 1, 1/2, and 1/8 on the most
demanding planned case, the longest wavelength with a moving receiver.
The measured rotation split already had the correct sign at all three
strengths. The independent pitch gate failed at strengths 1 and 1/2.
Halving the preparation reduced that pitch error by a factor of four,
consistent with quadratic material loading. Retain those controls in
the probe receipt. Use strength 1/8 for the qualification matrix and
strength 1/16 for the paired amplitude control. The action, carrier,
readouts, test tolerances, and wavelength ladder remain as designed.

The red-team replay also qualifies the two stationary clocks against the
same native interval as a simulator diagnostic, to bound a false rotation
signal from unequal reference clocks. It compares each moving receiver
with its matching rest history after the fringe correction. The allowable
residual is 15 percent of the predicted difference of the optical count
rates. These checks use the same live histories and tolerances.

## Lean prediction

The [Lean proof](../LeanLorentz/RotationReadout.lean) first proves that
opposite native wave vectors have equal centered phase on the low
branch. Two equal-frequency matter carriers with wave numbers +q/2
and -q/2 give an intensity proportional to 1 + cos(qx). One optical
wavelength therefore spans one measured fringe interval in the ideal
preparation. The receiver correction adds the signed fringe motion to
the optical phase accumulated at the moving receiver and refers the
result to the stationary matter clock. This cancels the carrier's
position-dependent phase for any receiver displacement in the plane
carrier model.

The signed rotation theorem compares squared optical cycles per rest
clock cycle after a rotation from the axis to the face diagonal. With
s = q² and R the native rest clock rate, the face-diagonal value minus
the axis value is positive and bounded below by
(s³/60 - s⁴/560)/R². The upper bound is
(36/25)(s³/60 + s⁴/560)/R². Both phases lie in the centered low band,
the wave numbers have the same magnitude, and the mass clock obeys
the native centered rest law. The sixth-power size of the squared
count-rate split comes from the C19 coefficients.

The material receiver proof expands the actual exterior-area force.
After the local onsite term is removed, the aligned matter force
contains the conjugate optical component times the transverse clock
curvature. The two remaining terms track aligned matter and the
orthogonal optical component. The live receiver estimates phase from
the force divided by the clock curvature. The full evolution retains
the two remainder channels.

## Live rotation and wavelength results

The baseline rest comparisons are at a time step of 1/128. Each
fraction is the difference of the two optical count rates divided
by their mean.

| Nominal wavelength in native cell lengths | Predicted squared rate split | Measured squared rate split | Relative optical frequency split |
| ---: | ---: | ---: | ---: |
| 13.96 | 3.77857e-7 | 3.77831e-7 | 28.597 ppm |
| 27.93 | 5.96027e-9 | 5.95985e-9 | 1.78167 ppm |
| 55.85 | 9.33501e-11 | 9.33412e-11 | 0.111263 ppm |

The face-diagonal readout is higher at every tested wavelength.
Doubling the wavelength reduced the relative frequency split by about
16 each time. Across 80 freely evolved full-field histories, all 38
axis-to-diagonal comparisons and 44 matched motion controls passed.
The worst split error is about 0.029 percent of the predicted split.
The reference-clock orientation bias is below 5.6e-12, and the
largest optical-to-fringe pitch mismatch is below 4.3e-9.

For the shortest axial wavelength, the raw moving-clock counts are
about 0.0750 and 0.0881 cycles per tick for opposite optical launches.
The rest value is about 0.0813. Referencing the moving receiver to the
measured rest clock and accounting for its measured fringe motion
leaves a residual below 0.071 percent of the predicted rotation
difference across the tested cases. All four dark runs report zero
aligned material force.

[Full receipt](../experiments/rotation_readout_receipt.json) and
[loading probe](../experiments/rotation_readout_probe.json).

## Red team

- The live solver uses the exact planar quotient of all 18 directed
  C19 neighbors. An independent comparison on a 9³ periodic grid
  with random complex fields reproduced both full-force quotient
  evaluations to below 9e-16 in maximum absolute error.
- Both clock records come from evolving complex matter waves. The
  fringe pitch comes from the live intensity harmonic. The optical
  readout uses aligned matter force and local clock curvature.
  The transverse light field sets the initial carrier and evolves
  freely throughout the run. It is absent from the measured optical
  phase formula.
- The earlier high-strength misses, time-step halving, half-strength
  holdouts, larger boxes, launch reversals, and dark runs remain in
  the receipts. The localized rest packet has a common finite-width
  clock offset relative to an ideal zero-momentum clock. The paired
  orientation check measures the much smaller difference between
  those reference clocks separately.
- The result concerns a prepared coherent carrier observed in the
  Stage 6 apparatus with a shared stationary fringe and clock
  reference. The two clock traces are indexed on common native
  layers in the numerical test. It establishes a directional
  effect in that apparatus and bounds the tested motion residual.
  An autonomous comoving reference or an SI-scale prediction
  requires its own measurement.

Run `lake build`, `lake env lean checks/Stage6.lean`, and
`python -B experiments/rotation_readout.py`. The dedicated loading
diagnostic uses `--probe` and returns a failure status because it
retains the two deliberate high-strength pitch misses.
