# LORENTZ-003 · Finite lattice and boost diagnostics

## Design preflight

The finish line is a quantitative comparison between the V3.7 vacuum
spectrum and ordinary Lorentz kinematics. Use the full spectrum of Stage 2.
Derive a common leading cone for the propagating modes, exhibit a finite
grid directional discrepancy at equal momentum magnitude, and give
separate spatial and temporal error bounds. Test the aligned direction
against a rest boost that preserves the usual energy and momentum invariant.
No redefinition of measured frequency, discarded native mode, fitted speed,
or altered lattice coefficient can establish the comparison.

The result concerns the raw vacuum modes and their ordinary translation
labels. A unit conversion or a single spectral test cannot establish clock
or detector behavior. Carry explicit band and timestep assumptions into
the packet comparison.

## Result

The leading spatial coefficient of both propagating branches is 12, so
their common candidate cone speed is √12 in native units. On a momentum
cube of radius r with 2r ≤ 1, the absolute squared-frequency spatial
error is at most 40r⁴. The stencil has isotropic second and fourth
moments. Its sixth moment differs on an axis and a face diagonal with
equal wave-vector magnitude. At equal magnitudes π, the exact squared
transport contribution is 48 along the axis and 54 along the oblique
direction (2π/3, 2π/3, π/3).

The centered phase frequency has its own error. For a dimensionless
phase increment θ with |θ| ≤ 1, the squared-rate error is at most
5θ⁴/(48 dt²). The approved light step dt = 1/19 gives a massive rest
phase of π/3. The derivative ratio of squared phase rate to the force
coefficient at that phase is θ/sin θ, about 1.2092. The low phase error
bound applies at smaller increments. A spatial refinement alone cannot
remove this time discretization effect.

The aligned Ψ mode has squared frequency 361 at every momentum. At a
nonzero timelike momentum the usual invariant 361 − 12|k|² lies
strictly between 0 and 361. The zero-momentum spectrum contains only
0 and 361. This obstructs the ordinary Lorentz rest boost on the full raw
symbol, using its energy and momentum labels. Whether an inhabitant can
access this mode or identify those labels remains a separate question.

The two positive input scales also have a fixed-unit obstruction.
Keeping the semidiscrete gap and speed at the same values while changing
the length and time conversion factors fixes the length assigned to a
cell. A fixed physical scale refinement needs an additional derived
scaling argument. The error bound in native units remains useful.

## Red team

- The finite direction control compares equal Euclidean momentum magnitudes
  and uses the exact stencil rather than its leading Taylor term.
- The spatial bound uses the full directed C19 weights and applies uniformly
  across the stated momentum cube. Time is bounded separately using the
  centered phase equation. Treating spatial isotropy as boost symmetry
  would miss the aligned-mode obstruction and the time effect.
- The zero-momentum reference includes all three branches, so a boost of
  the aligned mode cannot evade the obstruction by moving into another
  listed polarization. The theorem concerns the ordinary translations and
  mass shell, without assigning operational meaning to raw grid labels.
- The unit-conversion theorem assumes only nonzero clock units and fixed
  native coefficients. It rules out a particular rescaling, with emergent
  wave-based calibration left to later work.
