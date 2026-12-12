# Lean Lorentz Invariance

This Lean development asks which waves and measurements derived from the
V3.7 cubic lattice action obey Lorentz transformations, in what regime,
and with what finite lattice errors.

The first milestone consists of the canonical action, the complete vacuum
spectrum, finite lattice symmetry diagnostics, and a bounded comparison of
free light and massive matter packets across inertial frames. The matter
reference is the derived free electron sector. Interaction closure and
native moving clocks are later tests.

## Reproduce

```sh
lake exe cache get
lake build
lake env lean checks/Stage1.lean
```

## Stage 1

The starting action has the flat sixth power χ density well, the directed
C19 area energy, the full χ spring and unit kinetic weight for both fields.
The theorem identifies this action with the pinned C19FieldSectors and
LeanDiracDerivation actions on arbitrary finite states and velocities,
before linearization. Its arbitrary middle layer variation gives the two
reciprocal centered equations in weak form against all complex site fields.
See [the stage theorem](LeanLorentz/CanonicalAction.lean) and
[the review](docs/Stage1.md).
