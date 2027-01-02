# Lean Lorentz Invariance

[Explore the research](https://emergentphysicslab.com/research/lorentz-invariance) · [Support the lab monthly](https://emergentphysicslab.com/sponsor)

This Lean development asks which waves and measurements derived from the
V3.7 cubic lattice action obey Lorentz transformations, in what regime,
and with what finite lattice errors.

The first milestone consists of the canonical action, the complete vacuum
spectrum, finite lattice symmetry diagnostics, and a bounded comparison of
free light and massive matter packets across inertial frames. The matter
reference is the derived free electron sector. Interaction closure and
native moving clocks are later tests.

## Research paper

G. D. Partin, *Quantitative Lorentz Bounds for Free Waves on a Reciprocal C19 Cubic Lattice* (2026), version 1.0. [PDF](paper/c19_lorentz_bounds.pdf) | [Zenodo DOI: 10.5281/zenodo.25642121](https://doi.org/10.5281/zenodo.25642121) | [Source, scope, and paper license](paper/README.md).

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

## Local material pickup

[MaterialPickup](LeanLorentz/MaterialPickup.lean) connects the aligned
force calculation to the shared C19Core position update. Start with
transverse material amplitude and an earlier chi reference along axis
three. At the middle layer let u be the material amplitude and v the
transverse chi perturbation. The observable pairs the next local Psi with
the earlier local chi using the real part of their Hermitian product.

For parallel transverse preparations the exact reading is twice the squared
step times v times the weighted outward difference of u. Orthogonal
transverse preparations give zero in the same readout. No aligned Psi is
seeded on either input layer. Both fields advance by the full action.

On a periodic lattice of side three, a single unit material sample at
the center gives a contrast of 48 times the squared step times the
local perturbation. With absolute error at most ε in either reading,
the possible readings are disjoint exactly when the absolute contrast
exceeds 2ε. At equality they can coincide.

This tests local excitation and distinguishability at one update. It
does not isolate a propagating eigenmode, construct a moving instrument,
or establish whether observers can detect the boost obstruction.
After building, run `lake env lean checks/MaterialPickup.lean` to audit
the new module.

### Independent Lorentz group reference

`LeanLorentz.PhyslibBridge` identifies the derived native continuum chart boost with the
independently defined `LorentzGroup.boostAxis` in Physlib at commit
`1086452ebb02c5a1390630040c8ccf2f857d510e` (Lean 4.37.0). The native cubical axes
correspond to z, y and x; the z rapidity uses the opposite sign convention. The theorem
`native_observed_shell_physlib` concerns the reference energy/momentum readout, while
`native_packet_physlib_phase_bound` preserves the explicit finite-spacing and finite-clock
error. `native_nonzero_physlib_matter_boost` uses a genuine prepared rest/moving pair.
The native action is unchanged; this does not assert exact covariance at finite lattice scale.

### Independent Tau Ceti Lorentzian Spin comparison

`LeanLorentz/TauCetiBridge.lean` identifies the existing native reference
boosts along the three cubical axes with the actual real Spin(3,1) vector
representation in Tau Ceti, pinned at `8da081f38942c3b2b4930ac863f772106d6ef9d8`.
The diagonal SL(2,C) lift uses the signed half-rapidity, and its action is
proved using the imported Hermitian congruence identity. The prepared positive-
frequency wave shell and nonzero rest-to-axial witness retain native preparation;
the original finite-grid phase error bound is explicit. This is not exact
finite-spacing covariance or empirical validation. The independent Physlib
comparison remains available unchanged.

### Accepted finite Thomas–Wigner spinor comparison

[LeanPool cleanup #1825](https://github.com/LeanPool/lean-pool/pull/1825) also accepted the
[finite native spinor factorization](https://github.com/LeanPool/lean-pool/blob/174604ded865ba82bccac6dccf348b375d045255/LeanPool/C19FreeWaveLorentz/ThomasWigner.lean).
For two perpendicular inherited finite spinor boosts, the exact spinor
product factors into the computed resultant boost and an oriented rotor.
The resultant has the stated unit mass shell, the signed finite Wigner-angle
ratio is determined by the inherited plane/scalar coefficients, and the
computed rotor equals the existing continuous cubical turn at that angle.
The inherited turn and resultant boost reproduce the original finite
perpendicular product. This concerns the stated reference spinor maps;
it does not establish exact finite-spacing lattice covariance, a physically
measured rotation, or journal peer review. Existing supporting owner lemmas
remain available; they are not separately featured as new LeanPool results.
