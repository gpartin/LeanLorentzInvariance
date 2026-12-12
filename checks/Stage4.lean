import LeanLorentz
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for name in #[``LeanLorentz.native_packet_history_step,
    ``LeanLorentz.packet_chart_synchronous_update, ``LeanLorentz.propagating_packet_bound,
    ``LeanLorentz.native_boost_preserves_interval_pair, ``LeanLorentz.boosted_packet_phase_bound,
    ``LeanLorentz.boosted_packet_readout_bound, ``LeanLorentz.rotated_packet_readout_bound,
    ``LeanLorentz.maxwell_null_polarization_equations,
    ``LeanLorentz.maxwell_pair_boost, ``LeanLorentz.maxwell_transverse_after_boost,
    ``LeanLorentz.electric_readout_error, ``LeanLorentz.magnetic_readout_error,
    ``LeanLorentz.maxwell_field_component_bridge,
    ``LeanLorentz.centered_wave_slope_error, ``LeanLorentz.dirac_readout_velocity_bound,
    ``LeanLorentz.boosted_dirac_reference_preparation, ``LeanLorentz.dirac_reference_velocity,
    ``LeanLorentz.dirac_centered_component_error, ``LeanLorentz.pinned_dirac_rest_has_density_and_zero_current,
    ``LeanEinstein.Stage2.CorkscrewMaxwell.vacuum_maxwell,
    ``LeanDirac.lorentz_spin_half_from_native_action,
    ``LeanDirac.covariant_observable_generated_lorentz_transformations] do
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun axiomName => !allowed.contains axiomName
    unless unexpected.isEmpty do
      throwError "{name} depends on unexpected axioms {unexpected}"
    logInfo m!"{name}: {axioms}"
