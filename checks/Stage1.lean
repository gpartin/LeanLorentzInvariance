import LeanLorentz.CanonicalAction
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let allowed := #[``propext, ``Classical.choice, ``Quot.sound]
  for name in #[``LeanLorentz.area_bond_cross_density,
    ``LeanLorentz.canonical_action_eq, ``LeanLorentz.canonical_action_eq_dirac,
    ``LeanLorentz.canonical_two_step_eq, ``LeanLorentz.canonical_middle_variation,
    ``LeanLorentz.lorentz_stage1, ``LeanEinstein.Stage1.incident_expansion] do
    let axioms ← collectAxioms name
    let unexpected := axioms.filter fun axiomName => !allowed.contains axiomName
    unless unexpected.isEmpty do
      throwError "{name} depends on unexpected axioms {unexpected}"
    logInfo m!"{name}: {axioms}"
