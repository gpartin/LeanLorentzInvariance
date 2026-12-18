# LORENTZ-007 · Cumulative certificate

The V3.7 action has a free vacuum sector for which Lorentz-related wave
records agree up to an explicit finite-lattice error. A separate finite
experiment measures near agreement using live wave clocks, a wave ruler,
and light reception. The full vacuum spectrum has an ordinary-boost
obstruction and finite-spacing directional differences. Nonlinear
evolution can excite the mode responsible for the boost obstruction.

## Design preflight

The finish line is a reproducible certificate with explicit domains and
separate exact, bounded and measured claims. The certificate must trace
the free wave histories back to the full action, give an admitted nonzero
boost example, and retain both finite-spacing regressions. The live
results must be replayed from the equations and compared with matched
controls. Declaring a missing mode inaccessible, replacing the native
phase by the force frequency, choosing an observed speed in the fit,
or using a prepared clock as proof of general observer covariance would
violate these gates.

## Positive certificate

The substrate evolves complex three-component Ψ and χ with the full
directed C19 action, χ₀ = 19, B = 1 and κ = 19. The uniform vacuum has
zero Ψ and constant χ of norm 19. The quadratic action on the complete
mode basis gives a gapless χ branch and a propagating transverse Ψ
branch with gap 19. Their shared long-wavelength cone speed is √12 in
native coordinate units. The applicable observables are the transverse
light readout and the pinned free Dirac readout.

Lean's [packet certificate](../LeanLorentz/Certificate.lean) makes the
following restrictions explicit.

| Quantity | Scope |
| --- | --- |
| State | Finite superpositions on either prepared, linearized, propagating branch about the stated vacuum. The native field components have arbitrary finite coefficient sums. Frame comparison uses the positive principal phase and the compatible continuum readout. |
| Momentum and time | Each endpoint has its own `0 ≤ r ≤ 1/2`, with every momentum component bounded by `r`. The native phase satisfies the centered phase law and lies between zero and one radian. `packetChartOnBand` constructs that phase for any such momentum and `0 < dt ≤ 1/40`. |
| Frame map | The momenta and events must be related by the same finite composition of the inherited rotations and boosts. Both endpoint charts satisfy the band. If an intermediate chart is used as a native history, it needs its own band check. |
| Boost size | An axial boost of a rest matter mode has native momentum `19 sinh(η)/√12`. It stays in the band precisely when `abs(sinh(η)) ≤ √12 r / 19`. The certificate constructs a nonzero boost from rest to native momentum `1/8`. This is a rest-mode condition. General packets need the endpoint momentum check for every mode. |
| Readout | The comparison is componentwise in a corresponding reference basis. The amplitude differences from the common reference are counted separately in the two charts. Maxwell polarization and Dirac spinor transport use the checked readouts in Stage 4. |

For a chart with reference coefficient sum `A` and event time `t`, the
phase contribution is bounded by

```text
|t| A sqrt(40 r^4 + 20300 dt^2)
```

The two endpoint contributions add, along with the two sums of
component-amplitude errors. This simpler envelope is deliberately loose.
The Stage 4 mode-by-mode estimate remains available for tighter bounds.
The envelope goes to zero as `r` and `dt` tend to zero with bounded
coefficient sum and bounded native observation time. The component
errors must tend to zero separately. A fixed nonzero boost of a massive
rest mode eventually leaves a shrinking momentum cube.

The continuous phase expression supplies the interpolation for these
finite plane sums. Each chart follows the actual centered linear update
at native space and time samples. The interpolation theorem applies to
that class of states. It does not establish reconstruction for arbitrary
initial data or arbitrary boundary conditions.

## Obstructions

- **Direction.** The equal-length directions `(0, 0, 3q)` and
  `(2q, 2q, q)` differ in their exact C19 transport symbol by
  `32 (1 − cos q)^3 (1 + cos q)`. It is positive for
  `0 < q ≤ 1/6`, inside the packet momentum cube. This rules out exact
  rotational invariance of the native symbol even in that band. The
  leading angular difference is sixth order, consistent with the
  second- and fourth-order isotropy proved in Stage 3.
- **Ordinary boosts of the full spectrum.** The aligned Ψ oscillator
  has the same positive rest phase at every momentum. For nonzero
  timelike momentum the putative rest energy squared is strictly
  between zero and the actual squared phase rate at rest. The only
  principal rest branches have those two endpoint values. Stage 7
  checks this statement using the actual centered phase rate and the
  usual spacetime and momentum labels.
- **Interaction.** The full action gives an aligned force on two
  transverse preparations. Stage 5's compensated local-overlap run
  shows the effect can persist when overlap is zero on both initial
  layers. This disproves exact closure of the stated class of live
  preparations. The matched moving cases show access to the response.
  They supply no Lorentz transformation law for the aligned signal.

These are statements about the action, its modes and its perturbations.
An observer's ability to infer a preferred frame would need a native
clock-and-signal protocol that resolves a frame-dependent observable.

## Live observer result

The cubes evolve the same unrestricted complex fields. Two matter
receivers record a prepared light pulse going out and returning. A pair
of weak matter carriers provides the independent ruler and clock phases.
The continuum comparison quantities are round-trip speed, moving-clock
rate and Doppler shift. Distance comes from counted interference fringes
with measured fractional offsets. Delay comes from the material records
and the separately observed turnaround. The simulation grid also helps
locate the readout apertures and provides independent controls.

Across rest, motion reversal, the axis and face diagonal, and timestep
refinement, the measured range slopes are 21.1953 to 21.3077 clock cycles
per round-trip fringe interval. The first two distances predict the
held-out third within 0.245 clock cycles. The two receivers' return
scores exceed matched no-target scores by at least 109 and 231 times.
The maximum Doppler factor error is 0.00120 and the maximum normalized
clock-rate error is 0.000028. These are finite numerical measurements.

The director ansatz from Stage 6 has an exact source obstruction. The
successful ruler-and-clock apparatus uses a prepared pulse and observes
its departure. A source that travels with the clock and emits the
pulse is a different construction.

## Top-down red team

| Layer | Audit disposition |
| --- | --- |
| Action and reciprocal updates | The canonical specification and lock hashes match Stage 1. The Lean equalities cover general complex states, velocities and both directed bond terms. The historical upstream commit listed in the lock is unavailable on GitHub. The checked build uses the two accessible immutable action pins in Stage 1. All 11 installed Lake dependency checkouts match their manifest revisions with clean tracked files. |
| Spectrum and mode stability | The finite C19 character basis and the whole quadratic action precede the polarization selection. The linear energy controls the oscillatory interior. Its repeated roots at the endpoints are outside that coercive bound. |
| Free covariance | The common bound uses the exact centered phase and preserves component-amplitude terms. Compositions and the nonzero matter boost are checked explicitly. Exact low-band rotation fails by the factorized symbol difference above. |
| Nonlinear covariance | A live interaction can leave the free transverse sector. Extending the certificate would require a leakage bound over stated times and input amplitudes, or a separately derived closed class. |
| Experimental circularity | The fit uses recorded clock cycles and fringe intervals. The light speed from the reference enters a directional filter, and removing that term or varying it in the two audited axial runs leaves the selected return timestamp unchanged. The no-target, held-out distance, reversal and timestep controls replay from the unchanged action. |
| Generality and scale | The measurements cover a finite set of prepared apparatus configurations. The proof gives no maximality theorem for admissible states or speeds. The native low-momentum limit is distinct from a fixed-physical-scale refinement. A unit rescaling alone cannot hold both massive gap and cone speed fixed while taking the cell length to zero. |

The original goal is reached for the specified free branch and the tested
observer apparatus. The stronger maximal-class, interacting and
fixed-physical-scale claims remain open. Exact ordinary Lorentz symmetry
of the full finite-lattice vacuum spectrum is ruled out within the stated
translation and principal-phase conventions.

## Verification

Run `lake build`, the seven `checks/StageN.lean` files with `lake env lean`,
and `python experiments/verify_stage7.py`. The last command
checks the dependency pins, independently evaluates the two negative
witnesses, and audits the Stage 6 receipts. To check regenerated runs,
pass `--replay` with a directory containing `aligned.json`,
`range_{axis,rest,reverse,diagonal,fine}.json`,
`control_{axis,rest,reverse,diagonal,fine}.json`, and
`doppler_{axis,diagonal,fine}.json`. Use the experiment commands from
[Stage 5](Stage5.md) and [Stage 6](Stage6.md), with `--output` and the
corresponding flags. All fourteen replayed records reproduced the saved
results in the audit environment.

### Further finite-window bound

See [Aperture](../LeanLorentz/Aperture.lean) for an extension of the free packet estimate to different masks at paired events with summable spectral tails. `aperture_frame` bounds the frame difference. `aperture_limit` states sufficient convergence conditions. Unmatched events and dynamically generated measurement weights remain outside this result.
