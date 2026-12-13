"""Rotate a Stage 6 clock, fringe ruler, and coherent optical receiver on V3.7."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from itertools import product
import json
from math import comb
from pathlib import Path

import numpy as np

from aligned_interaction import CHI0, acceleration
from fringe_ranging import DIRECTIONS, ticks
from moving_clock import planar_stencil
from verify_massive_wave_bound import c19_transport


WAVE_NUMBERS = (0.45, 0.225, 0.1125)
MOMENTA = (0.0, 0.45, -0.45)
CLOCK_STRENGTH = 8e-5
LIGHT_STRENGTH = 4e-5
CLOCK_WIDTH = 22
REFERENCE_POSITION = -176
DURATION = 20
SAMPLE_PERIOD = 1 / 16
QUALIFIED_STRENGTH = 0.125
AMPLITUDE_CONTROL = 0.0625
BASE_STEP = 1 / 128
BASE_BOX = 768
HOLDOUT_BOX = 1152
ROTATION_TOLERANCE = 0.15
RADIUS = 7
POLYNOMIAL_WEIGHTS = np.array([(-1)**j * comb(2 * RADIUS, j)
                               for j in range(2 * RADIUS + 1)])


@dataclass(frozen=True)
class Setup:
    orientation: str
    wave_number: float
    momentum: float
    sign: int
    step: float = BASE_STEP
    box: int = BASE_BOX
    strength: float = QUALIFIED_STRENGTH
    dark: bool = False


def phase_increment(symbol, mass, step):
    return 2 * np.arcsin(step * np.sqrt(mass**2 + symbol) / 2)


def native_light_phase(setup: Setup) -> float:
    direction = np.array(DIRECTIONS[setup.orientation])
    k = tuple(setup.wave_number * direction / np.linalg.norm(direction))
    return float(phase_increment(c19_transport(k), 0, setup.step))


def expected_count_ratio(setup: Setup) -> float:
    return native_light_phase(setup) / phase_increment(0, CHI0, setup.step)


def expected_split(k: float, dt: float) -> float:
    a = expected_count_ratio(Setup("axis", k, 0, 1, dt))
    b = expected_count_ratio(Setup("diagonal", k, 0, 1, dt))
    return b*b - a*a


def center_of_clock(grid, data, guess):
    aperture = abs(grid - guess) < 3.5 * CLOCK_WIDTH
    weight = abs(data[aperture])**2
    return float(np.dot(grid[aperture], weight) / weight.sum())


def interpolation_window(grid, location):
    fraction = (location - grid[0]) / (grid[1] - grid[0])
    center = round(fraction)
    return np.arange(center - RADIUS, center + RADIUS + 1), fraction


def interpolate(samples, indices, at):
    offsets = at - indices
    if min(abs(offsets)) < 1e-12:
        return samples[np.argmin(abs(offsets))]
    weights = POLYNOMIAL_WEIGHTS / offsets
    return np.dot(weights, samples) / weights.sum()


def ruler_readout(grid, intensity, center):
    # I(x) is a constant plus the counterpropagating carriers' fringe harmonic.
    # The sample difference removes the constant before estimating the pitch.
    aperture = abs(grid) < 68
    x = grid[aperture]
    values = intensity[aperture] / max(intensity[aperture])
    differences = np.diff(values)
    middle = differences[1:-1]
    cosine = np.dot(middle, differences[:-2] + differences[2:]) / (2 * np.dot(middle, middle))
    pitch = np.arccos(cosine) / (grid[1] - grid[0])
    coefficients, _, _, _ = np.linalg.lstsq(
        np.column_stack((np.ones_like(x), np.cos(pitch*x), np.sin(pitch*x))), values, rcond=None)
    offset, real, imag = coefficients
    contrast = np.hypot(real, imag) / offset
    origin_phase = np.arctan2(imag, real)
    return (pitch*center - origin_phase)/(2*np.pi), pitch, contrast


def prepare(setup, grid, symbol):
    psi = np.zeros((grid.size, 3), complex)
    chi = np.zeros_like(psi)
    previous_psi, previous_chi = psi.copy(), chi.copy()
    chi[:, 2] = previous_chi[:, 2] = CHI0
    strength = setup.strength * CLOCK_STRENGTH
    psi[:, 0] = strength * (
        np.exp(-0.5 * (grid/CLOCK_WIDTH)**2 + 1j*setup.momentum*grid) +
        np.exp(-0.5 * ((grid - REFERENCE_POSITION)/CLOCK_WIDTH)**2))
    previous_psi[:, 0] = np.fft.ifft(np.fft.fft(psi[:, 0]) *
                                     np.exp(1j*phase_increment(symbol, CHI0, setup.step)))
    psi[:, 1] = strength*np.cos(setup.wave_number*grid/2)
    ruler_phase = native_light_phase(Setup(setup.orientation, setup.wave_number/2, 0, 1, setup.step))
    ruler_transport = (2*np.sin(ruler_phase/2)/setup.step)**2
    previous_psi[:, 1] = psi[:, 1]*np.exp(1j*phase_increment(ruler_transport, CHI0, setup.step))
    if not setup.dark:
        chi[:, 0] = setup.strength*LIGHT_STRENGTH*np.exp(1j*setup.sign*setup.wave_number*grid)
        previous_chi[:, 0] = chi[:, 0]*np.exp(1j*native_light_phase(setup))
    return previous_psi, psi, previous_chi, chi


def material_record(psi, chi, force, difference, indices, at):
    onsite = np.sum(abs(psi[indices])**2 + abs(chi[indices])**2, axis=1)
    aligned = force[indices, 2] + onsite*psi[indices, 2]
    basis = 2/CHI0**2 * difference(chi[:, 2]*psi[:, 0])[indices]
    assert min(abs(basis)) > 1e-12
    optical = np.conj(aligned/basis)
    return interpolate(optical, indices, at), optical, float(max(abs(aligned)))


def read_layer(grid, setup, psi, chi, force, difference, center, reference):
    center = center_of_clock(grid, psi[:, 0], center)
    reference = center_of_clock(grid, psi[:, 0], reference)
    window, at = interpolation_window(grid, center)
    reference_window, ref_at = interpolation_window(grid, reference)
    clock = interpolate(psi[window, 0], window, at)
    rest_clock = interpolate(psi[reference_window, 0], reference_window, ref_at)
    fringe, pitch, contrast = ruler_readout(grid, abs(psi[:, 1])**2, center)
    optical, spatial, force_peak = material_record(psi, chi, force, difference, window, at)
    material_pitch = np.angle(np.vdot(spatial[:-1], spatial[1:])) / (grid[1] - grid[0])
    return center, reference, (clock, rest_clock, fringe, optical,
                               material_pitch/pitch, contrast, force_peak)


def wave_history(setup: Setup):
    cell_width = 1 / np.linalg.norm(DIRECTIONS[setup.orientation])
    size = round(setup.box/cell_width)
    grid = cell_width*(np.arange(size)-size//2)
    k = 2*np.pi*np.fft.fftfreq(size)
    difference, symbol = planar_stencil(DIRECTIONS[setup.orientation], k)
    previous_psi, psi, previous_chi, chi = prepare(setup, grid, symbol)
    sample_stride = round(SAMPLE_PERIOD/setup.step)
    center, reference = 0.0, float(REFERENCE_POSITION)
    samples = []
    for index in range(round(DURATION/setup.step)+1):
        force, chi_force = acceleration(psi, chi, difference)
        following_psi = 2*psi - previous_psi + setup.step**2 * force
        following_chi = 2*chi - previous_chi + setup.step**2 * chi_force
        if index % sample_stride == 0:
            center, reference, sample = read_layer(
                grid, setup, psi, chi, force, difference, center, reference)
            samples.append(sample)
        previous_psi, psi = psi, following_psi
        previous_chi, chi = chi, following_chi
    return np.asarray(samples)


def fit(sweep: np.ndarray, setup: Setup) -> dict:
    # Discard the first four native units. The fit's independent variables are
    # recorded clock cycles and fringe crossings.
    sweep = sweep[round(4/SAMPLE_PERIOD):]
    local, reference = (ticks(sweep[:, column]) for column in (0, 1))
    fringe = sweep[:, 2].real
    fringe = fringe - fringe[0]
    wave_per_fringe = sweep[:, 4].real
    result = dict(
        setup=asdict(setup),
        maximum_aligned_force=float(sweep[:, 6].real.max()),
        minimum_fringe_contrast=float(sweep[:, 5].real.min()),
        fringes_per_reference_cycle=float(np.polyfit(reference, fringe, 1)[0]),
        receiver_clock_per_reference_cycle=float(np.polyfit(reference, local, 1)[0]),
        reference_cycles_over_fit=float(reference[-1]),
    )
    if setup.dark:
        return result
    optical = ticks(sweep[:, 3])
    average_pitch = np.median(wave_per_fringe)
    corrected = optical + average_pitch*fringe
    rate, intercept = np.polyfit(reference, corrected, 1)
    result.update(
        signed_waves_per_fringe=float(average_pitch),
        relative_pitch_error=float(max(abs(wave_per_fringe - setup.sign))),
        raw_optical_per_receiver_cycle=float(np.polyfit(local, optical, 1)[0]),
        corrected_optical_per_reference_cycle=float(rate),
        corrected_phase_line_error=float(max(abs(corrected - rate*reference - intercept))),
        ideal_optical_per_reference_cycle=expected_count_ratio(setup),
    )
    return result


def suite():
    for orientation, k, momentum, sign in product(DIRECTIONS, WAVE_NUMBERS, MOMENTA, (-1, 1)):
        yield Setup(orientation, k, momentum, sign)
    for orientation, k, momentum, sign in product(DIRECTIONS, WAVE_NUMBERS, (0.0, 0.45), (-1, 1)):
        yield Setup(orientation, k, momentum, sign, BASE_STEP/2)
    for orientation, momentum, sign in product(DIRECTIONS, (0.0, 0.45), (-1, 1)):
        yield Setup(orientation, WAVE_NUMBERS[-1], momentum, sign, strength=AMPLITUDE_CONTROL)
        yield Setup(orientation, WAVE_NUMBERS[-1], momentum, sign, box=HOLDOUT_BOX)
    for orientation, momentum in product(DIRECTIONS, (0.0, 0.45)):
        yield Setup(orientation, WAVE_NUMBERS[-1], momentum, 1, dark=True)


def summarize(rows):
    pairs = {}
    for row in rows:
        setup = row["setup"]
        if setup["dark"]:
            continue
        key = tuple(setup[k] for k in ("wave_number", "momentum", "sign", "step", "box", "strength"))
        pairs.setdefault(key, {})[setup["orientation"]] = row
    results = []
    for (k, momentum, sign, step, box, strength), pair in pairs.items():
        if len(pair) != 2:
            continue
        axial = pair["axis"]["corrected_optical_per_reference_cycle"]
        diagonal = pair["diagonal"]["corrected_optical_per_reference_cycle"]
        prediction = expected_split(k, step)
        observed = diagonal**2 - axial**2
        pitch_error = max(case["relative_pitch_error"] for case in pair.values())
        fractional_split = prediction / (diagonal**2 + axial**2)
        record = dict(
            wave_number=k, momentum=momentum, sign=sign, step=step, box=box,
            strength=strength, squared_clock_ratio_split=observed, predicted_split=prediction,
            relative_split_error=abs(observed/prediction - 1),
            fractional_split=observed/(diagonal**2+axial**2), pitch_error=pitch_error,
            pitch_budget=ROTATION_TOLERANCE*fractional_split,
        )
        # A bias between the two rest clocks could imitate an optical split.
        record["reference_clock_direction_bias"] = abs(
            pair["diagonal"]["reference_cycles_over_fit"] /
            pair["axis"]["reference_cycles_over_fit"] - 1
        )
        record["passed"] = bool(
            observed > 0 and record["relative_split_error"] <= ROTATION_TOLERANCE
            and pitch_error <= record["pitch_budget"]
            and record["reference_clock_direction_bias"] <= record["pitch_budget"]
        )
        results.append(record)
    return results


def motion_controls(rows):
    def key(setup):
        return tuple(setup[name] for name in ("orientation", "wave_number", "sign",
                                            "step", "box", "strength"))

    rest = {key(row["setup"]): row for row in rows if not row["setup"]["dark"]
            and row["setup"]["momentum"] == 0}
    results = []
    for row in rows:
        setup = row["setup"]
        if setup["dark"] or setup["momentum"] == 0 or key(setup) not in rest:
            continue
        baseline = rest[key(setup)]
        motion_residual = abs(row["corrected_optical_per_reference_cycle"] -
                              baseline["corrected_optical_per_reference_cycle"])
        k, step = setup["wave_number"], setup["step"]
        rates = [expected_count_ratio(Setup(orientation, k, 0, 1, step)) for orientation in DIRECTIONS]
        relative = motion_residual / abs(rates[1] - rates[0])
        results.append({"setup": setup, "corrected_rate_residual": motion_residual,
                        "relative_to_predicted_rotation_rate_split": relative,
                        "passed": bool(relative <= ROTATION_TOLERANCE)})
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--probe", action="store_true", help="Check the shortest signal pair first")
    args = parser.parse_args()
    cases = (Setup(direction, WAVE_NUMBERS[-1], 0.45, 1, strength=strength)
             for direction, strength in product(DIRECTIONS, (1.0, 0.5, 0.125))) if args.probe else suite()
    rows = []
    for setup in cases:
        row = fit(wave_history(setup), setup)
        rows.append(row)
        print(json.dumps(row), flush=True)
    comparisons = summarize(rows)
    motion = motion_controls(rows)
    maximum_dark = max((row["maximum_aligned_force"] for row in rows if row["setup"]["dark"]), default=0)
    minimum_lit = min(row["maximum_aligned_force"] for row in rows if not row["setup"]["dark"])
    passed = (all(row["passed"] for row in comparisons + motion) and
              maximum_dark < 0.001*minimum_lit and
              all(row["minimum_fringe_contrast"] > 0.95 for row in rows))
    result = {"histories": rows, "comparisons": comparisons, "motion_controls": motion,
              "maximum_dark_force": maximum_dark,
              "minimum_lit_force": minimum_lit, "passed": passed}
    for row in comparisons:
        print(json.dumps(row))
    print(f"{len(rows)} full histories, {len(comparisons)} rotation comparisons, "
          f"{len(motion)} motion controls, passed={passed}")
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
