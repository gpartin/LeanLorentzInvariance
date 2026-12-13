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
