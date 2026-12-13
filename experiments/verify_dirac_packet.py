"""Verify and replay the Stage 4 momenta as a four-component free Dirac packet."""

from __future__ import annotations

from cmath import exp
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import asin, comb, cosh, floor, sin, sinh, sqrt

from verify_massive_wave_bound import (
    Interval, c19_transport, corrected_phase, hyperbolic_bounds, mode_error,
    point, reference_sq, trig_enclosure,
)


ENCLOSURE_SCALE = 10**26
MASS = 19
SPEED = point(12).sqrt()
DIAGONAL = point(2).sqrt() / point(2)
ROTATION_COS = ((point(1) + DIAGONAL) / point(2)).sqrt()
ROTATION_SIN = ((point(1) - DIAGONAL) / point(2)).sqrt()
STAGE4_MOMENTA = (
    ("0.03", "0.04", "0.06"), ("0.025", "-0.035", "0.045"), ("0.05", "0.02", "0.035"),
)
WEIGHTS = ("1", "0.4", "-0.25")
RAPIDITIES = (Fraction("0.015"), Fraction("-0.015"), Fraction("0.030"))
LEVELS = (1, 2, 4)


def enclose(value: Interval) -> Interval:
    """Round outwards to cap intermediate rational denominators."""
    return Interval(
        Fraction(floor(value.low * ENCLOSURE_SCALE), ENCLOSURE_SCALE),
        Fraction(-floor(-value.high * ENCLOSURE_SCALE), ENCLOSURE_SCALE),
    )


@dataclass(frozen=True)
class ComplexInterval:
    real: Interval
    imag: Interval

    def __add__(self, other: ComplexInterval) -> ComplexInterval:
        return ComplexInterval(enclose(self.real + other.real), enclose(self.imag + other.imag))

    def __sub__(self, other: ComplexInterval) -> ComplexInterval:
        return ComplexInterval(enclose(self.real - other.real), enclose(self.imag - other.imag))

    def __mul__(self, other: ComplexInterval) -> ComplexInterval:
        return ComplexInterval(
            enclose(self.real * other.real - self.imag * other.imag),
            enclose(self.real * other.imag + self.imag * other.real),
        )

    def scale(self, value: Interval) -> ComplexInterval:
        return ComplexInterval(enclose(self.real * value), enclose(self.imag * value))

    def times_i(self) -> ComplexInterval:
        return ComplexInterval(point(0) - self.imag, self.real)

    def norm(self) -> Interval:
        return (self.real.abs()**2 + self.imag.abs()**2).sqrt()

    def midpoint(self) -> complex:
        return complex(self.real.midpoint(), self.imag.midpoint())


ZERO = ComplexInterval(point(0), point(0))


def phase_factor(angle: Interval) -> ComplexInterval:
    small = enclose(angle)
    return ComplexInterval(enclose(trig_enclosure(small, 0)), enclose(trig_enclosure(small, 1)))


def hyperbolic(eta: Fraction) -> tuple[Interval, Interval]:
    cosine, sine = hyperbolic_bounds(abs(eta))
    return enclose(cosine), enclose(sine if eta >= 0 else point(0) - sine)


def frame_vector(vector, eta: Fraction, diagonal: bool):
    """Apply the same rotate, boost, rotate-back path as the Lean comparison."""
    time, x, y, z = vector
    if diagonal:
        x, y = DIAGONAL * (x + y), DIAGONAL * (y - x)
    cosine, sine = hyperbolic(eta)
    time, x = cosine * time + sine * x, cosine * x + sine * time
    if diagonal:
        x, y = DIAGONAL * (x - y), DIAGONAL * (x + y)
    return tuple(enclose(entry) for entry in (time, x, y, z))


def rotate_spinor(spinor, inverse: bool):
    sine = (point(0) - ROTATION_SIN) if inverse else ROTATION_SIN
    return tuple(
        value.scale(ROTATION_COS) + value.times_i().scale(sine * point((-1)**j))
        for j, value in enumerate(spinor)
    )


def frame_spinor(spinor, eta: Fraction, diagonal: bool):
    if diagonal:
        spinor = rotate_spinor(spinor, inverse=False)
    cosine, sine = hyperbolic(eta / 2)
    boosted = tuple(value.scale(cosine) + spinor[3 - j].scale(sine)
                    for j, value in enumerate(spinor))
    return rotate_spinor(boosted, inverse=True) if diagonal else boosted


def phase_readout(momentum, position, rate: Interval):
    """Evaluate the pinned cubical readout with slope -i times rate."""
    px, py, pz = momentum
    first, second = position
    lower_first = (first.scale(pz + rate) + second.scale(px)
                   - second.times_i().scale(py)).scale(point(Fraction(1, MASS)))
    lower_second = (first.scale(px) + first.times_i().scale(py)
                    + second.scale(rate - pz)).scale(point(Fraction(1, MASS)))
    return (first + lower_first, second + lower_second,
            lower_first - first, lower_second - second)


def position_readout(spinor):
    return tuple((spinor[j] - spinor[j + 2]).scale(point("0.5")) for j in range(2))


def native_squared_frequency(k) -> Interval:
    symbol = point(MASS**2)
    for component in k:
        sine = phase_factor(component / point(2)).imag
        symbol += point(16) * sine.abs()**2
    for i, j in combinations(range(3), 2):
        for a, b in product((-1, 1), repeat=2):
            phase = (point(a) * k[i] + point(b) * k[j]) / point(2)
            symbol += point(4) * phase_factor(phase).imag.abs()**2
    return enclose(symbol)


def asin_enclosure(argument: Interval) -> Interval:
    """Use the nonnegative arcsine series and a geometric bound on its tail."""
    argument = enclose(argument)
    assert 0 <= argument.low <= argument.high < Fraction(1, 4)
    degree = 12
    result = sum(
        (point(Fraction(comb(2 * n, n), 4**n * (2 * n + 1))) * argument**(2 * n + 1)
         for n in range(degree)), point(0)
    )
    # Every omitted coefficient is between zero and one.
    tail = argument.high**(2 * degree + 1) / (1 - argument.high**2)
    return enclose(Interval(result.low, result.high + tail))


@dataclass(frozen=True)
class Mode:
    wave_vector: tuple[Interval, ...]
    momentum: tuple[Interval, ...]
    energy: Interval
    angle: Interval
    slope: Interval
    correction: Interval
    remainder: Interval
    amplitude_coefficient: Interval


def chart_mode(k, dt: Interval) -> Mode:
    radius = Fraction(1, 2)
    assert all(value.abs().high <= radius for value in k)
    assert 0 < dt.low <= dt.high <= Fraction(1, 40)
    energy = reference_sq(k).sqrt()
    angle = point(2) * asin_enclosure(dt * native_squared_frequency(k).sqrt() / point(2))
    assert 0 <= angle.low <= angle.high <= 1
    slope = enclose(phase_factor(angle).imag / dt)
    correction, remainder = map(enclose, mode_error(dt, k))
    assert (angle / dt - energy - correction).abs().high <= remainder.low
    coefficient = enclose(
        (angle**3 / (point(6) * dt) + correction.abs() + remainder) / point(MASS)
    )
    return Mode(tuple(k), tuple(enclose(SPEED * value) for value in k), energy, angle,
                slope, correction, remainder, coefficient)


def norm4(components) -> Interval:
    return sum((component.abs()**2 for component in components), point(0)).sqrt()


def verify_spinor_equation(mode: Mode, spinor) -> None:
    """Independently check the free Hamiltonian eigenvalue of the preparation."""
    x, y, z = mode.momentum
    for j, value in enumerate(spinor):
        diagonal = point(MASS if j < 2 else -MASS) - mode.energy
        same_spin_sign = point((-1)**j)
        across_spin_sign = point(-(-1)**j)
        h_value = (value.scale(diagonal) + spinor[(j + 2) % 4].scale(z * same_spin_sign)
                   + spinor[3 - j].scale(x)
                   + spinor[3 - j].times_i().scale(y * across_spin_sign))
        assert h_value.norm().high < Fraction("1e-18")


def phases_for(mode: Mode, dt, time, location):
    spatial = sum((k * x for k, x in zip(mode.wave_vector, location, strict=True)), point(0))
    actual = phase_factor(spatial - time * mode.angle / dt)
    corrected = phase_factor(corrected_phase(mode.wave_vector, time, location, mode.correction))
    return actual, corrected


def spinor_float_boost(spinor, eta, diagonal):
    c, s = cosh(eta / 2), sinh(eta / 2)
    nx = 1 / sqrt(2) if diagonal else 1.0
    ny = 1 / sqrt(2) if diagonal else 0.0
    return tuple(c * value + s * (nx - (-1)**j * 1j * ny) * spinor[3 - j]
                 for j, value in enumerate(spinor))


def evolve_mode(mode, position, dt, time, location):
    """Step the centered recurrence and interpolate from consecutive samples."""
    k = tuple(value.midpoint() for value in mode.wave_vector)
    frequency_sq = MASS**2 + c19_transport(k)
    theta = 2 * asin(dt * sqrt(frequency_sq) / 2)
    n = floor(time / dt)
    fraction = time / dt - n
    old = tuple(value.midpoint() * exp(1j * theta) for value in position)
    current = tuple(value.midpoint() for value in position)
    assert n >= 1

    def step(previous, latest):
        return tuple((2 - dt**2 * frequency_sq) * v - u
                     for u, v in zip(previous, latest, strict=True))

    for _ in range(n - 1):
        old, current = current, step(old, current)
    samples = [current]
    for _ in range(3):
        old, current = current, step(old, current)
        samples.append(current)
    left, right = sin((1 - fraction) * theta) / sin(theta), sin(fraction * theta) / sin(theta)
    spatial = exp(1j * sum(v * x for v, x in zip(k, location, strict=True)))

    def interpolate(pair):
        return tuple(spatial * (left * a + right * b) for a, b in zip(*pair, strict=True))

    u = interpolate(samples[1:3])
    v = tuple((c - a) / (2 * dt) for a, c in zip(
        interpolate(samples[:2]), interpolate(samples[2:]), strict=True))
    x, y, z = (sqrt(12) * component for component in k)
    lower = ((1j * v[0] + z * u[0] + (x - 1j * y) * u[1]) / MASS,
             (1j * v[1] - z * u[1] + (x + 1j * y) * u[0]) / MASS)
    return (u[0] + lower[0], u[1] + lower[1], lower[0] - u[0], lower[1] - u[1])


def packet_case(k, dt, time, location, eta: Fraction, diagonal: bool, spin: int):
    moved = frame_vector((time, *(x / SPEED for x in location)), eta, diagonal)
    time_b, location_b = moved[0], tuple(enclose(SPEED * x) for x in moved[1:])
    half_cos, half_sin = hyperbolic(-eta / 2)
    boost_budget = half_cos.abs() + half_sin.abs()
    if diagonal:
        boost_budget *= (ROTATION_COS + ROTATION_SIN)**2

    amplitude_budget = point(0)
    phase_remainders = [point(0) for _ in range(4)]
    corrected_difference = [ZERO] * 4
    native_difference = [ZERO] * 4
    prepare = []

    for wave_vector, weight in zip(k, WEIGHTS, strict=True):
        a = chart_mode(wave_vector, dt)
        transformed = frame_vector((a.energy, *a.momentum), eta, diagonal)
        b = chart_mode(tuple(enclose(p / SPEED) for p in transformed[1:]), dt)
        assert (b.energy - transformed[0]).abs().high < Fraction("1e-18")
        position_a = tuple(ComplexInterval(point(weight), point(0)) if j == spin else ZERO
                           for j in range(2))
        reference_a = phase_readout(a.momentum, position_a, a.energy)
        reference_b = frame_spinor(reference_a, eta, diagonal)
        position_b = position_readout(reference_b)
        verify_spinor_equation(a, reference_a)
        verify_spinor_equation(b, reference_b)
        pulled_back = frame_spinor(reference_b, -eta, diagonal)
        assert all((v - w).norm().high < Fraction("1e-18")
                   for v, w in zip(pulled_back, reference_a, strict=True))
        assert all((v - w).norm().high < Fraction("1e-18") for v, w in zip(
            reference_b, phase_readout(b.momentum, position_b, b.energy), strict=True))

        native_a = phase_readout(a.momentum, position_a, a.slope)
        native_b = frame_spinor(phase_readout(b.momentum, position_b, b.slope), -eta, diagonal)
        actual_a, corrected_a = phases_for(a, dt, time, location)
        actual_b, corrected_b = phases_for(b, dt, time_b, location_b)
        amplitude_budget += (a.amplitude_coefficient *
                             sum((v.norm() for v in position_a), point(0)) +
                             boost_budget * b.amplitude_coefficient *
                             sum((v.norm() for v in position_b), point(0)))
        phase_error = time.abs() * a.remainder + time_b.abs() * b.remainder
        for j in range(4):
            phase_remainders[j] += reference_a[j].norm() * phase_error
            corrected_difference[j] += reference_a[j] * (corrected_a - corrected_b)
            native_difference[j] += native_a[j] * actual_a - native_b[j] * actual_b
        prepare.append((a, b, position_a, position_b))

    budget = norm4([amplitude_budget + difference.norm() + remainder
                    for difference, remainder in zip(
                        corrected_difference, phase_remainders, strict=True)])
    observed = norm4([component.norm() for component in native_difference])
    assert observed.high < budget.low
    if eta == 0:
        assert observed.high < Fraction("1e-18")

    stepped = [0j] * 4
    for a, b, position_a, position_b in prepare:
        out_a = evolve_mode(a, position_a, dt.midpoint(), time.midpoint(),
                            tuple(x.midpoint() for x in location))
        out_b = evolve_mode(b, position_b, dt.midpoint(), time_b.midpoint(),
                            tuple(x.midpoint() for x in location_b))
        out_b = spinor_float_boost(out_b, -float(eta), diagonal)
        for j in range(4):
            stepped[j] += out_a[j] - out_b[j]
    for j, component in enumerate(native_difference):
        assert abs(stepped[j] - component.midpoint()) < 3e-9
    return observed, budget


def main() -> None:
    location = tuple(map(point, (7, 2, 5)))
    time = point(3)
    for diagonal in (False, True):
        label = "face diagonal" if diagonal else "x axis"
        one = point(1)
        zero = point(0)
        rest = frame_vector((one, zero, zero, zero), RAPIDITIES[0], diagonal)
        assert rest[1].low > 0 and rest[3] == zero
        if diagonal:
            assert (rest[1] - rest[2]).abs().high < Fraction("1e-18")
        else:
            assert rest[2] == zero
        previous = {}
        fixed_previous = {}
        for level in LEVELS:
            dt = point(Fraction(1, 400 * level))
            modes = [tuple(point(Fraction(x) / level) for x in row) for row in STAGE4_MOMENTA]
            results = []
            fixed_boost = {}
            for eta, spin in product(RAPIDITIES, range(2)):
                observed, budget = packet_case(modes, dt, time, location, eta / level, diagonal, spin)
                key = (eta, spin)
                if key in previous:
                    assert budget.high < previous[key][1].low
                    assert observed.high < previous[key][0].low
                previous[key] = (observed, budget)
                if eta / level == RAPIDITIES[0]:
                    fixed_boost[spin] = (observed, budget)
                results.append((observed, budget))
                print(f"{label:13s} {level=} {float(eta / level):+.6f} spin={spin} "
                      f"error={observed.midpoint():.10g} bound={float(budget.high):.10g}")
            print(f"{label:13s} {level=} max_error={max(a.midpoint() for a, _ in results):.10g} "
                  f"max_bound={max(float(b.high) for _, b in results):.10g}")
            for spin in range(2):
                if spin not in fixed_boost:
                    fixed_boost[spin] = packet_case(
                        modes, dt, time, location, RAPIDITIES[0], diagonal, spin)
                observed, budget = fixed_boost[spin]
                if spin in fixed_previous:
                    assert budget.high < fixed_previous[spin][1].low
                fixed_previous[spin] = (observed, budget)
                print(f"{label:13s} fixed +0.015000 {level=} spin={spin} "
                      f"error={observed.midpoint():.10g} bound={float(budget.high):.10g}")
        baseline = [tuple(point(x) for x in row) for row in STAGE4_MOMENTA]
        for spin in range(2):
            packet_case(baseline, point("0.0025"), time, location, Fraction(0), diagonal, spin)
        print(f"{label}: 20 distinct certified comparisons and two zero-boost controls passed")


if __name__ == "__main__":
    main()
