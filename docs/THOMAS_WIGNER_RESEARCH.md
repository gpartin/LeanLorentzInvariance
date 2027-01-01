# Thomas–Wigner extension: proof gates and provider review

Status: local research branch. The finite free-spinor factorization and its
derived rotation angle compile in the guarded Lean 4.37 owner build. Native
packet precession and a fixed-physical-scale limit are not proved. No public
owner or LeanPool submission has been made for this extension.

## Target

Starting from the pinned C19Core V3.7 action and its action-derived Dirac
readout, prove the finite rotation caused by successive perpendicular boosts.
The result must supply the output boost, a rotation angle derived from the
boost coefficients, and the matching four-component spinor action. The
finite-lattice comparison is a separate quantitative theorem, subject to the
existing fixed-scale boost obstruction.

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
