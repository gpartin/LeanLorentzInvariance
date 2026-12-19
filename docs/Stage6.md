# LORENTZ-006 · Native clocks and signal records

**Status: pass for the tested finite wave apparatus.** The source is a
prepared light packet. Matter receivers register departure and return,
and the live interference ruler supplies an independent distance unit.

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

## Red team of the first clock and ruler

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

## Coded echo and live grating follow-up

This diagnostic asks whether the weak clock and ruler can stay in place
while a separately prepared target gives a recognizable return. The
detector searches the phase pattern measured during the outbound pass
for a repeat in its own later clock record. The search delay is free.
Target-free runs are controls, and data from them are never subtracted
from the histories being decoded. The coded and uncoded pulses match
the energy of the centered linear light mode at launch.

The grating target comprises two weak Ψ packets with nearby envelopes
and opposite carrier momenta in the prepared rest frame. Their density
beat has the spatial frequency needed to scatter the chosen χ carrier
backward through the native coupling of matter density to χ. The area
interaction remains active. The preparation sets the first two layers.
The grating, clocks, ruler and pulse all evolve with the same V3.7
equations afterward.

| Result | Evidence |
| --- | --- |
| The code alone gives no qualified echo from a smooth weak packet | The first match in the matter receiver is an outgoing tail or a false late match also present with the distant packet removed. |
| The live grating produces a delayed return in χ | At the fine timestep, increasing the launch separation from 92 to 116 changes the matched return lag from 154.10 to 195.64 receiver phase cycles. The coarse-step runs give 154.19 and 195.76 cycles. The measured ruler spacing ranged from 88 to 89 and 109 to 112 lattice spacings in the two moving runs. |
| The reflector spacing controls the return | At separation 116, the coarse-step light score is about 4.49×10⁻⁶ with the matched grating and 1.39×10⁻⁸ with a detuned grating. The no-target score is 1.34×10⁻⁸. The uncoded pulse also returns from the grating with a similar score at equal launch energy. The larger return is due chiefly to the grating in these trials. |
| The whole-trace matter decoder gives a false match | The two-aperture frequency-domain decoder picks similar lags with the matched grating, the detuned grating, and no target. Removing the ruler leaves the false match. Reducing the pulse amplitude fivefold makes the false response and the direct return roughly fivefold weaker. This rules out ruler loading as the sole cause. |
| The local matter decoder recovers the return | Average the detector's force and matter overlap over a short clock window before fitting. The resulting local time-and-space differences reveal a return in the matter record itself. In the coarse moving runs the delays are 154.38 and 195.76 clock cycles. At separation 116 its score is about 4.63×10⁻⁶. The same decoder gives about 1.35×10⁻⁸ with the reflector removed. |

Halving the timestep shifts those local timestamps by less than one
phase cycle. At the finer step the local detector score is at least
350 times the target-free score at separation 116 in all three motion
cases. The local timestamp is within one cycle of the independent χ
peak in each tested reflector run. Changing the directional gradient
coefficient by 25 percent either way moves each timestamp by less than
one cycle. Comparing stationary and moving echo delays directly would
still mix the aperture, target and ruler effects with propagation.

Both the direct χ and the local matter readouts sample nearby sites in
grid units and express the measured delay in phase cycles. The local
matter readout applies the Stage 5 coupling to the receiver's observed
force and nearby matter state. It never uses the directly recorded χ
echo as a template. The tested grating is a prepared live wave assembly.
Its effective reflection position and delay have yet to be calibrated
against the ruler mark. The pulse is also prepared at launch. The
reflection and reception results supplied the inputs to the fixed-ruler
experiment below.

The [combined receipt](../experiments/coded_echo.json) includes the
failed decoders and the local receiver checks. Reproduce the local
receiver checks with `python experiments/coded_echo.py --average` and
`python experiments/coded_echo.py --average --refine`. The remaining
receipt sections come from the same script with no options, `--grating`,
`--grating --refine`, and `--loading`, respectively.

## Fixed-ruler ranging preflight

Keep the ruler's pair of carrier preparations fixed. Change only the
location of the grating to place it at successive observed fringe marks.
Use a mark in front of it as a local reference plane. Measure the elapsed
phase cycles between the incoming and outgoing pulses there. Measure the
full delay at the near clock. Use the difference of these elapsed records
to predict the time at a held-out third distance. Both clocks read the
phase of the same preparation. Their rates need an independent check.

Qualify each signal record against a target-free run and verify that the
marks remain separated and registered. Compare predicted and measured
third-place delays, then check timestep refinement, motion reversal,
rest, and matched axial and diagonal motion. Report precision from the
live records. The positive closure requires an independent distance
scale, calibrated local signal events, a common round-trip speed and the
clock and Doppler comparisons in the approved plan. No speed or bounce
time may be supplied to the range fit. The light pulse may be prepared
for a diagnostic, but the departure and reception timestamps must come
from the live fields. The reflector and ruler must evolve freely.

## Fixed-ruler and clock results

The ruler is the intensity pattern of the same two weak matter waves in
each placement. The preparation puts the reflector at successive
observed dark-to-light fringe cycles. The measurement counts the dark
intervals between the live clock and the reference mark at both events
and measures the clock's fractional displacement from its starting
mark. Sample indices locate these records. They do not supply the
distance unit. The native variables and centered update are those in
[Stage 1](Stage1.md), with the same framework lock and action hash.

An early reference receiver picked the trailing edge of the incoming
wave. The same selection appeared when the reflector was absent and
shifted with the analysis window. A farther reference mark and a local
spatial projection separated the two directions. The accepted optical
record gives a local reflection delay that depends on placement. In the
fine moving axial runs it changes from about 80.3 to 78.1 phase cycles
across the three placements. Differences of raw echo times alone can
therefore hide a changing reflector response.

The correction can use either the local echo lag or the derivative of
the transfer phase of the two measured echo records. The transfer
phase divides out the reflector's response before measuring time. For
the selected carrier, the optical-reference spectral slopes span
21.322 to 21.390 clock cycles per round-trip fringe interval across rest,
opposite directions of motion and the diagonal run. The errors on the
held-out third placement are at most 0.36 cycles. The near receiver's
record is a native matter response. The optical reference samples χ
directly, so the reflected light result still needs to be checked with
an independent matter receiver at the reference mark.

The Doppler experiment sends the same broad pulse from either side of
the observer in separate replicas. This removes overlap between the
pulses and provides a spatial reflection control. The stationary matter
ruler supplies a reference frequency and measures the observer's motion
by phase and fringe position. The receiver initially gave incorrect
frequencies after dividing instantaneous drive samples. Using the
observer's own phase to remove its rapid oscillation and averaging
before division gives the slow optical signal. The finest axial
moving clock reads about 0.99681 of the resting rate, within 0.00003
of the reference from the measured speed. The observed Doppler ratios
are about 0.92194 and 1.08453. Their product is about 0.99988. Timesteps
1/128 and 1/256, motion reversal, and the diagonal comparison were
checked. Each measured Doppler factor is within 0.0013 of the reference.

## Qualified material reflectometer

A wide reference distance separates the near-mirror receiver from the
grating's matter tail. Its weak receiver is a pair of opposite matter
carriers in the preparation frame. The first fit used one spatial
carrier for both directions. It could detect the return while shifting
its timestamp by several clock cycles when the direction of motion
changed. The repaired fit uses the incident carrier and the wave-number
change of the prepared grating. Each direction has its own local
envelope slope. That fit estimates the return at the counted mark and
uses neither a reflector distance nor a predicted travel time to
select the event. The optical readout remains independently available
for validation.

| Gate | Result |
| --- | --- |
| Independent path measurement | A fixed pair of ruler carriers supplies three, four or five measured intervals between the near clock and the reference mark. Paired dark fringes persist from departure to return. The largest observed local spacing spread is about 4.3 percent. The two clock phase rates agree within 0.16 percent. |
| Native departure, turnaround and return | Two live material receivers register the event records. Separate target-free controls retain the same ruler and all receivers. Both material records distinguish the reflector returns. The material turnaround is within one phase cycle of the independent optical turnaround and survives a later analysis gate. |
| Common speed in the tested settings | The two material-based estimators give 21.195 to 21.308 phase cycles per round-trip fringe interval across rest, forward and reverse motion, axial and diagonal propagation, and timestep refinement. The slope spread is about 0.53 percent. The first two placements predict the third to within 0.25 phase cycles in every tested setting. |
| Clock and Doppler | A stationary wave ruler supplies a reference clock and measures the response of the moving clock. Reversing the incident direction reverses the Doppler shift. The product of the opposed Doppler factors differs from one by at most 0.00013. |
| Lean | The checked statements derive the phase-rate and two-direction Doppler identities for the reference and the error identity for the held-out range. The exact emitter obstruction remains in the same action. The live results are reproducible numerical checks. |

The launch uses the wave-sector reference to prepare an incoming pulse.
The measured slope is free and expressed in recorded fringe intervals
and phase cycles. The probe is prepared, and its outgoing passage is
recorded by the receiver. Emission by a moving source, spatial
refinement at fixed physical apparatus size, other wave preparations,
and unrestricted nonlinear Lorentz symmetry are outside this result.

Reproduce the qualified range cases with
`python experiments/fringe_ranging.py --port-offset 3 --comoving-probe --port-receiver`.
Add `--fine`, `--momentum 0`, `--momentum -0.45` or
`--orientation diagonal` for the remaining cases. The `--controls-only`
flag reruns matched target-free records at all placements. The clock and
Doppler cases use `python experiments/clock_doppler.py --isolated` with
the same timestep and orientation flags. Run the receipt checks with
`python experiments/verify_stage6.py`. See the
[ranging receipt](../experiments/fringe_ranging_receipt.json) and
[clock and Doppler receipt](../experiments/clock_doppler_receipt.json).

## Direction and timing from four samples

[MovingFringe](../LeanLorentz/MovingFringe.lean) advances LORENTZ-MOVING in
the free matter tangent of v40.5. The native lattice still has only the
two complex fields. This proof tests one linear matter coordinate.
It uses two adjacent layers of a periodic interference pattern. The
integer labels are external sampling coordinates. A material instrument
that emits and receives a pulse remains a separate requirement.

Take a rest tone and an axial tone with signed wave number ±π/2 and equal
unit amplitude. At time step 1/19 the C19 symbol adds 24 to the squared
rest frequency 361. The centered relation gives phase steps
`a = arccos(1/2)` and `b = arccos(337/722)`. Write `δ = b − a`.
The phases follow the dispersion law. No positions or velocities are
fed into the update. The proof applies `native_packet_history_step` at
every site for every integer layer.

The squared magnitude at axial site j on layer n is
`2 + 2 cos(k j − n δ)`. The reference site cannot distinguish the
two directions even with its entire intensity history. The complex mean
of the opposite samples at ±1 isolates the rest tone and advances by
`exp(−i a)` per layer. The phase of this mean is a clock reference in
the free field. The proof does not derive a co-moving proper time.

For the intensity samples P, form `X = (P₀ − P₂)/4` and
`Y = (P₁ − P₋₁)/4`. The signed area `XₙYₙ₊₁ − YₙXₙ₊₁` equals
`sin(k) sin(δ)`. For either preparation the sign is fixed across all
layers. The theorem `displacement` also proves an actual reversal of the
intensity order at sites 0 and 2. This moves a repeating fringe, with
no inference of a translated isolated particle.

The theorem `signed_record` allows any common intensity offset on each
layer and independent residual errors of at most `2ε` per sample. The
direction remains distinguishable if `4ε + 2ε² < sin(δ)`. This is a
sufficient error bound. It makes no claim about the probability of noise,
a unique absolute fringe index or arbitrary wave packets.

The next test must obtain the same records from moving matter in the
coupled evolution. `director_clock_no_transverse_emission` rules out
using the straight transverse preparation by itself for that job.
`Pickup.resolve` uses a different preparation. The two proofs cannot
be joined just because they share the same stencil.

Run `lake build LeanLorentz` and `lake env lean checks/MovingFringe.lean`
to audit the compiled module, including declarations outside the headline
theorems.
