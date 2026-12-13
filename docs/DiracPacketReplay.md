# Four-component free Dirac packet comparison

## Design and preflight

The finish line is an all-component bound in Lean and two verified replays
of a three-mode packet, for a boost along the positive x axis and a boost
along the (1,1,0) face diagonal. These follow the scalar replay and
component theorem in [the Stage 7 certificate](MassiveWaveCertificate.md).

- Both charts use the two transverse channels of the linearized V3.7
  vacuum evolution, the exact directed C19 symbol, and the synchronous
  centered update. The packet is prepared on the positive-frequency
  sheet. The continuum transform sets the reference data and observation
  event. No imposed force, evolving spinor register, intermediate lattice
  rotation, or per-step amplitude correction is allowed.
- Keep the three Stage 4 momenta and weights, time step 1/400, and original
  event (3, 7, 2, 5) at baseline. Use both rest-spin basis preparations
  and signed rapidities 0.015, -0.015, and 0.030. Then contract momentum,
  time step, and rapidity together by 1/2 and 1/4. Keep the mass and
  original observation event fixed. This is a joint long-wave,
  small-step, small-boost check in native units. Repeat the ladder at fixed
  rapidity +0.015 for both spins. Reuse identical cases. Require the bound to
  decrease and report the observed error separately at fixed boost.
- Compare the Euclidean norm across all four spinor coordinates after
  inverse transport of the second readout. Before looking at the
  replay, enclose its theorem bound from the prepared amplitudes,
  signed dispersion remainders, and centered-difference error.
  Require every observed discrepancy to satisfy its bound and require
  the bound to decrease on both contractions. Check the modal
  recurrence independently and verify chart admission, reference
  residuals, inverse transport, and a zero-boost control.
- These are external-coordinate diagnostics on exact free tangent
  modes. Sites evolve complex Psi and chi under the upstream action.
  Here a prepared transverse perturbation evolves under its derived
  linear update and the spinor is read from its position and centered
  velocity. The comparison concerns the continuum reference boost of
  that readout. The comparison is scoped to free-sector kinematics in native units.

The framework is Paper 45 v40.5, the FlatV37/V3.7 directed C19
area-plus-spring action with the sixth-power density well, chi0 = 19,
B = 1, and kappa = 19. The retained transverse branch has symbol
361 + 2 sum_n w_n (1 - cos(k dot n)), with face weight 2, edge weight 1,
and frequency increment satisfying 2(1 - cos(theta)) = dt^2 times that
symbol. The full action and two equations are checked upstream in
[CanonicalAction.lean](../LeanLorentz/CanonicalAction.lean).

The two framework references have these SHA-256 hashes.

- LFM_CURRENT_FRAMEWORK_V40_5.md
  57b5efb0c7a2121d3c7c0f8bdf1db5f8d5d82b0e47b166c90dded42c4a61cb33
- framework_lock_v40_5.json
  aa0c54a4adb7a4cc34732a7f4ed6f0c84dc24c1792cdfc629b66cb1da963bc76

## Result

[The Lean proof](../LeanLorentz/DiracPacketFrame.lean) derives the reference
spinor from the two prepared transverse position channels. Its velocity
follows from the positive-frequency shell. The same cubical generators
transform the reference momenta, events, and spinor. After inverse transport
of the second native readout, the theorem bounds the Euclidean distance
across all four components. The face-diagonal direction is checked by
applying its reference transformation to a rest four-vector. The spatial
part has equal x and y components and zero z component.

All 40 distinct comparisons and four zero-boost controls passed. The
verifier encloses the theorem's bound and the discrepancy independently in
rational intervals. The second numerical path steps the centered
recurrence and reconstructs the compared event from its adjacent samples.
The two computations agree to within the verifier's declared
floating-point tolerance of 3e-9 in each component.

The table uses the same boost rapidity (+0.015) throughout and takes the
larger value over the two spin preparations. Bounds are rounded upward.

| Step and initial wave numbers | Axis discrepancy | Axis bound | Face-diagonal discrepancy | Face-diagonal bound |
| --- | ---: | ---: | ---: | ---: |
| Original Stage 4 settings | 8.89595e-5 | 3.18526e-3 | 6.66153e-5 | 4.28662e-3 |
| Half | 1.44118e-5 | 7.89257e-4 | 8.66468e-6 | 1.06432e-3 |
| Quarter | 3.87930e-6 | 1.97094e-4 | 5.58151e-6 | 2.67329e-4 |

The error fell in every joint-contraction case and for both spin
preparations at fixed boost. The bounds remain conservative because they
add upper bounds for the individual centered-amplitude errors. The
diagonal bound also includes the row-sum factors from the two rotations.
The observed ordering between the two directions changes with resolution.

Run `lake build`, `lake env lean checks/Stage7.lean`, and
`python -B experiments/verify_dirac_packet.py`.

## Governing equations

In the canonical action, `S = |Psi|^2 + |chi|^2`, `W = chi cross Psi`,
`G = sum_n w_n (W_i - W_(i+n))`, and
`H = sum_n w_n (chi_i - chi_(i+n))`. The exact native equations are

```text
Psi'' = -S Psi - (2/chi0^2) (G cross conj(chi))
chi'' = -[|Psi|^2 + 3 (|chi|^2 - chi0^2)^5 / chi0^8] chi
        - (2/chi0^2) (conj(Psi) cross G) - 2 H
q_next = 2 q_current - q_previous + dt^2 acceleration(q_current)
```

The replay uses their exact linear transverse tangent at the homogeneous
vacuum, including the centered time law. The finite-spacing discrepancy in
the table is the error of this derived free-sector readout at reference
events in two charts.
