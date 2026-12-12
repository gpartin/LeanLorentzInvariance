"""Measure a moving wave clock against a stationary wave ruler and two pulses."""

import argparse
import json
from pathlib import Path

import numpy as np

from aligned_interaction import CHI0, acceleration
from coded_echo import RECORD_SPACING, average_moments
from fringe_ranging import DIRECTIONS, fringe_marks, receiver_moments, ticks
from moving_clock import planar_stencil


def measure(dt, direction, momentum, signs=(1, -1)):
    h = 1/np.linalg.norm(direction)
    x = h*np.arange(round(1200/h))-550
    difference, symbol = planar_stencil(direction, 2*np.pi*np.fft.fftfreq(len(x)))
    psi = np.zeros((len(x), 3), complex)
    chi = psi.copy()
    pp, cp = psi.copy(), chi.copy()
    chi[:, 2] = cp[:, 2] = CHI0

    def previous(value, mass):
        phase = 2*np.arcsin(dt*np.sqrt(mass**2+symbol)/2)
        return np.fft.ifft(np.fft.fft(value)*np.exp(1j*phase))

    observer = 0.003*np.exp(-0.5*(x/14)**2+1j*momentum*x)
    psi[:, 0], pp[:, 0] = observer.real, previous(observer, CHI0).real
    period = 12
    psi[:, 1] = 0.002*np.exp(-0.5*(x/150)**2)*np.cos(np.pi*x/period)
    pp[:, 1] = previous(psi[:, 1], CHI0)
    sources = ((1, -115), (-1, 275)) if len(signs) == 2 else ((signs[0], -160*signs[0]),)
    for sign, origin in sources:
        displacement = x-origin
        width = 32 if len(signs) == 2 else 42
        chi[:, 0] += 0.02*np.exp(-0.5*(displacement/width)**2+1j*sign*0.45*displacement)
    cp[:, 0] = previous(chi[:, 0], 0)

    stride = round(RECORD_SPACING/dt)
    center = 0.0
    labels = np.arange(-4, 5)
    moments, samples = [], []
    duration = 111 if len(signs) == 2 else 72
    for step in range(round(duration/dt)+1):
        ap, ac = acceleration(psi, chi, difference)
        pn, cn = 2*psi-pp+dt*dt*ap, 2*chi-cp+dt*dt*ac
        if step % stride == 0:
            local = abs(x-center) < 34
            q = psi[local, 0].real+1j*(pn[local, 0]-pp[local, 0]).real/(2*dt*CHI0)
            weight = abs(q)**2
            center = np.dot(x[local], weight)/weight.sum()
            obs_phase = np.interp(center, x[local], q)
            marks, interior, valleys, _ = fringe_marks(x, abs(psi[:, 1])**2, labels*period, period)
            rest_phase = np.interp(marks[4], x, psi[:, 1])
            position = np.interp(center, marks, labels)
            apertures = np.interp(position+np.array([-1/6, 1/6]), labels, marks)
            left, right = np.interp(apertures, x, chi[:, 0])
            density = np.sum(abs(psi)**2+abs(chi)**2, axis=1)
            force = ap[:, 2]+density*psi[:, 2]
            basis = 2/CHI0**2*difference(chi[:, 2, None]*psi[:, :2])
            moments.append(receiver_moments(x, center, basis, force))
            local_aperture = np.exp(-0.5*((x-center)/2)**2)
            force_record = np.dot(local_aperture, force)
            matter_record = np.dot(local_aperture, basis[:, 0])
            samples.append((obs_phase, rest_phase, position, right*np.conj(left),
                            all(interior), max(valleys), np.interp(center, x, chi[:, 0]),
                            force_record, matter_record))
        pp, psi, cp, chi = psi, pn, chi, cn

    data = np.asarray(samples)
    observer_cycles, reference_cycles = (ticks(data[:, j]) for j in (0, 1))
    receiver = average_moments(moments, 2)[:, 0]
    oscillator = data[:, 0]/abs(data[:, 0])
    half_width = round(4*(2*np.pi/CHI0)/RECORD_SPACING)
    window = np.hanning(2*half_width+1)
    force_envelope = np.convolve(oscillator*data[:, 7], window, mode="same")
    matter_envelope = np.convolve(oscillator*data[:, 8], window, mode="same")
    locked = np.conj(force_envelope/matter_envelope)
    phase = ticks(locked)
    middle = np.arange(len(receiver))*(RECORD_SPACING) > 55
    observations = []
    slices = (~middle, middle) if len(signs) == 2 else (np.ones(len(receiver), bool),)
    for region in slices:
        peak = np.flatnonzero(region)[np.argmax(abs(locked[region]))]
        local = abs(observer_cycles-observer_cycles[peak]) < 21
        observations.append({"optical_cycles_per_observer_cycle": float(np.polyfit(
            observer_cycles[local], phase[local], 1)[0]),
            "instantaneous_fit_cycles_per_observer_cycle": float(np.polyfit(
                observer_cycles[local], ticks(receiver)[local], 1)[0]),
            "direct_optical_cycles_per_observer_cycle": float(np.polyfit(
                observer_cycles[local], ticks(data[:, 6])[local], 1)[0]),
            "optical_cycles_per_reference_cycle": float(np.polyfit(reference_cycles[local], phase[local], 1)[0]),
            "local_wave_cycles_per_fringe": float(3*np.mean(np.angle(data[local, 3]))/(2*np.pi)),
            "fringes_per_reference_cycle": float(np.polyfit(reference_cycles[local], data[local, 2].real, 1)[0]),
            "observer_cycles_per_reference_cycle": float(np.polyfit(reference_cycles[local],
                                                                        observer_cycles[local], 1)[0])})
    return {"momentum": momentum, "incoming": observations, "fringes_resolved": bool(data[:, 4].real.all()),
            "maximum_fringe_valley_ratio": float(data[:, 5].real.max())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--orientation", choices=DIRECTIONS, default="axis")
    parser.add_argument("--fine", action="store_true")
    parser.add_argument("--isolated", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    dt = 1/256 if args.fine else 1/128
    rows = []
    for p in (0, 0.45, -0.45):
        if args.isolated:
            forward, reverse = [measure(dt, DIRECTIONS[args.orientation], p, (sign,))
                                for sign in (1, -1)]
            forward["incoming"] += reverse["incoming"]
            rows.append(forward)
        else:
            rows.append(measure(dt, DIRECTIONS[args.orientation], p))
    reference = rows[0]["incoming"]
    for row in rows:
        ratios = []
        for datum, rest in zip(row["incoming"], reference):
            beta = (datum["fringes_per_reference_cycle"]*rest["local_wave_cycles_per_fringe"]
                    / rest["optical_cycles_per_reference_cycle"])
            doppler = datum["optical_cycles_per_observer_cycle"]/rest["optical_cycles_per_observer_cycle"]
            direct_doppler = (datum["direct_optical_cycles_per_observer_cycle"]
                              / rest["direct_optical_cycles_per_observer_cycle"])
            clock_ratio = datum["observer_cycles_per_reference_cycle"]/rest["observer_cycles_per_reference_cycle"]
            expected_clock = np.sqrt(1-beta**2)
            datum.update(doppler_ratio=doppler, direct_doppler_ratio=direct_doppler,
                         native_velocity_fraction=beta, clock_ratio=clock_ratio,
                         reference_doppler=(1-beta)/expected_clock, reference_clock_ratio=expected_clock)
            ratios.append(doppler)
        row["opposite_doppler_product"] = float(np.prod(ratios))
    report = json.dumps({"dt": dt, "orientation": args.orientation, "trials": rows}, indent=2)
    if args.output:
        args.output.write_text(report+"\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
