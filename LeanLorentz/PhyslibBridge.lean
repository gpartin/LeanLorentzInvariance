/-
Copyright (c) 2026 G. D. Partin. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE-LeanPool.
Authors: G. D. Partin
-/

import LeanLorentz.AxialBoost
import LeanLorentz.FreeBoostBand
import Physlib.Relativity.LorentzGroup.Boosts.Axis

/-! # Native continuum reference boosts in the independently defined Lorentz group

The native cubical axes are ordered z, y, x, with the z sign reversed relative to Physlib's
coordinate convention. This is an exact identification of the reference chart action, not an
assertion of exact finite-spacing covariance. The finite native packet error remains explicit.
-/

namespace LeanLorentz
noncomputable section

open Matrix BigOperators

/-- Time-first four-vector coordinates, as used by Physlib's Minkowski matrices. -/
def physlibCoordinates (a : FourVector) : Fin 1 ⊕ Fin 3 → ℝ
  | Sum.inl _ => a.1
  | Sum.inr j => a.2 j

/-- The axis permutation is fixed by the checked cubical matrix readouts. -/
def physlibAxis (axis : Fin 3) : Fin 3 := ![2, 1, 0] axis

/-- The z-axis native sign is opposite the conventional Physlib boost sign. -/
def physlibRapidity (axis : Fin 3) (η : ℝ) : ℝ := if axis = 0 then -η else η

/-- The independent Physlib group element, with its multiplicative half-rapidity parameter. -/
def physlibBoost (axis : Fin 3) (η : ℝ) : LorentzGroup 3 :=
  LorentzGroup.boostAxis (physlibAxis axis) (Real.exp (physlibRapidity axis η / 2))
    (Real.exp_pos _).ne'

private theorem half_boost_diagonal (η : ℝ) :
    (Real.exp (η / 2) ^ 2 + (Real.exp (η / 2))⁻¹ ^ 2) / 2 =
      Real.cosh (η / 2) ^ 2 + Real.sinh (η / 2) ^ 2 := by
  rw [Real.cosh_eq, Real.sinh_eq, Real.exp_neg]
  ring

private theorem half_boost_offdiagonal (η : ℝ) :
    (Real.exp (η / 2) ^ 2 - (Real.exp (η / 2))⁻¹ ^ 2) / 2 =
      2 * Real.cosh (η / 2) * Real.sinh (η / 2) := by
  rw [Real.cosh_eq, Real.sinh_eq, Real.exp_neg]
  ring

set_option maxHeartbeats 2000000 in
/-- Exact equality of the already-derived native reference boost and the imported Lorentz-group
matrix acting on its normalized energy/momentum or time/position vector. -/
theorem native_continuum_boost_eq_physlib (axis : Fin 3) (η : ℝ) (a : FourVector) :
    physlibCoordinates (nativeContinuumBoost axis η a) =
      (physlibBoost axis η).1 *ᵥ physlibCoordinates a := by
  funext j
  rcases j with j | j
  · fin_cases j <;> fin_cases axis <;>
      norm_num [physlibCoordinates, physlibBoost, physlibAxis, physlibRapidity,
        Matrix.mulVec, dotProduct, Fintype.sum_sum_type, Fin.sum_univ_one, Fin.sum_univ_three,
        LorentzGroup.boostAxis_apply, half_boost_diagonal, half_boost_offdiagonal,
        nativeContinuumBoost, LeanDirac.covariantObservableFiniteBoostEnergy,
        LeanDirac.covariantObservableFiniteBoostMomentum, neg_div, Real.cosh_neg, Real.sinh_neg] <;> ring <;>
      simp only [show η * (-1 / 2 : ℝ) = -(η * (1 / 2 : ℝ)) by ring,
        Real.cosh_eq, Real.sinh_eq, Real.exp_neg, inv_inv] <;> ring
  · fin_cases j <;> fin_cases axis <;>
      norm_num [physlibCoordinates, physlibBoost, physlibAxis, physlibRapidity,
        Matrix.mulVec, dotProduct, Fintype.sum_sum_type, Fin.sum_univ_one, Fin.sum_univ_three,
        LorentzGroup.boostAxis_apply, half_boost_diagonal, half_boost_offdiagonal,
        nativeContinuumBoost, LeanDirac.covariantObservableFiniteBoostEnergy,
        LeanDirac.covariantObservableFiniteBoostMomentum, neg_div, Real.cosh_neg, Real.sinh_neg] <;> ring <;>
      simp only [show η * (-1 / 2 : ℝ) = -(η * (1 / 2 : ℝ)) by ring,
        Real.cosh_eq, Real.sinh_eq, Real.exp_neg, inv_inv] <;> ring

/-- The coordinate map is injective; external matrix comparisons can be read back into native
reference charts without changing the event or wave-vector data. -/
theorem physlibCoordinates_injective : Function.Injective physlibCoordinates := by
  intro a b h
  apply Prod.ext
  · exact congrFun h (Sum.inl 0)
  · funext j
    exact congrFun h (Sum.inr j)

/-- The reference momentum on the actual selected free wave branch transforms by the independent
Lorentz matrix. In particular, the positive-energy shell is preserved in the reference readout. -/
theorem native_observed_shell_physlib (branch : PropagatingBranch) (axis : Fin 3) (η : ℝ)
    (k : LeanDirac.LatticeMomentum) :
    physlibCoordinates (observedMomentum branch (boostedWaveMomentum branch axis η k)) =
      (physlibBoost axis η).1 *ᵥ physlibCoordinates (observedMomentum branch k) := by
  rw [boosted_wave_momentum_matches_shell, native_continuum_boost_eq_physlib]

/-- The exact finite-spacing phase error survives the independent group-action identification.
The hypotheses mean that the reference events and modes are corresponding; the lattice frequency
itself is not assumed Lorentz invariant. -/
theorem native_packet_physlib_phase_bound {J : Type*} [Fintype J] {branch : PropagatingBranch}
    (a b : PacketChart J branch) (amplitude : J → ℂ) (t t' : ℝ) (x x' : Fin 3 → ℝ)
    (axis : Fin 3) (η : ℝ)
    (hmode : ∀ i, physlibCoordinates (observedMomentum branch (b.k i)) =
      (physlibBoost axis η).1 *ᵥ physlibCoordinates (observedMomentum branch (a.k i)))
    (hevent : physlibCoordinates (observedEvent t' x') =
      (physlibBoost axis η).1 *ᵥ physlibCoordinates (observedEvent t x)) :
    ‖chartPacket a amplitude t x - chartPacket b amplitude t' x'‖ ≤
      chartError a amplitude t + chartError b amplitude t' := by
  apply boosted_packet_phase_bound a b amplitude t t' x x' axis η
  · intro i
    apply physlibCoordinates_injective
    rw [native_continuum_boost_eq_physlib]
    exact hmode i
  · apply physlibCoordinates_injective
    rw [native_continuum_boost_eq_physlib]
    exact hevent

/-- Nontrivial native massive packet preparation: a nonzero imported boost connects the prepared
rest mode and the actual mode at native axial momentum 1/8. -/
theorem native_nonzero_physlib_matter_boost :
    ∃ (η : ℝ) (a b : PacketChart Unit .matter), η ≠ 0 ∧
      a.k () = axialMomentum 0 ∧ b.k () = axialMomentum (1/8) ∧
      physlibCoordinates (observedMomentum .matter (b.k ())) =
        (physlibBoost 0 η).1 *ᵥ physlibCoordinates (observedMomentum .matter (a.k ())) ∧
      chartPacket a (fun _ => 1) 0 (fun _ => 0) = 1 := by
  obtain ⟨η, a, b, hη, ha, hb, h, hw⟩ := nonzero_boosted_matter_charts
  refine ⟨η, a, b, hη, ha, hb, ?_, hw⟩
  rw [h, native_continuum_boost_eq_physlib]

end
end LeanLorentz
