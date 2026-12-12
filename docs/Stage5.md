# LORENTZ-005 · Native interactions and aligned mode access

## Design preflight

The finish line is a checkable answer to whether the transverse matter and
light preparations form a closed interacting sector under V3.7. The
positive route requires a derived invariant or a qualified leakage bound.
A nonzero normal force on admitted initial data is a counterexample to
exact closure. Trace it to the action and check a freely evolving history.

Measure the vacuum-aligned Ψ component and the local overlap of Ψ and χ
separately. The first reference is fixed by the initial vacuum. The second
uses the two local native fields. Compare the full history with single-field
and orthogonal polarization controls, using nonconstant light and matter
profiles with independently derived native phase increments.
A held χ field, a forced normal component, an evolution projection, or
a preferred frame claim based on a medium cannot satisfy the gate.

The earlier zoom and sign study tested weak quadratic χ backreaction.
C03b tested native clock readings on a live relaxation history. This test
addresses interaction access to an aligned Ψ direction during a joint
vacuum light and matter preparation.

## Result

The transverse free sector fails exact closure under the full V3.7
evolution. For vacuum χ direction e₃, real transverse Ψ amplitude u along
e₁, and a χ tilt v along e₁, the aligned force is

```text
acceleration of Ψ along e₃ at site i = 2 v(i) D(u)(i) / χ₀
D(u)(i) = sum_neighbors weight * (u(i) - u(neighbor))
```

Lean derives this from the full action variation. The onsite terms, χ
spring, and radial well contribute zero to this particular Ψ test. The
directed area bonds give the term above, including the factor from both
orientations. A localized real test proves a nonzero component anywhere
both light tilt and matter curvature are nonzero. It also proves zero
aligned force at the tested orthogonal preparation. The leading source
is bilinear. It can be small for weak waves or long wavelengths, so
this proof does not give a lower bound for all readouts or time windows.

## Live checks

The experiment uses exact axial plane fronts of the complex V3.7
equations. The directed weight is 6 for each axial sign, so the spring
and area operators reduce without changing either field equation. An
independent full C19 calculation checks this reduction on complex data.
Initial time layers use the exact centered linear phase increments.
Both fields then evolve freely.

| Check | Result |
| --- | --- |
| Matter wavelength 32 and light wavelength 64, parallel polarization | Initial normal acceleration RMS 0.0002427. The formula agrees to less than 6×10⁻¹⁹ RMS. |
| Halve either input amplitude | Initial cross force halves. |
| Halve timestep | Peak aligned Ψ amplitude changes by about 0.087%. |
| Remove either input or rotate the χ polarization to the orthogonal control | The measured aligned Ψ amplitude stays zero. |
| Prepare zero local χ–Ψ overlap on both initial layers | Overlap reappears at the next step. It is about 4.89×10⁻⁷ RMS at dt = 1/512, with the expected factor of four when doubling the step. |
| Match the incoming free references under axial rapidities 0 and ±0.02 | All three freely evolved runs produce a nonzero central aligned response. |

The matched-frame controls use the continuum free momentum transforms,
the native position recovered from the axial spinor boost, and the same
transverse Maxwell potential amplitude. Each chart uses its own native
dispersion upon launch. The central site remains out of the periodic
seam's domain of dependence. This compares preparations and the access
to the mode. Treating the aligned amplitude as a Lorentz scalar would
require an independent transformation law for that output.

## Red team and scope

- The first force follows from the live action and the canonical
  stationarity equivalence. It is neither a prescribed aligned launch
  nor the result of holding χ fixed after launch.
- The local overlap repair separates a tilted coordinate from a
  failure of local transversality. Its initial compensation is confined
  to the initial layers. The same interaction proceeds unprojected.
- The single-field controls identify an interaction and the orthogonal
  control identifies its polarization dependence. The counterexample
  excludes exact closure on all prepared free inputs while allowing
  narrower invariant preparations and weak finite-time approximations.
- The conclusion is access to an aligned native response. A moving
  instrument that can measure a preferred frame is a separate gate.

Run the Lean audit with `lake env lean checks/Stage5.lean`. Run the
numerical regression with Python and NumPy using
`python experiments/aligned_interaction.py`. See
[the receipt](../experiments/aligned_interaction.json).
