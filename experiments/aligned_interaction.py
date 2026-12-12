"""Reproduce the V3.7 aligned interaction on axial plane fronts."""

import argparse
import itertools
import json

import numpy as np


CHI0 = 19.0


def difference(field):
    # Each axial sign sees one face of weight 2 and four edges of weight 1.
    return 6 * (2 * field - np.roll(field, 1, axis=0) - np.roll(field, -1, axis=0))


def acceleration(psi, chi, lattice_difference=difference):
    p = np.sum(abs(psi) ** 2, axis=-1)
    b = np.sum(abs(chi) ** 2, axis=-1)
    area = lattice_difference(np.cross(chi, psi))
    return (
        -(p + b)[:, None] * psi - 2 / CHI0**2 * np.cross(area, chi.conj()),
        -(p + 3 * (b - CHI0**2) ** 5 / CHI0**8)[:, None] * chi
        - 2 / CHI0**2 * np.cross(psi.conj(), area) - 2 * lattice_difference(chi),
    )


def phase_increment(k, mass, dt):
    return 2 * np.arcsin(dt * np.sqrt(mass**2 + 24 * (1 - np.cos(k))) / 2)


def rms(value):
    return float(np.sqrt(np.mean(abs(value) ** 2)))


def audit_axial_restriction():
    rng = np.random.default_rng(37)
    u = rng.normal(size=(16, 3)) + 1j * rng.normal(size=(16, 3))
    v = CHI0 * np.array([0, 0, 1]) + 0.1 * u.conj()
    psi = np.broadcast_to(u, (3, 3, *u.shape))
    chi = np.broadcast_to(v, psi.shape)

    def full_difference(y):
        total = np.zeros_like(y)
        for n in itertools.product((-1, 0, 1), repeat=3):
            nonzero = sum(k != 0 for k in n)
            if nonzero in (1, 2):
                total += (3 - nonzero) * (y - np.roll(y, n, axis=(0, 1, 2)))
        return total

    error = max(rms(full_difference(chi)[0, 0] - difference(v)),
                rms(full_difference(np.cross(chi, psi))[0, 0] - difference(np.cross(v, u))))
    assert error < 1e-11
    return error


def run(dt, psi_amp, light_amp, control="parallel", duration=4.0):
    cells = 128
    x = np.arange(cells)
    kp, kl = 2 * np.pi / 32, 2 * np.pi / 64
    matter = psi_amp * np.cos(kp * x)
    light = light_amp * np.cos(kl * x)
    psi = np.zeros((cells, 3), dtype=np.complex128)
    chi = psi.copy()
    psi[:, 0] = matter
    chi[:, 2] = CHI0
    chi[:, int(control == "orthogonal")] = light
    psi_prev, chi_prev = psi.copy(), chi.copy()
    psi_prev[:, 0] *= np.exp(1j * phase_increment(kp, CHI0, dt))
    chi_prev[:, int(control == "orthogonal")] *= np.exp(1j * phase_increment(kl, 0, dt))

    if control == "local_transverse":
        # Prepare zero overlap in both initial layers. Evolve all components
        # freely after this initialization.
        psi[:, 2] = -chi[:, 0].conj() * psi[:, 0] / CHI0
        psi_prev[:, 2] = -chi_prev[:, 0].conj() * psi_prev[:, 0] / CHI0

    overlap = lambda p, c: np.einsum("ij,ij->i", c.conj(), p)
    local0 = rms(overlap(psi, chi))
    prev_local0 = rms(overlap(psi_prev, chi_prev))
    ap, _ = acceleration(psi, chi)
    expected = 2 * light * difference(matter) / CHI0
    max_normal = rms(psi[:, 2])
    max_local = local0
    first = None
    for _ in range(round(duration / dt)):
        ap_step, ac_step = acceleration(psi, chi)
        psi_next = 2 * psi - psi_prev + dt**2 * ap_step
        chi_next = 2 * chi - chi_prev + dt**2 * ac_step
        psi_prev, chi_prev, psi, chi = psi, chi, psi_next, chi_next
        max_normal = max(max_normal, rms(psi[:, 2]))
        now_local = rms(overlap(psi, chi))
        max_local = max(max_local, now_local)
        if first is None:
            first = now_local
    return {
        "dt": dt, "matter": psi_amp, "light": light_amp, "control": control,
        "initial_normal_force_rms": rms(ap[:, 2]),
        "initial_formula_error": rms(ap[:, 2] - expected) if control == "parallel" else None,
        "maximum_normal_rms": max_normal, "initial_overlap_rms": local0,
        "previous_overlap_rms": prev_local0, "first_step_overlap_rms": first,
        "maximum_overlap_rms": max_local,
    }


def matched_axial_frame(rapidity, dt=1/512):
    # These two positive frequency carriers are matched using their
    # continuum reference data. The driven normal output has no assumed
    # transformation law. Only sample at the central lattice site.
    c = np.sqrt(12)
    k_matter, k_light = 2 * np.pi / 32, 2 * np.pi / 64
    w_matter = np.sqrt(CHI0**2 + (c * k_matter)**2)
    k_matter = np.cosh(rapidity) * k_matter + np.sinh(rapidity) * w_matter / c
    k_light *= np.exp(rapidity)
    # The pinned z boost swaps spinor entries 0 and 2. The inverse
    # position readout uses their difference, giving the factor below.
    matter_amp = 0.1 * np.exp(-rapidity / 2)
    cells = 512
    center = cells // 2
    x = np.arange(cells) - center
    psi = np.zeros((cells, 3), dtype=np.complex128)
    chi = psi.copy()
    psi[:, 0] = matter_amp * np.exp(1j * k_matter * x)
    chi[:, 0] = 0.2 * np.exp(1j * k_light * x)
    chi[:, 2] = CHI0
    psi_prev, chi_prev = psi.copy(), chi.copy()
    psi_prev[:, 0] *= np.exp(1j * phase_increment(k_matter, CHI0, dt))
    chi_prev[:, 0] *= np.exp(1j * phase_increment(k_light, 0, dt))
    force = acceleration(psi, chi)[0][center, 2]
    predicted = 2 * 0.2 * matter_amp * 12 * (1 - np.cos(k_matter)) / CHI0
    assert abs(force - predicted) < 1e-12
    steps = round(0.2 / dt)
    assert steps < cells // 2  # The periodic seam cannot reach the center.
    peak = 0.0
    for _ in range(steps):
        ap, ac = acceleration(psi, chi)
        psi_prev, psi = psi, 2 * psi - psi_prev + dt**2 * ap
        chi_prev, chi = chi, 2 * chi - chi_prev + dt**2 * ac
        peak = max(peak, abs(psi[center, 2]))
    return {"rapidity": rapidity, "k_matter": k_matter, "k_light": k_light,
            "central_normal_force": abs(force), "central_normal_peak": peak}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Optional JSON receipt path")
    args = parser.parse_args()
    coarse = run(1/256, 0.1, 0.2)
    fine = run(1/512, 0.1, 0.2)
    weak_light = run(1/512, 0.1, 0.1)
    weak_matter = run(1/512, 0.05, 0.2)
    controls = [run(1/512, 0.1, 0),
                run(1/512, 0, 0.2),
                run(1/512, 0.1, 0.2, "orthogonal"),
                run(1/512, 0.1, 0.2, "local_transverse")]
    local_coarse = run(1/256, 0.1, 0.2, "local_transverse")
    assert coarse["initial_formula_error"] < 1e-13
    assert fine["initial_formula_error"] < 1e-13
    assert fine["initial_normal_force_rms"] > 1e-6
    assert abs(coarse["maximum_normal_rms"] / fine["maximum_normal_rms"] - 1) < 0.005
    for weak in (weak_light, weak_matter):
        assert abs(weak["initial_normal_force_rms"] / fine["initial_normal_force_rms"] - 0.5) < 1e-10
    for control in controls[:3]:
        assert control["maximum_normal_rms"] < 1e-13
    assert controls[3]["initial_overlap_rms"] < 1e-13
    assert controls[3]["previous_overlap_rms"] < 1e-13
    assert controls[3]["first_step_overlap_rms"] > 1e-9
    assert abs(local_coarse["first_step_overlap_rms"]
               / controls[3]["first_step_overlap_rms"] - 4) < 0.02
    matched_frames = [matched_axial_frame(eta) for eta in (0.0, 0.02, -0.02)]
    assert all(sample["central_normal_peak"] > 1e-7 for sample in matched_frames)
    result = {"duration_native": 4, "axial_cells": 128, "wavelengths": [32, 64],
              "full_c19_axial_rms_mismatch": audit_axial_restriction(),
              "matched_frame_controls": matched_frames,
              "runs": [coarse, fine, weak_light, weak_matter, *controls, local_coarse]}
    report = json.dumps(result, indent=2)
    if args.output:
        from pathlib import Path
        Path(args.output).write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
