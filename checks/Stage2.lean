import LeanLorentz
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for name in #[``LeanLorentz.vacuum_action_factor, ``LeanLorentz.vacuum_action_coefficient,
    ``LeanLorentz.vacuum_quadratic_limit,
    ``LeanLorentz.wedge_density_gram, ``LeanLorentz.vacuum_polarization_split,
    ``LeanLorentz.native_torus_basis_character, ``LeanLorentz.native_torus_basis_orthogonal,
    ``LeanLorentz.vacuum_modal_action, ``LeanLorentz.mode_stationary_iff,
    ``LeanLorentz.centered_phase_iff, ``LeanLorentz.real_phase_exists_iff,
    ``LeanLorentz.centered_energy_conserved, ``LeanLorentz.centered_energy_controls,
    ``LeanLorentz.maxwell_phase_is_chi_branch, ``LeanLorentz.dirac_frequency_is_transverse_branch,
    ``LeanLorentz.nonzero_polarization_witnesses] do
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun axiomName => !allowed.contains axiomName
    unless unexpected.isEmpty do
      throwError "{name} depends on unexpected axioms {unexpected}"
    logInfo m!"{name}: {axioms}"
