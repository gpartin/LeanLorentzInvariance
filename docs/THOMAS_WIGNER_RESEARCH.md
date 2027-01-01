# Thomas–Wigner extension: proof gates and provider review

Status: owner draft PR #21 on the signed research branch. The finite
free-spinor factorization and its derived rotation angle compile in the
guarded Lean 4.37 owner build against the prior public base. Native packet
precession and a fixed-physical-scale limit are not proved. No LeanPool
submission has been made for this extension.

## Target

Starting from the pinned C19Core V3.7 action and its action-derived Dirac
readout, prove the finite rotation caused by successive perpendicular boosts.
The result must supply the output boost, a rotation angle derived from the
boost coefficients, and the matching four-component spinor action. The
finite-lattice comparison is a separate quantitative theorem, subject to the
existing fixed-scale boost obstruction.

## Derivation stages

1. **Action and provider map — passed.** Pin the C19Core/Dirac action
   bridge, identify the inherited free spinor boosts and prior half-generator
   theorem, and distinguish Physlib/TauCeti comparison results.
2. **Crossed generators — passed.** Reuse the three cyclic commutators and
   expose their half factors without claiming them as new.
3. **Finite composition — passed.** Compute the two-axis order defect and
   exact scalar, two odd, and plane coefficients.
4. **Rotation and resultant — passed locally.** Extract the unit rotor and
   mass-shell remainder, derive the angle from those coefficients, and prove
   the inherited cubical rotation factorization.
5. **Native readout — open.** Compare two finite native packet transformations
   to the free-spinor formula with an explicit error at a fixed measured
   scale. Check the pre-existing fixed-scale obstruction before proposing a
   convergence claim.
6. **Publication gate — open.** Rebuild against current owner main under
   hosted CI, complete LeanPool source review and strict precheck using its
   shared lease, and publish only the claim actually proved.

## Existing provider statements

* `LeanDirac.cubical_boost_commutator_01`, `_12`, `_20`: generator
  commutators equal the respective spin rotation generators. Reused for the
  three half-commutator certificates. The November DIRAC-028 historical proof
  already covered the local half factor; it is not claimed as new here.
* `LeanDirac.standardCubicalFiniteBoost`: exact finite axial spinor map.
* `LeanDirac.covariantObservableApplyLorentzWord`: composition/inverse for
  inherited finite transformations, without a Wigner factorization.
* `LeanLorentz.canonical_action_eq_dirac`: equality of the full declared
  actions before the selected free-sector restriction.
* `LeanLorentz.dirac_frame_packet_bound_at_events` and nearby packet
  readouts: candidate finite-band comparison; exact hypotheses to audit.
* Mathlib's `CliffordAlgebra.SpinGroup` is Euclidean algebraic infrastructure;
  no direct Thomas–Wigner theorem found in the pinned source tree.
* TauCeti's `minkowskiForm` is a compatible spacetime-form candidate, while
  its `sphereBoost` is a conformal sphere action and cannot simply be
  substituted for the derived C19 spinor boost.
* Official LeanPool indexed main at `e17b20495593b6877267a3fdd9856c17959b4e30`
  contains our existing Dirac and free-wave Lorentz modules. David
  Turturean's `VacuumBellSeparation/FreeField/LorentzDecomposition.lean`
  supplies an independent general Lorentz decomposition; it has not been
  compiled against this consumer or shown to yield the C19 spinor angle.
  Searches for explicit Thomas precession or noncollinear-boost theorems
  returned no direct target. Indexed search is not exhaustive.

## New compiled result and claim boundary

`LeanLorentz/ThomasWigner.lean` proves the exact finite order defect and
four-term product of two perpendicular inherited boosts. Its even factor has
positive norm, its normalized rotor preserves spinor density, and the odd
remainder satisfies the unit mass-shell identity. The theorem
`finite_wigner_inherited_turn_factorization` identifies that rotor with the
existing cubical continuous-turn operator at an angle computed from the
boost product. No target angle appears as a premise. The sign reflects the
chosen order and orientation of the two boosts.

The complete owner build passes under the Workspace guarded shared Lean
4.37 environment. `#print axioms` for the factorization and mass-shell
theorems reports only Lean's standard `propext`, `Classical.choice`, and
`Quot.sound`. No `sorry` or new axiom occurs in this module. The owner's
hosted checks and LeanPool's strict current-base precheck remain to be run.

This is a free-sector four-component spinor theorem obtained using the
C19/Dirac action bridge. It does not prove motion or Thomas precession of a
localized live electron, nor exact Lorentz invariance at finite spacing.
The prior Lorentz project establishes a fixed-scale obstruction; a packet
error or continuum comparison for this two-boost composition remains open.

## Red-team requirements

The infinitesimal commutator alone cannot pass. An output angle chosen by
definition cannot pass. The current factorization clears those algebraic
gates. A spinor identity cannot be claimed as observed particle precession.
The native lattice is not exactly boost invariant, and the pinned Lorentz
proof has fixed-physical-scale obstructions. The first missing layer is a
controlled map from the native wave/clock/ruler readout through two boosts
to the free spinor composition with a quantitative error at one physical
scale. A live localized source would be a further layer.

The shared LeanPool review lock denied access to the configured checkout;
port and strict precheck remain pending. The owner branch uses the guarded
C19Workspace Lean 4.37 environment and avoids a second Mathlib cache.

## Top-down red-team decision

* **Pass:** The finite crossed-boost result is stronger than the historical
  generator commutator. The rotation coefficients and angle are computed from
  the inherited boost product. The remainder satisfies a proved mass-shell
  identity, and the named rotation agrees with the inherited turn operator.
* **Open, high:** There is no theorem that a native packet under a pair of
  independently measured boosts has the same rotation with controlled error.
  Existing packet bounds require matching end charts and do not establish a
  localized live intermediate history. A physical Thomas-precession claim
  would exceed this proof.
* **Open, high:** The current public Lorentz main added Physlib and TauCeti
  dependencies. The guarded Workspace registry has not approved that manifest,
  so a pre-merge local build against current main is unavailable. The owner
  draft PR's hosted build is the next exact-current-base test.
* **Open for LeanPool:** The indexed public search found related provider
  results, but did not replace a lease-protected full checkout review. A
  strict current-main LeanPool precheck and project-card impact audit remain.
