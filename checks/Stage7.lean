import LeanLorentz.Certificate
import LeanLorentz.Obstructions
import LeanLorentz.MovingClock
import LeanLorentz.PhyslibBridge
import LeanLorentz.TauCetiBridge
import Lean.Util.CollectAxioms

open LeanLorentz LeanEinstein.V37Substrate

-- A strict difference in the same momentum cube as the packet certificate.
example : LeanDirac.c19TransportSymbol (axialMomentum (1/4)) <
    LeanDirac.c19TransportSymbol (obliqueMomentum (1/12)) := by
  have h := (in_band_direction_obstruction (1/12) (by norm_num) (by norm_num)).2.2
  change LeanDirac.c19TransportSymbol (axialMomentum (3*(1/12))) <
    LeanDirac.c19TransportSymbol (obliqueMomentum (1/12)) at h
  rwa [show (3*(1/12) : ℝ) = 1/4 by norm_num] at h

-- Even a principal centered-phase comparison cannot assign a raw rest
-- frequency to a timelike aligned mode at this nonzero momentum.
example : ¬ ∃ rest ∈ Set.Icc 0 Real.pi,
    (2*(1-Real.cos rest) = (1/19 : ℝ)^2*chi0^2 ∨ 2*(1-Real.cos rest) = 0) ∧
    (rest/(1/19))^2 = ((Real.pi/3)/(1/19))^2 -
      12 * momentumNormSq (axialMomentum (1/4)) := by
  have hmomentum : momentumNormSq (axialMomentum (1/4)) = 1/16 := by
    norm_num [momentumNormSq, axialMomentum, Matrix.head_cons, Matrix.tail_cons]
  apply centered_aligned_rest_obstruction
  · exact ⟨by positivity, by linarith [Real.pi_pos]⟩
  · norm_num [Real.cos_pi_div_three, chi0]
  · rw [hmomentum]
    norm_num
  · rw [hmomentum]
    nlinarith [Real.pi_gt_three, sq_nonneg (Real.pi - 3)]

open Lean in
run_cmd do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for name in #[``canonical_action_eq, ``lorentz_stage1, ``vacuum_modal_action,
    ``centered_energy_controls, ``packet_chart_synchronous_update, ``packetChartOnBand,
    ``uniform_frequency_bound_tendsto_zero, ``packet_chart_frequency_budget,
    ``axial_rest_boost_band_iff, ``nonzero_boosted_matter_charts,
    ``frame_path_preserves_interval, ``free_packet_frame_certificate,
    ``in_band_direction_obstruction, ``centered_aligned_rest_obstruction,
    ``aligned_centered_interaction, ``director_clock_no_transverse_emission,
    ``fringe_range_holdout_residual, ``opposite_doppler_factors,
    ``native_continuum_boost_eq_physlib, ``native_observed_shell_physlib,
    ``native_packet_physlib_phase_bound, ``native_nonzero_physlib_matter_boost] do
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun axiomName => !allowed.contains axiomName
    unless unexpected.isEmpty do
      throwError "{name} depends on unexpected axioms {unexpected}"
    logInfo m!"{name}: {axioms}"

#print axioms native_continuum_boost_eq_physlib
#print axioms native_observed_shell_physlib
#print axioms native_packet_physlib_phase_bound
#print axioms native_nonzero_physlib_matter_boost

#print axioms LeanLorentz.TauCetiBridge.spin_action_eq_axial
#print axioms LeanLorentz.TauCetiBridge.native_continuum_boost_eq_tauCeti
#print axioms LeanLorentz.TauCetiBridge.native_observed_shell_tauCeti
#print axioms LeanLorentz.TauCetiBridge.native_packet_tauCeti_phase_bound
#print axioms LeanLorentz.TauCetiBridge.native_nonzero_tauCeti_matter_boost

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let idx := env.header.moduleNames.idxOf `LeanLorentz.TauCetiBridge
  if idx >= env.header.moduleNames.size then throwError "Missing independent Lorentz module"
  let names := env.header.moduleData[idx]!.constNames
  if names.isEmpty then throwError "Empty independent Lorentz module"
  for name in names do
    let some info := env.find? name | throwError "Missing declaration {name}"
    if let .axiomInfo _ := info then throwError "Declared axiom {name}"
    for ax in ← Lean.collectAxioms name do
      unless [``propext, ``Classical.choice, ``Quot.sound].contains ax do
        throwError "Forbidden dependency {ax} in {name}"
  logInfo m!"TauCeti Lorentz bridge audited {names.size} declarations"
