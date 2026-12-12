"""Test single-history pulse compression with a live V3.7 clock and ruler."""

import argparse
import json
from pathlib import Path

import numpy as np

from aligned_interaction import CHI0, acceleration
from moving_clock import planar_stencil


CARRIER = 0.45
RECORD_SPACING = 1 / 16
NEAR = 448
LIGHT_WIDTH = 13
LAUNCH_OFFSET = 44
APERTURE_OFFSET = 2


def averaged_coefficients(moments, columns):
    """Fit the native matter drives over a short local time window."""
    history = np.asarray(moments)
    averaged = np.sum([np.roll(history, shift, axis=0)*weight
                       for shift, weight in zip(range(-4, 5), np.hanning(11)[1:-1])], axis=0)
    averaged[:4], averaged[-4:] = history[:4], history[-4:]
    gram = averaged[..., :columns]
    rhs = averaged[..., columns]
    norms = np.sqrt(np.diagonal(gram, axis1=-2, axis2=-1).real)
    basis = gram/norms[..., None]/norms[..., None, :]
    coefficient = np.linalg.solve(basis, (rhs/norms)[..., None])[..., 0]
    return np.conj(coefficient/norms)


def average_moments(moments, columns):
    return averaged_coefficients(moments, columns)[..., 0]


def run(dt, momentum, separation, target, chirp, polarity, ruler_amplitude, probe_amplitude,
        average=False):
    size = 1536
    grid = np.arange(size)
    freq = 2 * np.pi * np.fft.fftfreq(size)
    difference, symbol = planar_stencil((0, 0, 1), freq)
    gamma = np.sqrt(1 + 12 * momentum**2 / CHI0**2)
    far = NEAR + separation / gamma
    psi = np.zeros((size, 3), complex)
    chi = psi.copy()
    pp, cp = psi.copy(), chi.copy()
    chi[:, 2] = cp[:, 2] = CHI0

    def packet(center, width, q, amplitude, sweep=0):
        x = grid - center
        return amplitude * np.exp(-0.5 * (x / width)**2 + 1j * (q * x + sweep * x*x / 2))

    def prior_layer(wave, mass):
        theta = 2 * np.arcsin(dt * np.sqrt(mass**2 + symbol) / 2)
        return np.fft.ifft(np.fft.fft(wave) * np.exp(1j * theta))

    near_packet = packet(NEAR, 11, momentum, 0.005)
    psi[:, 0], pp[:, 0] = near_packet.real, prior_layer(near_packet, CHI0).real
    if target == "packet":
        far_packet = packet(far, 11, momentum, 0.005)
        psi[:, 0] += far_packet.real
        pp[:, 0] += prior_layer(far_packet, CHI0).real
    if target in ("grating", "detuned"):
        # A moving density beat is made from two live matter carriers.
        # Its spacing is selected at launch by the incoming carrier.
        # The two modes and their overlap subsequently evolve freely.
        beat_carrier = CARRIER if target == "grating" else 0.80
        energy = np.sqrt(CHI0**2 + 12 * beat_carrier**2)
        grating = sum(packet(far, 13, gamma * q + momentum * energy / CHI0, 0.005 / np.sqrt(2))
                      for q in (-beat_carrier, beat_carrier))
        psi[:, 0] += grating
        pp[:, 0] += prior_layer(grating, CHI0)

    q = np.pi / separation
    energy = np.sqrt(CHI0**2 + 12 * q*q)
    midpoint = (NEAR + far) / 2
    for signed_q in (-q, q):
        k = gamma * signed_q + momentum * energy / CHI0
        mode = packet(midpoint, 150, k, ruler_amplitude) * np.exp(1j * k * (midpoint - NEAR))
        psi[:, 1] += mode
        pp[:, 1] += prior_layer(mode, CHI0)

    def pulse_energy(wave, previous):
        velocity = (wave - previous) / dt
        return (np.vdot(velocity, velocity).real / 2 + np.vdot(wave, difference(previous)).real)

    pulse = packet(NEAR - LAUNCH_OFFSET, LIGHT_WIDTH, CARRIER, probe_amplitude, chirp)
    previous_pulse = prior_layer(pulse, 0)
    baseline = packet(NEAR - LAUNCH_OFFSET, LIGHT_WIDTH, CARRIER, probe_amplitude)
    energy = pulse_energy(baseline, prior_layer(baseline, 0))
    scale = np.sqrt(energy / pulse_energy(pulse, previous_pulse))
    chi[:, polarity], cp[:, polarity] = scale*pulse, scale*previous_pulse
    stride = round(RECORD_SPACING / dt)
    samples, ruler, moments = [], [], []
    columns = 2 if ruler_amplitude else 1
    for step in range(round(112 / dt) + 1):
        ap, ac = acceleration(psi, chi, difference)
        pn, cn = 2 * psi - pp + dt*dt * ap, 2 * chi - cp + dt*dt * ac
        if step % stride == 0:
            velocity = (pn[:, 0] - pp[:, 0]) / (2*dt)
            quadrature = psi[:, 0].real + 1j * velocity.real / CHI0
            near_region = slice(NEAR - 32, NEAR + separation // 2)
            weights = abs(quadrature[near_region])**2
            center = np.dot(grid[near_region], weights) / np.sum(weights)
            cells = np.arange(round(center) - 10, round(center) + 11)
            aperture = np.exp(-0.5 * ((cells - center) / 2)**2)
            clock = np.sum(aperture * quadrature[cells]) / np.sum(aperture)

            # Remove the aligned oscillator's onsite acceleration and
            # correlate the remaining drive with the Stage 5 matter factor.
            # This keeps the complex waveform discarded by the prior RMS.
            density = np.sum(abs(psi[cells])**2 + abs(chi[cells])**2, axis=1)
            force = ap[cells, 2] + density * psi[cells, 2]
            matter_factors = 2 / CHI0**2 * difference(chi[:, 2, None] * psi[:, :columns])[cells]

            def receive(window):
                # The ruler occupies the other matter polarization. Its
                # term enters the same aligned oscillator, so fit it too.
                weighted = np.sqrt(window)
                basis = weighted[:, None] * matter_factors
                norm = np.linalg.norm(basis, axis=0)
                coefficient = np.linalg.lstsq(basis/norm, weighted*force, rcond=1e-8)[0]
                return np.conj(coefficient[0]/norm[0])

            receiver = receive(aperture)
            left_aperture = np.exp(-0.5 * ((cells-center+APERTURE_OFFSET)/2)**2)
            right_aperture = np.exp(-0.5 * ((cells-center-APERTURE_OFFSET)/2)**2)
            if average:
                columns_with_force = np.column_stack((matter_factors, force))
                moments.append([matter_factors.conj().T @ (w[:, None]*columns_with_force)
                                for w in (aperture, left_aperture, right_aperture)])

            # This light-field trace serves as a propagation diagnostic.
            # The independently reconstructed matter trace is the receiver test.
            transverse = chi[:, 0]
            light = np.dot(aperture, transverse[cells]) / np.sum(aperture)
            spatial = (transverse[cells+1] - transverse[cells-1]) / 2
            temporal = (cn[cells, 0] - cp[cells, 0]) / (2*dt)
            backward = np.dot(aperture, temporal + np.sqrt(12) * spatial) / np.sum(aperture)
            samples.append((clock, receiver, light, backward, receive(left_aperture),
                            receive(right_aperture), center))

            marks = abs(psi[:, 1])**2
            a = np.arange(round(center) - 12, round(center) + 13)
            base = round(far)
            far_region = slice(base-42, base+56)
            far_weight = abs(quadrature[far_region])**2
            far_center = (far if target == "none" else
                          np.dot(grid[far_region], far_weight)/np.sum(far_weight))
            b = np.arange(round(far_center)-12, round(far_center)+13)
            left = a[np.argmax(marks[a])]
            right = b[np.argmax(marks[b])]
            ruler.append((int(right-left), float(left-center), float(right-far_center)))
        pp, psi, cp, chi = psi, pn, chi, cn
    traces = np.asarray(samples)
    if average:
        traces[:, [1, 4, 5]] = average_moments(moments, columns)
    return traces, np.asarray(ruler), energy


def match(ticks, signal, reference, guard=4, window=12.0, terminal_guard=0,
          launch_fraction=1/3):
    """Use a launch record from the same history, searching all later lags."""
    spacing = np.median(np.diff(ticks))
    clock_ticks = ticks[0] + spacing * np.arange(len(ticks))
    data = np.interp(clock_ticks, ticks, signal)
    send = np.interp(clock_ticks, ticks, reference)
    # The pulse always passes the near receiver soon after preparation.
    # This interval only locates the outgoing record. Later lags are blind.
    radius = round(window / spacing)
    outgoing_region = np.arange(radius, min(len(send)-radius, int(len(send)*launch_fraction)))
    launch = int(outgoing_region[np.argmax(abs(send[outgoing_region]))])
    template = send[launch-radius:launch+radius+1]
    norm = np.linalg.norm(template)
    if norm < 1e-15:
        return None
    output = abs(np.correlate(data, template, mode="valid")) / norm
    centers = clock_ticks[radius:len(clock_ticks)-radius]
    eligible = ((centers > clock_ticks[launch] + guard*window)
                & (centers < centers[-1] - terminal_guard + spacing/2))
    peak = np.flatnonzero(eligible)[np.argmax(output[eligible])]
    # Compare each candidate peak with all separated alternative lags.
    other = eligible & (abs(centers - centers[peak]) > window)
    runner_up = float(np.max(output[other])) if other.any() else None
    return {"launch_ticks": float(clock_ticks[launch]), "peak_ticks": float(centers[peak]),
            "delay_ticks": float(centers[peak] - clock_ticks[launch]),
            "score": float(output[peak]), "runner_up": runner_up,
            "at_earliest_lag": bool(peak == np.flatnonzero(eligible)[0]),
            "at_latest_lag": bool(peak == np.flatnonzero(eligible)[-1])}


def direction_split(left, right, speed, dt, direction=(0, 0, 1)):
    """Separate nearby traces by the measured motion and exact axial symbol.

    This postprocessing uses grid spacing and the linear reference dispersion.
    It searches no reflector distance and applies no force to the live fields.
    """
    k = np.linspace(0.05, 0.78, 2048)
    _, symbol = planar_stencil(direction, k/np.linalg.norm(direction))
    omega = 2 * np.arcsin(dt*np.sqrt(symbol)/2) / dt
    frequency = -2*np.pi*np.fft.fftfreq(len(left), RECORD_SPACING)
    k_right = np.interp(frequency, omega-speed*k, k, left=0, right=0)
    k_left = np.interp(frequency, omega+speed*k, k, left=0, right=0)
    # Taper the frequency band shared by the two directional branches
    # before it reaches the poorly conditioned aperture response.
    weight = np.clip(np.minimum(k_right, k_left)/0.1 - 1, 0, 1)
    weight *= np.clip((0.78-np.maximum(k_right, k_left))/0.08, 0, 1)
    weight = np.sin(np.pi*weight/2)**2
    select = weight > 0
    taper = np.sin(np.pi*np.clip(np.minimum(np.arange(len(left)),
                   np.arange(len(left))[::-1])*RECORD_SPACING/5, 0, 1)/2)**2
    l = np.fft.fft(taper * left)[select]
    r = np.fft.fft(taper * right)[select]
    a, b = APERTURE_OFFSET*k_right[select], APERTURE_OFFSET*k_left[select]
    aligned = np.zeros(len(left), complex)
    aligned[select] = weight[select] * (np.exp(1j*a)*l-np.exp(-1j*a)*r)/(2j*np.sin(a+b))
    return np.fft.ifft(aligned)


def trial(dt, momentum, separation, target, chirp, polarity=0, ruler_amplitude=0.005,
          probe_amplitude=0.04, average=False):
    samples, ruler, seed_energy = run(dt, momentum, separation, target, chirp, polarity,
                                      ruler_amplitude, probe_amplitude, average)
    phases = -np.unwrap(np.angle(samples[:, 0])) / (2 * np.pi)
    ticks = phases - phases[0]
    if not np.all(np.diff(ticks) > 0):
        raise RuntimeError("Receiver phase does not define an ordered clock")
    receiver = samples[:, 1]
    light = samples[:, 2]
    backward = samples[:, 3]
    speed = np.polyfit(RECORD_SPACING*np.arange(len(samples)), samples[:, 6].real, 1)[0]
    backward_receiver = direction_split(samples[:, 4], samples[:, 5], speed, dt)
    result = {"dt": dt, "momentum": momentum, "target": target, "separation": separation,
            "chirp": chirp, "polarization": polarity, "pulse_seed_linear_energy": seed_energy,
            "receiver": match(ticks, receiver, receiver),
            "light": match(ticks, light, light),
            "backward_light": match(ticks, backward, light, guard=7),
            "backward_receiver": match(ticks, backward_receiver, receiver, guard=7, terminal_guard=18),
            "backward_receiver_earlier_guard": match(ticks, backward_receiver, receiver, guard=6,
                                                     terminal_guard=18)}
    if average:
        near_gradient = (samples[:, 5]-samples[:, 4])/(2*APERTURE_OFFSET)
        change = np.gradient(receiver, RECORD_SPACING)
        for factor, key in ((1, "averaged_receiver_characteristic"),
                            (0.75, "lower_direction_coefficient"),
                            (1.25, "higher_direction_coefficient")):
            characteristic = change + factor*np.sqrt(12)*near_gradient
            result[key] = match(ticks, characteristic, receiver, guard=7)
    if ruler_amplitude:
        result.update(ruler_spacing_min=int(ruler[:, 0].min()), ruler_spacing_max=int(ruler[:, 0].max()),
                      maximum_near_ruler_offset=float(np.max(abs(ruler[:, 1]))),
                      maximum_far_ruler_offset=(float(np.max(abs(ruler[:, 2])))
                                                if target != "none" else None))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--grating", action="store_true")
    parser.add_argument("--refine", action="store_true")
    parser.add_argument("--loading", action="store_true")
    parser.add_argument("--average", action="store_true")
    args = parser.parse_args()
    target = "grating" if args.grating else "packet"
    settings = [(0.45, 92, target, 0.006, 0), (0.45, 116, target, 0.006, 0),
                (0.45, 116, "none", 0.006, 0), (0.45, 116, target, 0, 0),
                (0.45, 116, target, 0.006, 1)]
    if args.grating:
        settings.append((0.45, 116, "detuned", 0.006, 0))
    if args.refine:
        settings = [(0.45, 92, target, 0.006, 0), (0.45, 116, target, 0.006, 0),
                    (0.45, 116, "none", 0.006, 0), (0, 116, target, 0.006, 0),
                    (-0.45, 116, target, 0.006, 0)]
    if args.loading:
        settings = [(0.45, 116, target, 0.006, 0, a, b) for a, b in ((0.0005, 0.04), (0.0005, 0.008), (0, 0.04))
                    for target in ("grating", "none")]
    if args.average:
        settings = [(0.45, 92, "grating", 0.006, 0), (0.45, 116, "grating", 0.006, 0),
                    (0.45, 116, "none", 0.006, 0), (0, 116, "grating", 0.006, 0)]
        if args.refine:
            settings += [(0, 116, "none", 0.006, 0), (-0.45, 116, "grating", 0.006, 0),
                         (-0.45, 116, "none", 0.006, 0)]
        else:
            settings += [(0.45, 116, "detuned", 0.006, 0), (0.45, 116, "grating", 0, 0),
                         (0.45, 116, "packet", 0.006, 0)]
    result = [trial(1/256 if args.refine else 1/128, *case, average=args.average) for case in settings]
    if args.loading:
        for case, setting in zip(result, settings):
            case["ruler_amplitude"], case["probe_amplitude"] = setting[-2:]
    report = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
