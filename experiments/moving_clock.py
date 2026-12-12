"""Track a V3.7 phase record and test native reception and emission."""

import argparse
from collections import Counter
import itertools
import json
from pathlib import Path

import numpy as np

from aligned_interaction import CHI0, acceleration, rms


def planar_stencil(direction, k):
    weights = Counter()
    for n in itertools.product((-1, 0, 1), repeat=3):
        nonzero = sum(q != 0 for q in n)
        shift = sum(a * b for a, b in zip(n, direction))
        if nonzero in (1, 2) and shift:
            weights[shift] += 3 - nonzero

    def difference(y):
        return sum(w * (y - np.roll(y, n, axis=0)) for n, w in weights.items())

    symbol = 2 * sum(w * (1 - np.cos(n * k)) for n, w in weights.items())
    return difference, symbol


def run(direction, momentum, dt, kind="clock", size=512, duration=24.0, clock_amplitude=0.05):
    i = np.arange(size)
    center = size // 2
    spatial_unit = 1 / np.linalg.norm(direction)
    k = 2 * np.pi * np.fft.fftfreq(size)
    difference, symbol = planar_stencil(direction, k)

    def layers(origin, width, carrier, amplitude, mass, spatial_symbol, real=False):
        seed = amplitude * np.exp(-0.5 * ((i - origin) / width)**2) * np.exp(1j * carrier * (i-origin))
        theta = 2 * np.arcsin(dt * np.sqrt(mass**2 + spatial_symbol) / 2)
        previous = np.fft.ifft(np.exp(1j * theta) * np.fft.fft(seed))
        return (seed.real, previous.real) if real else (seed, previous)

    psi = np.zeros((size, 3), dtype=complex)
    chi = psi.copy()
    psi_prev, chi_prev = psi.copy(), chi.copy()
    psi[:, 0], psi_prev[:, 0] = layers(center, 20/spatial_unit, momentum*spatial_unit,
                                      clock_amplitude, CHI0, symbol, real=True)
    chi[:, 2] = chi_prev[:, 2] = CHI0
    if kind in ("receiver", "receiver_orthogonal"):
        polarization = int(kind == "receiver_orthogonal")
        chi[:, polarization], chi_prev[:, polarization] = layers(
            center-80/spatial_unit, 12/spatial_unit, 0.3*spatial_unit, 0.1, 0, symbol)
    if kind == "emitter":
        # Use an aligned source with a matched initial envelope. Its
        # native flat dispersion is used for the preceding time layer.
        psi[:, 2], psi_prev[:, 2] = layers(center, 20/spatial_unit, momentum*spatial_unit,
                                          0.05, CHI0, np.zeros_like(symbol), real=True)

    times, centers, phases, widths, detector, illumination, aligned_centers = ([] for _ in range(7))
    maximum_transverse = maximum_remote = 0.0
    minimum_clock_chi = CHI0
    rest_slope = np.sin(2 * np.arcsin(dt * CHI0 / 2)) / dt
    window = abs((i-center)*spatial_unit) < 120
    outside = abs((i-center)*spatial_unit) > 50
    steps = round(duration / dt)
    stride = max(1, round(0.05/dt))
    for n in range(steps+1):
        ap, ac = acceleration(psi, chi, difference)
        pn = 2*psi-psi_prev+dt**2*ap
        cn = 2*chi-chi_prev+dt**2*ac
        if n % stride == 0:
            # Integer time position and centered velocity are both native.
            # Use their two quadratures to locate and read the moving record.
            velocity = (pn-psi_prev)/(2*dt)
            quadrature = psi[:, 0].real + 1j * velocity[:, 0].real/rest_slope
            w = abs(quadrature)**2 * window
            location = np.dot(i, w) / np.sum(w)
            # Interpolate the measured complex quadrature near the centroid.
            peak = (np.interp(location, i, quadrature.real)
                    + 1j*np.interp(location, i, quadrature.imag))
            region = abs((i-location)*spatial_unit) < 20
            minimum_clock_chi = min(minimum_clock_chi, float(abs(chi[region, 2]).min()))
            times.append(n*dt)
            centers.append(location*spatial_unit)
            phases.append(np.angle(peak))
            widths.append(np.sqrt(np.dot(((i-location)*spatial_unit)**2, w)/np.sum(w)))
            detector.append(rms(psi[region, 2]))
            illumination.append(rms(chi[region, :2]))
            wa = (psi[:, 2].real**2 + abs(velocity[:, 2]/rest_slope)**2)*window
            if wa.sum() > 1e-20:
                aligned_centers.append(np.dot(i, wa)/np.sum(wa)*spatial_unit)
            maximum_transverse = max(maximum_transverse, rms(chi[:, :2]))
            maximum_remote = max(maximum_remote, rms(chi[outside, :2]))
        psi_prev, psi = psi, pn
        chi_prev, chi = chi, cn
    fit = np.polyfit(times, centers, 1)
    clock = -float(np.polyfit(times, np.unwrap(phases), 1)[0])
    return {
        "direction": direction, "momentum": momentum, "dt": dt, "case": kind,
        "clock_amplitude": clock_amplitude, "minimum_clock_chi": minimum_clock_chi,
        "group_velocity": float(fit[0]), "clock_rate": clock,
        "motion_fit_max_residual": float(np.max(abs(np.polyval(fit, times)-centers))),
        "center_travel": float(centers[-1]-centers[0]), "width_change": float(widths[-1]-widths[0]),
        "peak_aligned_receiver": max(detector), "first_aligned_receiver": detector[0],
        "peak_illumination_time": times[int(np.argmax(illumination))],
        "peak_transverse_chi": maximum_transverse, "peak_remote_transverse_chi": maximum_remote,
        "aligned_center_travel": (float(aligned_centers[-1]-aligned_centers[0])
                                  if aligned_centers else None),
    }


def echo_history(dt, momentum, far_clock, separation=80, pulse_width=6, carrier=0.45,
                 ruler=False, clock_amplitude=0.07):
    size = 1024
    grid = np.arange(size)
    # The broad ruler and each recorded receiver window are well away
    # from the periodic seam over the observation interval.
    near = 384
    # Prepare the two components of the ruler by the continuum boost
    # of opposite rest momenta. The boost is used only at preparation.
    gamma = np.sqrt(1 + 12*momentum**2/CHI0**2) if ruler else 1.0
    far = near + separation/gamma
    k = 2*np.pi*np.fft.fftfreq(size)
    diff, symbol = planar_stencil((0, 0, 1), k)

    def sample(center, width, q, amp, mass, real):
        z = amp*np.exp(-((grid-center)/width)**2/2 + 1j*q*(grid-center))
        theta = 2*np.arcsin(dt*np.sqrt(mass**2+symbol)/2)
        previous = np.fft.ifft(np.fft.fft(z)*np.exp(1j*theta))
        return (z.real, previous.real) if real else (z, previous)

    psi = np.zeros((size, 3), complex)
    chi = psi.copy()
    pp, cp = psi.copy(), chi.copy()
    chi[:, 2] = cp[:, 2] = CHI0
    psi[:, 0], pp[:, 0] = sample(near, 11, momentum, clock_amplitude, CHI0, True)
    if far_clock:
        target, previous_target = sample(far, 11, momentum, clock_amplitude, CHI0, True)
        psi[:, 0] += target
        pp[:, 0] += previous_target
    if ruler:
        q = np.pi/separation
        energy = np.sqrt(CHI0**2+12*q*q)
        midpoint = (near+far)/2
        for signed_q in (-q, q):
            carrier_ruler = gamma*signed_q + momentum*energy/CHI0
            wave, previous_wave = sample(midpoint, 160, carrier_ruler, 0.005, CHI0, False)
            phase = np.exp(1j*carrier_ruler*(midpoint-near))
            # Both initial crests are present when the pulse is launched.
            psi[:, 1] += phase*wave
            pp[:, 1] += phase*previous_wave
    chi[:, 0], cp[:, 0] = sample(near-14, pulse_width, carrier, 0.08, 0, False)

    stride = round(0.125/dt)
    log, ruler_log = [], []
    for step in range(round(76/dt)+1):
        ap, ac = acceleration(psi, chi, diff)
        pn, cn = 2*psi-pp+dt**2*ap, 2*chi-cp+dt**2*ac
        if step % stride == 0:
            # Test for a reflected, left moving component independently
            # of a change in the local matter response.
            chi_velocity = (cn[:, 0]-cp[:, 0])/(2*dt)
            chi_gradient = (np.roll(chi[:, 0], -1)-np.roll(chi[:, 0], 1))/2
            backward = chi_velocity + np.sqrt(12)*chi_gradient
            # Center the window on the actual nearby wave, using the
            # matter quadratures and a region excluding the far packet.
            psi_velocity = (pn[:, 0]-pp[:, 0])/(2*dt)
            weight = abs(psi[:, 0])**2 + abs(psi_velocity/CHI0)**2

            def centroid(region):
                return np.dot(grid[region], weight[region])/np.sum(weight[region])

            near_center = centroid(slice(near-25, near+separation//2))
            center = int(round(near_center))
            offsets = np.arange(-12, 13) + center
            flux = -12*np.real(np.conj(chi_velocity)*chi_gradient)
            log.append((step*dt, backward[offsets].copy(), psi[offsets, 2].copy(),
                        float(np.mean(flux[offsets]))))
            if ruler and far_clock:
                far_center = centroid(slice(near+separation//2, near+separation+50))
                marks = abs(psi[:, 1])**2
                near_window = np.arange(center-18, center+19)
                far_window = np.arange(round(far_center)-18, round(far_center)+19)
                near_mark = near_window[np.argmax(marks[near_window])]
                far_mark = far_window[np.argmax(marks[far_window])]
                middle = marks[near_mark:far_mark+1]
                ruler_log.append((float(near_mark-near_center), float(far_mark-far_center),
                                  int(far_mark-near_mark), float(middle.min()/middle.max())))
        pp, psi, cp, chi = psi, pn, chi, cn
    return log, ruler_log


def echo_trial(dt, momentum, separation=80, pulse_width=6, carrier=0.45, ruler=False,
               clock_amplitude=0.07):
    settings = (separation, pulse_width, carrier, ruler, clock_amplitude)
    with_target, ruler_log = echo_history(dt, momentum, True, *settings)
    control, _ = echo_history(dt, momentum, False, *settings)
    t = np.array([a[0] for a in with_target])
    backward = np.array([rms(a[1]-b[1]) for a, b in zip(with_target, control)])
    receiver = np.array([rms(a[2]-b[2]) for a, b in zip(with_target, control)])
    raw_receiver = np.array([rms(a[2]) for a in with_target])
    control_receiver = np.array([rms(b[2]) for b in control])
    flux = np.array([a[3] for a in with_target])
    control_flux = np.array([b[3] for b in control])
    late = (t >= 34) & (t <= 74)
    early = t <= 15
    late_receiver_index = np.flatnonzero(late)[np.argmax(receiver[late])]
    result = {"dt": dt, "momentum": momentum, "separation": separation,
            "clock_amplitude": clock_amplitude,
            "pulse_width": pulse_width, "carrier": carrier,
            "early_matched_backscatter_rms": float(np.max(backward[early])),
            "late_matched_backscatter_rms": float(np.max(backward[late])),
            "late_backscatter_peak_time": float(t[late][np.argmax(backward[late])]),
            "late_receiver_difference_rms": float(receiver[late_receiver_index]),
            "late_receiver_peak_time": float(t[late_receiver_index]),
            "raw_receiver_at_difference_peak": float(raw_receiver[late_receiver_index]),
            "control_receiver_at_difference_peak": float(control_receiver[late_receiver_index]),
            "outbound_flux_peak": float(np.max(flux[early])),
            "late_flux_minimum": float(np.min(flux[late])),
            "late_flux_peak_time": float(t[late][np.argmin(flux[late])]),
            "late_control_flux_minimum": float(np.min(control_flux[late]))}
    if ruler:
        marks = np.asarray(ruler_log)
        result["ruler"] = {"launch_mark_separation": float(marks[0, 2]),
                           "minimum_mark_separation": float(marks[:, 2].min()),
                           "maximum_mark_separation": float(marks[:, 2].max()),
                           "maximum_mark_clock_offset": float(np.max(abs(marks[:, :2]))),
                           "maximum_valley_to_peak_ratio": float(np.max(marks[:, 3]))}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", help="Optional JSON receipt path")
    args = parser.parse_args()
    axis, diagonal = (0, 0, 1), (1, 1, 0)
    clocks = [run(d, p, dt) for dt in (1/128, 1/256) for d in (axis, diagonal)
              for p in (0, 0.45, -0.45)]
    for index in range(0, len(clocks), 3):
        rest = clocks[index]["clock_rate"]
        for case in clocks[index:index+3]:
            case["rate_ratio"] = case["clock_rate"]/rest
            case["sr_target_at_measured_speed"] = float(np.sqrt(1-case["group_velocity"]**2/12))
            case["rate_target_error"] = case["rate_ratio"] - case["sr_target_at_measured_speed"]
    receivers = [run(axis, 0.45, 1/256, kind, duration=45)
                 for kind in ("receiver", "receiver_orthogonal")]
    emitters = [run(axis, 0.45, dt, "emitter") for dt in (1/128, 1/256)]
    weak_clocks = [run(axis, p, 1/256, clock_amplitude=a) for a in (0.005, 0.0025)
                   for p in (0, 0.45)]
    long_emitters = [run(axis, 0.45, 1/256, "emitter", size=1024, duration=72)]
    echoes = [echo_trial(dt, p) for dt, p in ((1/128, 0.45), (1/256, 0.45), (1/256, 0))]
    echoes.append(echo_trial(1/256, 0.45, separation=96))
    echoes.append(echo_trial(1/256, 0.45, separation=96, pulse_width=9, carrier=0.28))
    rulers = [echo_trial(1/256, p, ruler=True, clock_amplitude=a)
              for a in (0.07, 0.005) for p in (0, 0.45)]
    assert max(abs(c["rate_target_error"]) for c in clocks if c["momentum"]) < 0.002
    assert all(c["peak_transverse_chi"] < 1e-12 for c in clocks)
    assert receivers[0]["peak_aligned_receiver"] > 1e-7
    assert receivers[1]["peak_aligned_receiver"] < 1e-12
    assert all(e["peak_transverse_chi"] > 1e-6 for e in emitters)
    assert weak_clocks[2]["minimum_clock_chi"] > weak_clocks[0]["minimum_clock_chi"]
    assert all(e["late_matched_backscatter_rms"] > e["early_matched_backscatter_rms"]
               for e in echoes)
    result = {"clocks": clocks, "weak_clocks": weak_clocks, "receivers": receivers,
              "emitter_repairs": emitters, "long_emitter": long_emitters[0],
              "echo_trials": echoes, "ruler_trials": rulers}
    report = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
