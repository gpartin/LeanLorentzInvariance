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
lake env lean checks/Stage2.lean
lake env lean checks/Stage3.lean
lake env lean checks/Stage4.lean
lake env lean checks/Stage5.lean
lake env lean checks/Stage6.lean
python experiments/verify_stage6.py
lake env lean checks/Stage7.lean
lake env lean checks/Aperture.lean
python experiments/verify_stage7.py
```

## Stage 1

The starting action has the flat sixth power χ density well, the directed
C19 area energy, the full χ spring and unit kinetic weight for both fields.
The theorem identifies this action with the C19Core compatibility and
LeanDiracDerivation actions on arbitrary finite states and velocities,
before linearization. Its arbitrary middle layer variation gives the two
reciprocal centered equations in weak form against all complex site fields.
See [the stage theorem](LeanLorentz/CanonicalAction.lean) and
[the review](docs/Stage1.md).

## Stage 2

The full quadratic vacuum action separates into a nonpropagating massive
Ψ component, two propagating massive Ψ components, and three gapless χ
components. The finite Fourier basis and centered time law are checked
independently of the preferred light and matter preparations. The light
witness has the same dispersion as the pinned LeanMaxwellDerivation
launch. The transverse matter modes have the same coefficient as the pinned
free Dirac sector. See [the spectrum and review](docs/Stage2.md).

## Stage 3

The spatial and temporal errors of the propagating branches are bounded
separately. Equal-magnitude waves can distinguish directions at finite
spacing. The aligned Ψ mode also gives an obstruction to ordinary Lorentz
boosts on the entire raw vacuum spectrum. See [the diagnostics and their
scope](docs/Stage3.md).

## Stage 4

The packet comparison evolves finite vacuum superpositions on the centered
grid and bounds the difference between reconstructed native readouts in
rotated or boosted charts. It uses the LeanMaxwellDerivation launch and
the free Dirac readout with native mass 19. Both charts must keep the wave
momenta and timestep in the tested band. See [the first milestone and its
boundaries](docs/Stage4.md).

## Stage 5

The full V3.7 interaction can generate a vacuum-aligned Ψ component from
transverse light and matter inputs. Lean derives the leading term from the
action. Live controls distinguish this response from a forced launch,
ordinary rotation of the local comparison direction, and an isolated
wave. See [the interaction result](docs/Stage5.md).

## Stage 6

Two live matter receivers time a reflected light packet using wave phase
clocks and a fixed interference ruler. Three reflector positions allow a
held-out timing prediction. The selected finite configurations give
consistent round-trip speeds at rest, with motion reversal, and on the
axis and diagonal. Separate signal records check clock rates and Doppler
shifts. Lean checks the ranging and phase identities. See
[the measurements and scope](docs/Stage6.md).

## Stage 7

The cumulative certificate gives a uniform free-wave bound across
admitted rotations and boosts. Exact in-band directional and
centered-phase boost obstructions delimit the result. The final audit
traces the action, proof and live measurements back through all seven
stages. See [the certificate and top-down audit](docs/Stage7.md).

## Finite observation windows

[Aperture](LeanLorentz/Aperture.lean) extends the two-chart certificate to signed sums at matched observation events. The two observers may have different windows. The bound adds a term for the absolute difference in observation weights and a term for each omitted spectral tail, controlled by its sum of absolute amplitudes. The tails need no pairing across frames.

For a fixed finite number of observation bins the difference tends to zero if their weights approach the same values, the matched packet errors and omitted tails vanish and the comparison signal is bounded. This does not force the chart error to vanish for a fixed boost. The existing obstructions still apply. The observation weights are specified, with no claim of a native material detector.
