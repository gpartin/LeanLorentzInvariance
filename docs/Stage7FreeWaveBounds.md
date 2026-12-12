# LORENTZ-007 · Free-wave error bounds

## Scope and verification gates

This extends `V405-LORENTZ007-BOUNDED-VACUUM-CERTIFICATE-20261213`.
The open layer is the precision and domain of the existing free-wave
estimate. Start with the complete quadratic vacuum spectrum of the
same V3.7 action. Use its exact C19 symbol, positive principal phase
of the centered update, and the same continuum frame map and readouts.
Keep the in-band finite-spacing directional counterexample.

The cubes still evolve the native fields. The certificate addresses
prepared free wave modes and their comparison at corresponding
events. The Stage 6 clocks, interference ruler and reception records
retain their measured scope. The continuum comparison uses native
frequency and momentum labels in the proved band. A clock and ruler
calibration at fixed physical scales requires a separate argument.

The formal tests must cover the angular error for any equal-length
momenta in-band, both wave branches at their actual centered phases,
and the sum of the endpoint errors for admitted frame paths. The
frequency comparison is against the unmodified Lorentz reference.
Component-amplitude errors stay explicit.

## Equal-wavelength direction error

Let `q=|k|` be the Euclidean magnitude of a native wave vector. For
every admitted momentum, Lean bounds the exact C19 transport symbol
`D(k)` inside this interval.

```text
12 q² − q⁴ ≤ D(k) ≤ 12 q² − q⁴ + q⁶/15.
```

The second and fourth moments of the actual weighted bonds give the
two common terms. Each face or edge phase has square at most
`2 q²`. The signed sixth-order remainder of the cosine then gives
the length-dependent enclosure. Any two modes of the same branch
and wavelength have a squared semidiscrete frequency difference at
most `q⁶/15`, regardless of their directions. At a common timestep
the centered phase law gives the corresponding bound

```text
|ω_centered(k)² − ω_centered(k')²| ≤ (12/125) q⁶.
```

Both phase increments are in `[0,1]`. The existing exact in-band
counterexample continues to distinguish two equal-length directions
at finite spacing. See [the Lean dispersion bounds](../LeanLorentz/FreeWaveDispersion.lean)
and the [original counterexample](../LeanLorentz/Obstructions.lean).

## Sharper comparison across frames

The spatial part of the squared-frequency defect is nonpositive.
The principal centered phase contributes a nonnegative correction.
Keeping the signs and using the already derived cone and matter
gap gives these per-chart bounds. The band is the componentwise
momentum cube of radius `r≤1/2`, with principal phase in `[0,1]`.

| Branch | Uniform bound on one mode's frequency difference from its continuum reference |
| --- | --- |
| Light | `r³` for `dt≤1/4`. Each mode also satisfies the refined bound `q³/6`. |
| Matter | `max(9 r⁴, 13600 dt²)/38`. |

For finite packets, multiply each endpoint frequency bound by the
absolute observation time and that chart's sum of reference
amplitude norms. The two contributions add together with the two
sums of component-amplitude errors. The theorem uses the established
frame maps on both reference events and reference momenta. It
retains the centered native evolution in each chart.

At `r=0.15` and `dt=0.0025`, the previous generic per-mode phase-rate
bound was about 0.384. The new bounds are 0.003375 for light and
0.002237 for matter in native frequency units. These are analytic
upper bounds. Both use the same reference cone speed and the
matter gap remains 19. [Lean frame refinement](../LeanLorentz/FreeWavePhase.lean).

## Constructing the boosted chart

If the input momenta stay in the cube of radius `r`, an axial
reference boost of rapidity `η` puts every transformed mode inside
the cube of radius

```text
cosh(η) r + |sinh(η)| √(m²+36 r²)/√12,
```

where `m=0` for light and `m=19` for matter. This suffices for all
three native boost axes. When the bound fits within the output band,
Lean constructs the transformed chart using the positive continuum
energy on the same mass shell and the independently determined
centered phase on each transformed mode.

The formal nonzero example works for every finite free light packet
with input radius at most `1/8`. A boost of rapidity `log 2` fits
within output radius `1/2` at `dt=1/40`, with reference speed
`tanh(log 2)=3/5` of the limiting wave speed. The massive rest-boost
condition in Stage 7 uses the matter gap and applies separately.
[Lean boost construction](../LeanLorentz/FreeBoostBand.lean).

## Verification

Run `lake build`, then `lake env lean checks/Stage7.lean` and
`python -B experiments/verify_stage7.py`. The Stage 7 check audits
the new theorems and the original upper and lower witnesses. The
Python verifier rechecks the dependency pins, finite-spacing
counterexamples and saved apparatus records. An independent
fixed-seed check also summed the 18 original face and edge terms
directly and checked the inequalities on 1,200 generated cases.
