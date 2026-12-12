# LORENTZ-006 · Native clocks and signal records

**Status: open.** The Lean clock and emitter lemmas compile. The
operational frame comparison still requires a qualified apparatus.

## Design preflight

The finish line is a comparison using wave records in the native
evolution. A changing phase read at prescribed coordinates supplies
only a grid diagnostic. A qualified clock has a trajectory identified
from its own field. A qualified signal event produces a record in
another field. Distance needs an independent native ruler. Test rest,
both directions of motion, and both axis and diagonal carriers.

First check whether the free matter packet's phase can serve as a
moving record. Then test whether a pulse can register on the same kind
of packet under the reciprocal V3.7 dynamics. A prepared light pulse
can test local reception. It does not by itself establish endogenous
emission, return, or an internal length calibration. If a source fails,
derive its symmetry obstruction and try a native initial preparation
that breaks that symmetry. Use its subsequent evolution to determine
whether the source moves together with the clock.

The earlier C03b work used native clocks at fixed endpoints. This
stage asks for wave-defined motion, an independently tested receiver,
and a common apparatus for the actual frame comparison. The prior
inertia study found a pinned localized solution candidate. The free
wave phase test does not waive that localization limitation.

The live equations are the [Stage 1 v40.5 action and centered update](Stage1.md).
The framework lock and specification hashes were rechecked against the Stage 1
receipt. The lattice stores complex Ψ and χ. The proposed internal records
use Ψ phase, a Ψ interference fringe and a χ-induced Ψ response. The continuum
quantities under comparison are proper time, radar speed and Doppler shift.

## What the action supports

Lean derives the group-frame phase rate on the continuum reference mass
shell. A wave packet supplies a candidate clock through the phase along
its own measured envelope trajectory. The experiment reads the position
and centered velocity of the Ψ field as two quadratures and follows the
centroid of their combined intensity. Sampling and fitting here still
use lattice coordinates and lattice time.

The tested straight clock lives in the subspace with Ψ transverse to
the fixed χ director. The full action gives zero transverse χ force
and zero aligned Ψ force there. The result holds for arbitrary complex
profiles in both transverse Ψ components. With two consecutive layers
in that subspace, the centered recurrence has no acceleration taking it
out of the subspace. Changing the packet's shape or including a second
transverse phase alone therefore cannot make this clock emit light.

## Live checks and repairs

The planar runs retain every directed C19 contribution by grouping
neighbors with the same projected site displacement. The two initial
layers use the native linear centered phase increments. Both complex
three-component fields evolve with the unrestricted V3.7 action. The
experiments provide complementary preparation and readout checks.

| Check | Result |
| --- | --- |
| Clock, at rest and moving in both directions on the axis and diagonal | At the fine step, the moving-to-rest rate ratio is about 0.99685. The reference ratio at the measured speed is about 0.99710. The difference is about 0.00025 in both tested orientations. These are matched launch momenta with closely comparable measured speeds. |
| Clock-loading repair | At the fine step, the stronger stationary clock records a rate near 18.476. Reducing the launch amplitude to 0.005 and then 0.0025 reduces the greatest local χ dent from 0.0252 to 0.0063 in that pair of runs. The weaker rates move toward the vacuum reference. |
| Reception | A prepared parallel χ pulse creates a peak aligned Ψ RMS of about 1.12×10⁻⁵ in the moving clock region. The orthogonal preparation reads zero. |
| Emission repair | Seeding a localized aligned Ψ component produces a remote transverse χ response from initially director-only χ. In the longer run the clock centroid moves 16.15 lattice spacings. The aligned source centroid moves by about 0.0025 lattice spacings. The tangent aligned frequency is independent of momentum, so an initially common envelope has no aligned group translation at leading order. The centroid test is limited to this preparation and interval. |
| Echo repair | A separately prepared incoming χ pulse and two live clock packets produce a delayed backscatter response. A clock moving at launch momentum 0.45 and an initial separation of 80 spacings records a raw late signed flux proxy around −2.6×10⁻⁹. Its no-target control also shows negative flux, around −1.5×10⁻¹⁰. Halving the step gives similar results. Near the largest paired-run Ψ difference the raw detector amplitude is of the same order as the no-target tail. |
| Ruler repair | Two weak Ψ carriers create a pair of native interference marks beside the clocks. In the moving run with stronger clocks, the mark spacing ranges from 77 to 94 lattice spacings and a mark can be about 6.8 spacings from its clock. With weaker clocks the spacing stays between 77 and 78 and the largest mark offset falls to about 1.5 spacings. The weak run's late signed flux minimum is then comparable with the no-target control and occurs at the diagnostic window boundary. |

Increasing the initial separation from 80 to 96 spacings delayed the
minimum in the raw late flux proxy by about 9.6 native time units with
the same pulse settings. The peak in the aligned Ψ difference did not
follow that time shift. This supports a reflected χ signal while
leaving the particular Ψ detector's event time unresolved.

## Red team and remaining gate

- The proof of the reference phase rate uses the continuum mass shell
  already justified for the linearized free sector. The live phase fit
  is a comparison with that prediction in grid units.
- The single-pulse setup tests reception in a particular polarization.
  The emitter symmetry proof applies to the director subspace. The
  aligned-seed repair tests one preparation outside it, and gives no
  no-go theorem for other moving source mechanisms.
- The reflection introduces a late signal in the raw flux proxy, while
  its matched control and receiver tail leave the timing ambiguous. The
  receipt tracks both the raw records and the difference. The difference
  is available to a simulator with two runs. An observer in one run
  needs a reproducible local event rule.
- The ruler's carrier momenta use the continuum transformation only at
  launch. Both carriers then evolve as part of the same native state.
  The measured marks diagnose registration drift against the clock
  packets in grid units. In these trials reducing the clock amplitude
  improves registration and weakens the reflection. Neither preparation
  gives a stable ruler with a qualified return event.
- The outstanding comparison needs independent distance and clock
  readouts with distinct, reproducible signal events in the same live
  histories. There is no operational round-trip speed or Doppler
  measurement at this stage.

Reproduce the formal checks with `lake build +LeanLorentz.MovingClock`
and `lake env lean checks/Stage6.lean`. Reproduce the live checks with
`python experiments/moving_clock.py --output experiments/moving_clock.json`
using Python and NumPy. See [the receipt](../experiments/moving_clock.json).
