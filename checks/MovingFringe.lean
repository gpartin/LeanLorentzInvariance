import LeanLorentz.MovingFringe

#check LeanLorentz.native_packet_history_step
#check LeanLorentz.axial_transport_symbol
#print axioms LeanLorentz.MovingFringe.step
#print axioms LeanLorentz.MovingFringe.direction
#print axioms LeanLorentz.MovingFringe.clock_step
#print axioms LeanLorentz.MovingFringe.displacement
#print axioms LeanLorentz.MovingFringe.signed_record

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let idx := env.header.moduleNames.idxOf `LeanLorentz.MovingFringe
  if idx >= env.header.moduleNames.size then throwError "Missing moving fringe module"
  let names := env.header.moduleData[idx]!.constNames
  if names.isEmpty then throwError "Empty moving fringe module"
  for name in names do
    let some info := env.find? name | throwError "Missing declaration {name}"
    if let .axiomInfo _ := info then throwError "Declared axiom {name}"
    for ax in ← Lean.collectAxioms name do
      unless [``propext, ``Classical.choice, ``Quot.sound].contains ax do
        throwError "Forbidden dependency {ax} in {name}"
  logInfo m!"LeanLorentz.MovingFringe audited {names.size} declarations"
