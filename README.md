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
python experiments/verify_stage7.py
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

## Stage 2

The full quadratic vacuum action separates into a nonpropagating massive
Ψ component, two propagating massive Ψ components, and three gapless χ
components. The finite Fourier basis and centered time law are checked
independently of the preferred light and matter preparations. The light
witness has the same dispersion as the pinned C19FieldSectors Maxwell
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
rotated or boosted charts. It uses the C19FieldSectors Maxwell launch and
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

The [refined free-wave certificate](docs/Stage7FreeWaveBounds.md) gives
a uniform directional error, sharper phase bounds for light and matter,
and a constructive momentum band for whole-packet boosts.
The [signed massive-wave certificate](docs/MassiveWaveCertificate.md)
bounds the same-action matter phase comparison with the leading
frequency shifts kept together across the two frames. Its refinements
preserve interference, derive the centered Dirac amplitude budget,
and sharpen the finite-spacing directional estimate.

## License

The original standalone work is licensed under [MIT](LICENSE).
Adapted review contributions from LeanPool PR #1325 retain their
[Apache 2.0 terms](LICENSES/Apache-2.0.txt) and are attributed in the
affected files.
