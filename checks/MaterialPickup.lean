import LeanLorentz.MaterialPickup

#check LeanLorentz.aligned_force_site_form
#check LeanLorentz.orthogonal_aligned_force_zero
#print axioms LeanLorentz.Pickup.transfer
#print axioms LeanLorentz.Pickup.coordinate
#print axioms LeanLorentz.Pickup.pickup
#print axioms LeanLorentz.Pickup.sharp
#print axioms LeanLorentz.Pickup.resolve

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let idx := env.header.moduleNames.idxOf `LeanLorentz.MaterialPickup
  if idx >= env.header.moduleNames.size then throwError "Missing material pickup module"
  let names := env.header.moduleData[idx]!.constNames
  if names.isEmpty then throwError "Empty material pickup module"
  for name in names do
    let some info := env.find? name | throwError "Missing declaration {name}"
    if let .axiomInfo _ := info then throwError "Declared axiom {name}"
    for ax in ← Lean.collectAxioms name do
      unless [``propext, ``Classical.choice, ``Quot.sound].contains ax do
        throwError "Forbidden dependency {ax} in {name}"
  logInfo m!"LeanLorentz.MaterialPickup audited {names.size} declarations"
