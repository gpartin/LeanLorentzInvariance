# LORENTZ-001 · Canonical action

## Design preflight

The finish line is a machine checked bridge from the full v40.5 / V3.7
action to both native centered equations. The action must include every
onsite term and both directed bond sums. The proof must vary both complex
fields on arbitrary lattice states. The accepted proof route reuses the
upstream variational theorem after establishing equality of the complete
actions. A vacuum restriction, held field, imposed acceleration, or
continuum equation cannot establish this gate.

## Provenance

The v40.5 specification selects χ₀ = 19, B = 1 and κ = 19. In the two
public proofs the exterior product is stored as the three ordered
minors (01, 02, 12). They represent the cross product (12, −02, 01),
with the same norm. The lattice includes six directed face neighbors of
weight two and twelve directed edge neighbors of weight one.

- Paper 45 v40.5 source SHA256 `57b5efb0c7a2121d3c7c0f8bdf1db5f8d5d82b0e47b166c90dded42c4a61cb33`
- Framework lock SHA256 `aa0c54a4adb7a4cc34732a7f4ed6f0c84dc24c1792cdfc629b66cb1da963bc76`
- [Pinned C19FieldSectors V3.7 source](https://github.com/gpartin/C19FieldSectors/blob/04d1a57326b30c368095cc8e95f18757ae48890e/LeanEinstein/V37Substrate.lean)
- [Pinned C19FieldSectors centered variation](https://github.com/gpartin/C19FieldSectors/blob/04d1a57326b30c368095cc8e95f18757ae48890e/LeanEinstein/Stage1/Equations.lean)
- [Pinned LeanDiracDerivation action](https://github.com/gpartin/LeanDiracDerivation/blob/b9a928a71746a23a154c91f3211110e12fe18a22/LeanDirac/SubstrateAction.lean)

The historical LeanEinstein branch and commit recorded in the framework
lock no longer resolve on GitHub. The reviewed build uses the two
immutable repository pins above. The local framework specification and
lock match the recorded hashes. The [Stage 1 module](../LeanLorentz/CanonicalAction.lean)
uses the pinned C19FieldSectors action directly and proves its equality
with the separately pinned LeanDiracDerivation action.

## Review checks

The two action equality statements quantify over the full state and velocity
on any finite reciprocal C19 lattice. The middle variation treats previous
and next layers as independent inputs. The stationarity equivalence uses
arbitrary independent Ψ and χ tests and a nonzero time step. This provides
the finite weak equations. The incident potential theorem independently
shows the two orientations contribute both reciprocal bond endpoints.

The review checked the following failure cases.

| Failure to rule out | Evidence |
| --- | --- |
| Equality only on a prepared sector | Both action bridges quantify over the original complex fields and velocities at every site. |
| Cartesian and exterior conventions disagree | `area_bond_cross_density` proves equality for two independent complex bond endpoints. |
| The χ spring or an incoming term disappears | The pinned action and its arbitrary-direction derivative include the spring. The `incident_expansion` theorem resolves both directed orientations. |
| Stationarity varies only a selected test field | `canonical_middle_variation` allows an arbitrary joint direction. The equivalence quantifies over every independent complex Ψ and χ test. |
| A theorem assumes either update | The equivalence starts from the derivative of two adjacent native actions, with independent input layers. |

The standalone audit checks the complete imported axiom closure of these
statements. The allowed foundations are propositional extensionality,
classical choice and quotient soundness.

This stage establishes no vacuum spectrum or Lorentz symmetry.
