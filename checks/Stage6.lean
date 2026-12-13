import LeanLorentz.MovingClock
import LeanLorentz.RotationReadout
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for name in #[``LeanLorentz.beat_ridge_phase, ``LeanLorentz.beat_reference_velocity,
    ``LeanLorentz.reference_group_clock_rate, ``LeanLorentz.flat_carrier_envelope,
    ``LeanLorentz.fringe_range_holdout_residual, ``LeanLorentz.opposite_doppler_factors,
    ``LeanLorentz.director_clock_no_transverse_emission,
    ``LeanLorentz.director_clock_no_aligned_matter,
    ``LeanLorentz.opposite_native_centered_phase,
    ``LeanLorentz.counterpropagating_fringe_intensity,
    ``LeanLorentz.clock_fringe_motion_correction,
    ``LeanLorentz.aligned_material_receiver_residual,
    ``LeanLorentz.clock_normalized_axis_face_rotation] do
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun axiomName => !allowed.contains axiomName
    unless unexpected.isEmpty do
      throwError "{name} depends on unexpected axioms {unexpected}"
    logInfo m!"{name}: {axioms}"
