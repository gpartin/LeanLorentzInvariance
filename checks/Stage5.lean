import LeanLorentz
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for name in #[``LeanLorentz.aligned_force_bond_form, ``LeanLorentz.aligned_force_site_form,
    ``LeanLorentz.aligned_interaction_nonzero, ``LeanLorentz.aligned_centered_interaction,
    ``LeanLorentz.orthogonal_aligned_force_zero] do
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun axiomName => !allowed.contains axiomName
    unless unexpected.isEmpty do
      throwError "{name} depends on unexpected axioms {unexpected}"
    logInfo m!"{name}: {axioms}"
