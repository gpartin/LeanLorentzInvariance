import LeanLorentz
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for name in #[``LeanLorentz.transport_cartesian, ``LeanLorentz.finite_spacing_direction_defect,
    ``LeanLorentz.c19_fourth_moment, ``LeanLorentz.c19_sixth_moment_axis_face,
    ``LeanLorentz.propagating_spatial_error, ``LeanLorentz.centered_frequency_error,
    ``LeanLorentz.centered_phase_rate_derivatives, ``LeanLorentz.approved_step_massive_rest_phase,
    ``LeanLorentz.aligned_rest_shell_obstruction, ``LeanLorentz.fixed_gap_speed_fix_cell] do
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun axiomName => !allowed.contains axiomName
    unless unexpected.isEmpty do
      throwError "{name} depends on unexpected axioms {unexpected}"
    logInfo m!"{name}: {axioms}"
