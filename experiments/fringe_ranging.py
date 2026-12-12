"""Measure three echo distances with one live V3.7 interference ruler."""

import argparse
import json
from pathlib import Path

import numpy as np

from aligned_interaction import CHI0, acceleration
from coded_echo import (APERTURE_OFFSET, RECORD_SPACING, average_moments, averaged_coefficients,
                       direction_split, match)
from moving_clock import planar_stencil


PERIOD = 24.0
NEAR = 560.0
DIRECTIONS = {"axis": (0, 0, 1), "diagonal": (1, 1, 0)}


def fringe_marks(x, intensity, origins, period):
    """Read local intensity maxima and the contrast between adjacent marks."""
    spacing = x[1]-x[0]
    brackets = [np.flatnonzero(abs(x-origin) < period/3) for origin in origins]
    indices = [int(b[np.argmax(intensity[b])]) for b in brackets]
    interior = [i != b[0] and i != b[-1] for i, b in zip(indices, brackets)]
    offsets = []
    for i in indices:
        left, peak, right = intensity[i-1:i+2]
        curvature = 2*peak-left-right
        offsets.append(np.clip((right-left)/(2*curvature), -0.5, 0.5) if curvature > 0 else 0)
    positions = x[indices] + spacing*np.asarray(offsets)
    valleys = [float(intensity[a:b+1].min()/min(intensity[a], intensity[b]))
               for a, b in zip(indices, indices[1:])]
    return positions, interior, valleys, indices


def receiver_moments(x, center, basis, force):
    cells = abs(x-center) < 10.5
    local_basis = basis[cells]
    columns = np.column_stack((local_basis, force[cells]))
    apertures = [np.exp(-0.5*((x[cells]-center-offset)/2)**2)
                 for offset in (0, -APERTURE_OFFSET, APERTURE_OFFSET)]
    return [local_basis.conj().T@(a[:, None]*columns) for a in apertures]


def directional_receiver_moments(x, port, basis, force, incoming_carrier, return_carrier):
    apertures = abs(x-port) < 36
    offset = x[apertures]-port
    native = basis[apertures]
    incoming = native*np.exp(-1j*incoming_carrier*offset[:, None])
    returning = native*np.exp(1j*return_carrier*offset[:, None])
    scaled = offset*((incoming_carrier+return_carrier)/(2*2.65))
    # Allow the two envelopes to slope separately. The constant
    # coefficients then identify amplitudes at the actual ruler mark.
    columns = np.column_stack((incoming, returning, incoming*scaled[:, None],
                               returning*scaled[:, None]))
    weight = np.exp(-0.5*scaled**2)
    return columns.conj().T@(weight[:, None]*np.column_stack((columns, force[apertures])))


def run(dt, orientation, momentum, placement, target=True, carrier=0.45, port_offset=1,
        wide_target=False, comoving_probe=False, port_receiver=False):
    # Field components are in a right-handed basis with its third axis
    # along the path. Their norm and cross product are basis covariant.
    direction = DIRECTIONS[orientation]
    h = 1/np.linalg.norm(direction)
    size = round(1680/h)
    x = h*np.arange(size)
    k = 2*np.pi*np.fft.fftfreq(size)
    difference, symbol = planar_stencil(direction, k)
    gamma = np.sqrt(1+12*momentum**2/CHI0**2)
    period = PERIOD/gamma
    mark_labels = np.arange(-1, 9)
    psi = np.zeros((size, 3), complex)
    chi = psi.copy()
    pp, cp = psi.copy(), chi.copy()
    chi[:, 2] = cp[:, 2] = CHI0

    def wave(center, width, q, amplitude):
        y = x-center
        return amplitude*np.exp(-0.5*(y/width)**2+1j*q*y)

    def previous(value, mass):
        theta = 2*np.arcsin(dt*np.sqrt(mass**2+symbol)/2)
        return np.fft.ifft(np.fft.fft(value)*np.exp(1j*theta))

    # Keep the entire ruler preparation identical across placements.
    midpoint = NEAR+3*period
    q = np.pi/PERIOD
    energy = np.sqrt(CHI0**2+12*q*q)
    for signed_q in (-q, q):
        p = gamma*signed_q+momentum*energy/CHI0
        ruler_mode = wave(midpoint, 145, p, 0.001)*np.exp(1j*p*(midpoint-NEAR))
        psi[:, 1] += ruler_mode
        pp[:, 1] += previous(ruler_mode, CHI0)
    initial_marks, _, _, _ = fringe_marks(x, abs(psi[:, 1])**2, NEAR+mark_labels*period, period)
    front = initial_marks[placement+1]
    clock = wave(initial_marks[1], 11, momentum, 0.005)
    psi[:, 0], pp[:, 0] = clock.real, previous(clock, CHI0).real
    if port_receiver:
        sensor_center = initial_marks[placement+1-port_offset]
        if port_offset == 3:
            sensor_q = 0.32
            energy = np.sqrt(CHI0**2+12*sensor_q**2)
            detector = sum(wave(sensor_center, 17, gamma*q+momentum*energy/CHI0, 0.0005/np.sqrt(2))
                           for q in (-sensor_q, sensor_q))
        else:
            detector = wave(sensor_center, 17, momentum, 0.002)
        psi[:, 0] += detector.real
        pp[:, 0] += previous(detector, CHI0).real
    if target:
        energy = np.sqrt(CHI0**2+12*carrier**2)
        width = 19 if wide_target else 13
        grating = sum(wave(front, width, gamma*q+momentum*energy/CHI0, 0.005/np.sqrt(2))
                      for q in (-carrier, carrier))
        psi[:, 0] += grating
        pp[:, 0] += previous(grating, CHI0)
    boost = gamma+np.sqrt(12)*momentum/CHI0 if comoving_probe else 1
    pulse = wave(NEAR-44, (13 if carrier >= 0.4 else 17)/boost, boost*carrier, 0.04)
    chi[:, 0], cp[:, 0] = pulse, previous(pulse, 0)

    stride = round(RECORD_SPACING/dt)
    center = initial_marks[1]
    moments, port_moments, records, ruler_diagnostics = [], [], [], []
    duration = 145 if port_offset == 3 else 130
    for step in range(round(duration/dt)+1):
        ap, ac = acceleration(psi, chi, difference)
        pn, cn = 2*psi-pp+dt*dt*ap, 2*chi-cp+dt*dt*ac
        if step % stride == 0:
            region = abs(x-center) < 27
            quadrature = psi[region, 0].real+1j*(pn[region, 0]-pp[region, 0]).real/(2*dt*CHI0)
            weight = abs(quadrature)**2
            center = np.dot(x[region], weight)/weight.sum()
            intensity = abs(psi[:, 1])**2
            marks, interior, valleys, cells_at_marks = fringe_marks(x, intensity,
                                                                   center+mark_labels*period, period)
            port_index = placement+1-port_offset
            near_mark, port = marks[1], marks[port_index]
            center_label = np.interp(center, marks[:3], mark_labels[:3])
            span = intensity[cells_at_marks[1]:cells_at_marks[port_index]+1]
            dark = span < 0.4*np.min(intensity[cells_at_marks[1:port_index+1]])
            count = int(np.count_nonzero(dark[1:] & ~dark[:-1]))
            near_clock, port_clock = np.interp((near_mark, port), x, psi[:, 1])

            density = np.sum(abs(psi)**2+abs(chi)**2, axis=1)
            force = ap[:, 2]+density*psi[:, 2]
            basis = 2/CHI0**2*difference(chi[:, 2, None]*psi[:, :2])
            moments.append(receiver_moments(x, center, basis, force))
            if port_receiver:
                port_moments.append(directional_receiver_moments(x, port, basis, force, boost*carrier,
                                                                   (2*gamma-boost)*carrier))

            light = chi[:, 0]
            left = np.interp(port-h, x, light)
            right = np.interp(port+h, x, light)
            derivative = np.interp(port, x, (cn[:, 0]-cp[:, 0])/(2*dt))
            gradient = (right-left)/(2*h)
            port_left, port_right = np.interp((port-APERTURE_OFFSET, port+APERTURE_OFFSET), x, light)
            local = abs(x-port) < 37
            offset = x[local]-port
            width = 2.65/carrier
            mask = np.exp(-0.5*(offset/width)**2)
            rightward = np.dot(mask*np.exp(-1j*carrier*offset), light[local])/mask.sum()
            leftward = np.dot(mask*np.exp(1j*carrier*offset), light[local])/mask.sum()
            records.append((near_clock, port_clock, derivative-np.sqrt(12)*gradient,
                            derivative+np.sqrt(12)*gradient, center_label, center,
                            port_left, port_right, port, count, rightward, leftward))
            intervals = np.diff(marks[1:port_index+1])
            length_variation = np.ptp(intervals)/np.mean(intervals)
            ruler_diagnostics.append((all(interior[1:port_index+1]), max(valleys[1:port_index]),
                                      length_variation))
        pp, psi, cp, chi = psi, pn, chi, cn
    sensor = averaged_coefficients(port_moments, 8) if port_receiver else None
    return np.asarray(records), average_moments(moments, 2), np.asarray(ruler_diagnostics), sensor


def ticks(phase):
    t = -np.unwrap(np.angle(phase))/(2*np.pi)
    return t-t[0]


def packet_spectrum(t, signal, event, frequencies, half_width=24):
    """Measure the phase of a single recorded packet on its local clock."""
    select = abs(t-event) < half_width
    times = t[select]
    window = (1+np.cos(np.pi*(times-event)/half_width))/2
    return np.trapezoid((window*signal[select])[None, :]
                        * np.exp(2j*np.pi*frequencies[:, None]*times), times, axis=1)


def spectral_delay(near, port, near_in, near_out, port_in, port_out, echo, mirror, frequency):
    """Cancel the reflector's complex response before measuring travel time."""
    f = np.linspace(frequency-0.004, frequency+0.004, 33)
    spectra = [packet_spectrum(t, value, event, f) for t, value, event in (
        (near, near_in, echo["launch_ticks"]), (near, near_out, echo["peak_ticks"]),
        (port, port_in, mirror["launch_ticks"]), (port, port_out, mirror["peak_ticks"]))]
    a, b, c, d = spectra
    product = b*c*np.conj(a*d)
    phase = np.unwrap(np.angle(product))/(2*np.pi)
    slope, intercept = np.polyfit(f-frequency, phase, 1)
    return {"cycles": float(slope), "phase_fit_residual_cycles": float(np.max(abs(
                phase-(intercept+slope*(f-frequency))))), "band_center": frequency}


def trial(dt, orientation, momentum, placement, target=True, carrier=0.45, port_offset=1,
          wide_target=False, comoving_probe=False, port_receiver=False):
    records, receiver, ruler, sensor = run(dt, orientation, momentum, placement, target, carrier,
                                           port_offset, wide_target, comoving_probe, port_receiver)
    near, port = (ticks(records[:, j]) for j in (0, 1))
    step_near, step_port = np.diff(near), np.diff(port)
    if min(step_near.min(), step_port.min()) <= 0:
        return {"placement": placement, "clock_failure": True,
                "minimum_near_cycle_step": float(step_near.min()),
                "minimum_port_cycle_step": float(step_port.min()),
                "minimum_near_step_chart_time": float(np.argmin(step_near)*RECORD_SPACING),
                "minimum_port_step_chart_time": float(np.argmin(step_port)*RECORD_SPACING)}
    speed = np.sqrt(12)
    local_return = (np.gradient(receiver[:, 0], RECORD_SPACING)
                    + speed*(receiver[:, 2]-receiver[:, 1])/(2*APERTURE_OFFSET))
    echo = match(near, local_return, receiver[:, 0], guard=7)
    chart_time = RECORD_SPACING*np.arange(len(near))
    port_velocity = np.polyfit(chart_time, records[:, 8].real, 1)[0]
    incoming = records[:, 10]
    reflected = records[:, 11]
    # Leave the measured incoming wave and its trailing edge behind.
    # A second guard tests whether the putative return follows the gate.
    guard = {1: 4, 2: 5.75, 3: 8}[port_offset]
    mirror = match(port, reflected, incoming, guard=guard, window=9, launch_fraction=0.7)
    mirror_alt = match(port, reflected, incoming, guard=guard+0.5, window=9, launch_fraction=0.7)
    local_check = match(port, records[:, 3], records[:, 2], guard=guard, window=9, launch_fraction=0.7)
    split_in = direction_split(records[:, 7], records[:, 6], -port_velocity, dt, DIRECTIONS[orientation])
    split_out = direction_split(records[:, 6], records[:, 7], port_velocity, dt, DIRECTIONS[orientation])
    split_check = match(port, split_out, split_in, guard=guard, window=9, launch_fraction=0.7)
    events = echo["launch_ticks"], echo["peak_ticks"]
    region = (near >= events[0]) & (near <= events[1])
    near_offsets = np.interp(events, near, records[:, 4].real)
    counts = [int(records[np.argmin(abs(near-event)), 9].real) for event in events]
    path = sum(counts)-float(near_offsets.sum())
    travel = echo["delay_ticks"]-mirror["delay_ticks"]
    # Record the frequency at the outgoing event in waves per ruler-clock cycle.
    phase = ticks(receiver[:, 0])
    outgoing = abs(near-events[0]) < 6
    optical_ratio = float(np.polyfit(near[outgoing], phase[outgoing], 1)[0])
    spectral = spectral_delay(near, port, receiver[:, 0], local_return, incoming, reflected,
                              echo, mirror, optical_ratio)
    if sensor is not None:
        # The wider matter aperture includes more of the outgoing tail.
        # Test a later gate as well when selecting a local return.
        sensor_guard = 9 if port_offset == 3 else 7.5
        sensor_echo = match(port, sensor[:, 2], sensor[:, 0], guard=sensor_guard, window=9, launch_fraction=0.7)
        sensor_alt = match(port, sensor[:, 2], sensor[:, 0], guard=sensor_guard+0.5, window=9, launch_fraction=0.7)
        matter_spectral = spectral_delay(near, port, receiver[:, 0], local_return, sensor[:, 0], sensor[:, 2],
                                         echo, sensor_echo, optical_ratio)
    else:
        sensor_echo, sensor_alt, matter_spectral = None, None, None
    return {"dt": dt, "orientation": orientation, "momentum": momentum, "placement": placement,
            "target": target, "carrier": carrier, "port_offset": port_offset,
            "comoving_probe": comoving_probe, "wide_target": wide_target,
            "echo": echo, "mirror_port": mirror, "mirror_longer_guard": mirror_alt,
            "mirror_characteristic": local_check,
            "mirror_spectral_split_check": split_check,
            "mirror_matter_receiver": sensor_echo,
            "mirror_matter_longer_guard": sensor_alt,
            "spectral_propagation": spectral,
            "matter_spectral_propagation": matter_spectral,
            "path_fringe_intervals": path, "corrected_cycles": travel,
            "outbound_and_return_fringe_counts": counts,
            "fringe_count_stable": bool((records[region, 9].real == counts[0]).all()),
            "clock_cycle_ratio": float(np.polyfit(near[region], port[region], 1)[0]),
            "near_marks_registered": bool(ruler[region, 0].all()),
            "maximum_fringe_valley_ratio": float(ruler[region, 1].max()),
            "maximum_relative_interval_spread": float(ruler[region, 2].max()),
            "departure_optical_cycles_per_tick": optical_ratio,
            "chart_clock_rate": float(np.polyfit(chart_time[region], near[region], 1)[0]),
            "chart_observer_speed": float(np.polyfit(chart_time[region], records[region, 5].real, 1)[0])}


def held_out(rows):
    a, b, c = rows
    if any("clock_failure" in row for row in rows):
        return None
    path = lambda row: row["path_fringe_intervals"]
    time = lambda row: row["corrected_cycles"]
    cycles_per_interval = (time(b)-time(a))/(path(b)-path(a))
    predicted = time(a) + cycles_per_interval*(path(c)-path(a))
    spectral = lambda row: row["spectral_propagation"]["cycles"]
    spectral_slope = (spectral(b)-spectral(a))/(path(b)-path(a))
    spectral_prediction = spectral(a)+spectral_slope*(path(c)-path(a))
    result = {"cycles_per_fringe_interval": cycles_per_interval,
            "predicted_third_corrected_cycles": predicted,
            "third_corrected_cycle_error": time(c)-predicted,
            "spectral_cycles_per_fringe_interval": spectral_slope,
            "third_spectral_cycle_error": spectral(c)-spectral_prediction,
            "third_raw_cycle_error": (c["echo"]["delay_ticks"]-2*b["echo"]["delay_ticks"]
                                      + a["echo"]["delay_ticks"])}
    if a["mirror_matter_receiver"] is not None:
        corrected = lambda row: row["echo"]["delay_ticks"]-row["mirror_matter_receiver"]["delay_ticks"]
        matter_spectrum = lambda row: row["matter_spectral_propagation"]["cycles"]
        for method, measure in (("matter_lag", corrected), ("matter_phase", matter_spectrum)):
            slope = (measure(b)-measure(a))/(path(b)-path(a))
            result[method] = {"cycles_per_fringe_interval": slope,
                              "third_cycle_error": measure(c)-(measure(a)+slope*(path(c)-path(a)))}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orientation", choices=DIRECTIONS, default="axis")
    parser.add_argument("--momentum", type=float, default=0.45)
    parser.add_argument("--carrier", type=float, default=0.45)
    parser.add_argument("--fine", action="store_true")
    parser.add_argument("--wide-target", action="store_true")
    parser.add_argument("--comoving-probe", action="store_true")
    parser.add_argument("--port-receiver", action="store_true")
    parser.add_argument("--controls-only", action="store_true")
    parser.add_argument("--port-offset", type=int, choices=(1, 2, 3), default=1)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    dt = 1/256 if args.fine else 1/128
    distance = 6 if args.port_offset == 3 else 4
    placements = range(distance, distance+3)
    cases = [(n, False) for n in placements] if args.controls_only else (
        [(n, True) for n in placements] + [(distance+1, False)])
    rows = [trial(dt, args.orientation, args.momentum, n, target, args.carrier,
                  args.port_offset, args.wide_target, args.comoving_probe, args.port_receiver)
            for n, target in cases]
    result = {"trials": rows, "held_out": None if args.controls_only else held_out(rows[:3])}
    report = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(report+"\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
