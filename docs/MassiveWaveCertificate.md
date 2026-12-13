# Signed massive-wave frequency error

Stage 7 compares prepared free vacuum waves from the v40.5 action. Each
lattice site evolves the same complex fields with the same centered time
update. The comparison uses finite packet components and continuum
reference events related by the established frame maps. See
[the Stage 7 scope](Stage7FreeWaveBounds.md).

## What the rest gap buys

The existing Stage 7 matter envelope bounds the absolute phase-rate error
in each chart using the rest frequency of 19. The new proof uses that same
gap and separates the error into a **signed leading correction** and a
smaller remainder. It computes the leading correction from momentum and
the time step before comparing two charts.

Let `s = |k|²`, `E = 361 + 12s`, and `B = max(s², 13600 dt²)`. For an
admitted massive chart with positive time step at most `1/40`, the signed
leading correction and the remainder bound are

```text
C(dt, k) = (dt² E²/12 − s²) / (2 √E)
R(dt, k) = (63 dt² B + 152000 dt⁴ + s³/15 + (B/38)²) / 38
```

The C19 spatial correction contributes the negative term. The centered
time update contributes the positive term. The rest gap bounds the
denominators used to convert squared-frequency errors to frequency errors.
Lean proves that the actual centered rate differs from `√E + C` by at most
`R`. [Frequency proof](../LeanLorentz/MassiveWaveCertificate.lean)

## Comparing two frames

For corresponding momenta and events, the continuum reference phases agree.
For each matched mode, the new bound compares `t C(dt, k)` and
`t' C(dt', k')` before taking their absolute difference. This preserves
the cancellation between similar shifts and retains the effect of different
observation times. The two remainder bounds and the two supplied component
amplitude discrepancies enter the final packet bound. The certificate
applies to scalar components of prepared free massive packets at the
existing reference-event comparison. Operational measurements with moving
clocks and rulers retain the scope of their separate checks.

## Replaying the reported packet

The [Stage 4 three-mode fixture](Stage4.md#nonzero-packet-check) has equal
reference and native amplitudes. The verifier replays the scalar discrepancy
in floating point and independently encloses the analytic budget using
exact rational arithmetic with enclosures for square roots and the boost.

| Quantity | Native component amplitude |
| --- | ---: |
| Stage 4 reported bound | 3.103 |
| Stage 7 mass-gap envelope on the same fixture | 0.0222578578 |
| Signed bound from the new theorem, rounded upward | 0.000072 |
| Replayed absolute discrepancy | 0.0000441009 |

The signed bound is more than 309 times tighter than the Stage 7 envelope
on this fixture. The replayed discrepancy is about 62% of the new upper
bound. The Lean result certifies the analytic inequality for admitted
packet charts. The Python verifier checks the numerical enclosure for
this fixture.

Run `lake build`, `lake env lean checks/Stage7.lean`, and
`python -B experiments/verify_massive_wave_bound.py`.

## Interference, Dirac amplitudes, and directional sharpness

The interference theorem reconstructs each packet using the corrected
frequencies. It sums the complex mode amplitudes before taking the norm of
the difference. The certified phase remainders still add. On matched
reference events, Lean proves that the corrected-packet difference is
bounded by the old absolute sum of signed mode shifts. See
[the interference proof](../LeanLorentz/MatterPacketInterference.lean).

For the same three-mode packet, the exact rational enclosure gives an
upper bound below **0.000056**, compared with the previous certified
bound of **0.000072** and the replayed discrepancy of **0.0000441009**.
The verifier encloses the sine and cosine evaluations using Taylor
remainders and the two 20-digit bounds for π proved in Mathlib.

The [Dirac packet theorem](../LeanLorentz/DiracPacketAmplitude.lean) computes
each amplitude from the cubical Dirac readout and the actual centered
velocity. It constructs the second chart's data from the boosted reference
spinor, then pulls the actual centered spinor back into the original frame
before comparing a component. The reference velocity follows from the
free Dirac residual. For the fixture's time steps and momenta, the
certified amplitude error per unit sum of the two native position-component
norms is at most **0.000471** in the first chart and **0.000474** after
pulling the second chart back. The fixture specifies scalar amplitudes.
These coefficients give the Dirac amplitude budget for any compatible
spinor preparation at its momenta.

The [sharp directional bound](../LeanLorentz/FreeWaveDispersion.lean)
proves the exact sixth-moment range and bounds the eighth-order remainder.
At equal wave-number magnitude `q`, the native squared-frequency symbol
has directional spread at most `q⁶/60 + q⁸/560`. An axis and a face
diagonal realize the `q⁶/60` leading spread. The corresponding centered
bound is `(36/25)(q⁶/60 + q⁸/560)` when both phases lie in `[0,1]`
at the same positive time step. This is at least **3.99 times tighter**
than the earlier centered bound at the fixture's wavelengths.

All three estimates use the native C19 coefficients and centered phase
law. The packet results concern prepared free vacuum modes and specified
readout components. The directional certificate retains a nonzero
lattice fingerprint.

The [four-component replay](DiracPacketReplay.md) evaluates the derived
Dirac spinor on the same three-mode fixture in axial and face-diagonal
boosted frames, with a certified bound and an independent recurrence replay.
