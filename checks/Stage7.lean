import LeanLorentz.Certificate
import LeanLorentz.FreeWavePhase
import LeanLorentz.MassiveWaveCertificate
import LeanLorentz.MatterPacketInterference
import LeanLorentz.DiracPacketAmplitude
import LeanLorentz.DiracPacketFrame
import LeanLorentz.DiracPacketWindow
import LeanLorentz.FixedBoostRefinement
import LeanLorentz.FreeBoostBand
import LeanLorentz.Obstructions
import LeanLorentz.MovingClock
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

example : freeFrequencyEnvelope .light (1/400) (3/20) = 27/8000 := by
  norm_num [freeFrequencyEnvelope]

example : freeFrequencyEnvelope .matter (1/400) (3/20) = 17/7600 := by
  norm_num [freeFrequencyEnvelope, max_def]

example {I : Type*} (a : PacketChart I .light) (axis : Fin 3)
    (h : a.radius ≤ 1/8) :
    ∃ b : PacketChart I .light, b.radius = 1/2 ∧ b.dt = 1/40 ∧
      ∀ i, observedMomentum .light (b.k i) =
        nativeContinuumBoost axis (Real.log 2) (observedMomentum .light (a.k i)) :=
  log_two_light_packet_boost a axis h

example : Real.tanh (Real.log 2) = 3/5 := log_two_reference_speed

-- The algebraic slope identity extends to zero step.
example (angle : ℝ) : centeredWaveSlope 0 angle = 0 := by
  simp [centered_wave_slope_eq]

open Lean in
run_cmd do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for name in #[``canonical_action_eq, ``canonical_action_eq_dirac, ``lorentz_stage1,
    ``vacuum_modal_action, ``chart_packet_comparison, ``centered_wave_slope_eq,
    ``centered_energy_controls, ``packet_chart_synchronous_update, ``packetChartOnBand,
    ``uniform_frequency_bound_tendsto_zero, ``packet_chart_frequency_budget,
    ``axial_rest_boost_band_iff, ``nonzero_boosted_matter_charts,
    ``frame_path_preserves_interval, ``free_packet_frame_certificate,
    ``transport_quartic_bounds, ``transport_equal_wavelength_bound,
    ``centered_equal_wavelength_bound, ``centered_chart_squared_bounds,
    ``light_chart_frequency_cubic, ``matter_chart_frequency_envelope,
    ``free_wave_frame_refinement, ``matter_chart_frequency_correction,
    ``massive_wave_frame_refinement, ``massive_wave_interference_bound,
    ``corrected_matter_interference_le_mode_sum, ``centered_dirac_chart_amplitude_bound,
    ``dirac_axial_packet_interference_bound, ``positive_dirac_chart_residual,
    ``dirac_frame_packet_bound, ``face_diagonal_frame_direction,
    ``centered_dirac_amplitude_from_force,
    ``dirac_joint_packet_bound,
    ``dirac_packet_window_bound,
    ``fixed_calibrated_cell_cannot_shrink,
    ``centered_native_frequency_tendsto,
    ``fixed_boost_rest_dispersion_floor,
    ``c19_sixth_moment_sharp_bounds,
    ``c19_axis_face_direction_gap, ``centered_equal_wavelength_sharp,
    ``boosted_wave_momentum_radius,
    ``boosted_wave_momentum_matches_shell, ``construct_axially_boosted_free_chart,
    ``log_two_light_packet_boost, ``log_two_reference_speed,
    ``in_band_direction_obstruction, ``centered_aligned_rest_obstruction,
    ``aligned_centered_interaction, ``director_clock_no_transverse_emission,
    ``fringe_range_holdout_residual, ``opposite_doppler_factors] do
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun axiomName => !allowed.contains axiomName
    unless unexpected.isEmpty do
      throwError "{name} depends on unexpected axioms {unexpected}"
    logInfo m!"{name}: {axioms}"
