/-
Copyright (c) 2026 G. D. Partin and Lean Pool contributors.
Adapted from Lean Pool under Apache 2.0. See LICENSE-LeanPool and REVIEWED-SOURCES.md.
-/
import LeanLorentz.PacketFrames
import LeanLorentz.PacketReadout

namespace LeanLorentz
noncomputable section
open BigOperators

theorem chart_frequency_error {I : Type*} {branch : PropagatingBranch}
    (chart : PacketChart I branch) (i : I) :
    |chart.theta i / chart.dt - Real.sqrt (branchContinuumSq branch (chart.k i))| ≤
      branchFreqBound chart.dt (chart.theta i) chart.radius :=
  branch_frequency_error branch (chart.k i) chart.dt (chart.theta i) chart.radius
    chart.dtPositive (chart.lowPhase i).1 (chart.lowPhase i).2 chart.radiusNonnegative
    (chart.band i) chart.radiusSmall (chart.phaseLaw i)

/-- Compare two chart packets using any per-mode frequency bounds when their reference
phase pairings agree. The two native amplitude discrepancies are kept separate. -/
theorem chart_packet_comparison {I : Type*} [Fintype I] {branch : PropagatingBranch}
    (a b : PacketChart I branch) (nativeA nativeB reference : I → ℂ)
    (t t' : ℝ) (x x' : Fin 3 → ℝ) (errorA errorB : I → ℝ)
    (herrorA : ∀ i,
      |a.theta i / a.dt - Real.sqrt (branchContinuumSq branch (a.k i))| ≤ errorA i)
    (herrorB : ∀ i,
      |b.theta i / b.dt - Real.sqrt (branchContinuumSq branch (b.k i))| ≤ errorB i)
    (hpair : ∀ i, intervalPair (observedMomentum branch (b.k i)) (observedEvent t' x') =
      intervalPair (observedMomentum branch (a.k i)) (observedEvent t x)) :
    ‖chartPacket a nativeA t x - chartPacket b nativeB t' x'‖ ≤
      ((∑ i, ‖nativeA i - reference i‖) + |t| * ∑ i, ‖reference i‖ * errorA i) +
      ((∑ i, ‖nativeB i - reference i‖) + |t'| * ∑ i, ‖reference i‖ * errorB i) := by
  let target (chart : PacketChart I branch) (u : ℝ) (y : Fin 3 → ℝ) :=
    phasePacket reference (fun i => spatialPacketPhase (chart.k i) y)
      (fun i => Real.sqrt (branchContinuumSq branch (chart.k i))) u
  have bound (chart : PacketChart I branch) (native : I → ℂ) (u : ℝ) (y : Fin 3 → ℝ)
      (error : I → ℝ) (h : ∀ i,
        |chart.theta i / chart.dt - Real.sqrt (branchContinuumSq branch (chart.k i))| ≤ error i) :
      ‖chartPacket chart native u y - target chart u y‖ ≤
        (∑ i, ‖native i - reference i‖) + |u| * ∑ i, ‖reference i‖ * error i := by
    apply (packet_component_error native reference _ _ _ u).trans
    apply add_le_add le_rfl
    apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
    exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (norm_nonneg _)
  apply two_frame_packet_bound _ _ (target a t x) (target b t' x') _ _
    (bound a nativeA t x errorA herrorA) (bound b nativeB t' x' errorB herrorB)
  unfold target phasePacket
  simp_rw [← observed_phase_eq branch, hpair]

theorem wave_phase_eq_cos_add_sin_mul_I (a : ℝ) :
    wavePhase a = (Real.cos a : ℂ) + (Real.sin a : ℂ) * Complex.I := by
  unfold wavePhase
  rw [mul_comm, Complex.exp_ofReal_mul_I]

end
end LeanLorentz
