"""Certify a free Dirac packet across a spacetime box and check fixed-boost dispersion."""

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import ceil, cosh, sinh

from verify_dirac_packet import (
    ComplexInterval, DIAGONAL, MASS, SPEED, STAGE4_MOMENTA, WEIGHTS, ZERO,
    Mode, chart_mode, enclose, evolve_mode, hyperbolic, native_squared_frequency, norm4,
    phase_readout, phases_for, position_readout, verify_spinor_equation,
)
from verify_massive_wave_bound import Interval, point


ETA = Fraction("0.015")
DT = point(Fraction(1, 400))
TIME_BOUND = point(4)
LOW = (6, 1, 4)
HIGH = (8, 3, 6)
CENTER = (7, 2, 5)
PACKET = [tuple(point(x) for x in row) for row in STAGE4_MOMENTA]
TOLERANCE = Fraction("1e-18")


@dataclass(frozen=True)
class Rotation:
    plane: int
    cosine: Interval
    sine: Interval

    def pair(self, first, second, inverse: bool):
        signed = point(0) - self.sine if inverse else self.sine
        return (enclose(self.cosine * first + signed * second),
                enclose(self.cosine * second - signed * first))

    def spin(self, spinor, inverse: bool):
        cosine = ((point(1) + self.cosine) / point(2)).sqrt()
        sine = ((point(1) - self.cosine) / point(2)).sqrt()
        if inverse:
            sine = point(0) - sine
        if self.plane == 1:
            return tuple(value.scale(cosine) - spinor[j ^ 1].scale(sine * point((-1)**j))
                         for j, value in enumerate(spinor))
        return tuple(value.scale(cosine) + value.times_i().scale(sine * point((-1)**j))
                     for j, value in enumerate(spinor))


@dataclass(frozen=True)
class Frame:
    label: str
    direction: tuple[Interval, ...]
    rotations: tuple[Rotation, ...]

    def vector(self, source, eta: Fraction):
        time, x, y, z = source
        position = [x, y, z]
        for rotation in self.rotations:
            j = rotation.plane + 1
            position[0], position[j] = rotation.pair(position[0], position[j], inverse=False)
        cosine, sine = hyperbolic(eta)
        unboosted_x = position[0]
        time, position[0] = cosine * time + sine * unboosted_x, cosine * unboosted_x + sine * time
        for rotation in reversed(self.rotations):
            j = rotation.plane + 1
            position[0], position[j] = rotation.pair(position[0], position[j], inverse=True)
        return tuple(enclose(entry) for entry in (time, *position))

    def spin(self, spinor, eta: Fraction):
        for rotation in self.rotations:
            spinor = rotation.spin(spinor, inverse=False)
        cosine, sine = hyperbolic(eta / 2)
        spinor = tuple(value.scale(cosine) + spinor[3 - j].scale(sine)
                       for j, value in enumerate(spinor))
        for rotation in reversed(self.rotations):
            spinor = rotation.spin(spinor, inverse=True)
        return spinor

    def direct_inverse_spin(self, spinor):
        """Independent float check using the direction-weighted cubical generators."""
        nx, ny, nz = (component.midpoint() for component in self.direction)
        c, s = cosh(float(ETA) / 2), -sinh(float(ETA) / 2)
        return tuple(c * value + s * ((nx - (-1)**j * 1j * ny) * spinor[3 - j] +
                                     (-1)**j * nz * spinor[(j + 2) % 4])
                     for j, value in enumerate(spinor))

    def time_shift_bound(self):
        cosine, sine = hyperbolic(ETA)
        extent = sum((component.abs() * point(x)
                      for component, x in zip(self.direction, HIGH, strict=True)), point(0))
        maximum = ((cosine - point(1)).abs() * TIME_BOUND + sine.abs() * extent / SPEED).high
        return point(Fraction(ceil(maximum * 10**12), 10**12))


@dataclass(frozen=True)
class PreparedMode:
    chart_a: Mode
    chart_b: Mode
    position_a: tuple[ComplexInterval, ...]
    position_b: tuple[ComplexInterval, ...]
    native_a: tuple[ComplexInterval, ...]
    native_b: tuple[ComplexInterval, ...]


def force_rate(mode: Mode, dt: Interval) -> Interval:
    symbol = native_squared_frequency(mode.wave_vector)
    exact_rate = (symbol * (point(1) - dt**2 * symbol / point(4))).sqrt()
    assert (exact_rate - mode.slope).abs().high < TOLERANCE
    return exact_rate


def prepare_packet(frame: Frame, polarization):
    modes = []
    for k, weight in zip(PACKET, WEIGHTS, strict=True):
        a = chart_mode(k, DT)
        transformed = frame.vector((a.energy, *a.momentum), ETA)
        b = chart_mode(tuple(enclose(p / SPEED) for p in transformed[1:]), DT)
        assert (transformed[0] - b.energy).abs().high < TOLERANCE
        position_a = tuple(value.scale(point(weight)) for value in polarization)
        reference = phase_readout(a.momentum, position_a, a.energy)
        moved = frame.spin(reference, ETA)
        position_b = position_readout(moved)
        verify_spinor_equation(a, reference)
        verify_spinor_equation(b, moved)
        recovered = frame.spin(moved, -ETA)
        assert all((z - w).norm().high < TOLERANCE for z, w in zip(reference, recovered, strict=True))
        native_a = phase_readout(a.momentum, position_a, force_rate(a, DT))
        native_b = phase_readout(b.momentum, position_b, force_rate(b, DT))
        modes.append(PreparedMode(a, b, position_a, position_b, native_a, frame.spin(native_b, -ETA)))
    return modes


def window_budget(modes, time_shift: Interval) -> Interval:
    bounds = [point(0) for _ in range(4)]
    for mode in modes:
        a, b = mode.chart_a, mode.chart_b
        phase = TIME_BOUND * (a.correction - b.correction).abs() + time_shift * b.correction.abs()
        for j, (amplitude_a, amplitude_b) in enumerate(zip(mode.native_a, mode.native_b, strict=True)):
            bounds[j] += (
                (amplitude_a - amplitude_b).norm() + amplitude_b.norm() * phase +
                TIME_BOUND * amplitude_a.norm() * a.remainder +
                (TIME_BOUND + time_shift) * amplitude_b.norm() * b.remainder
            )
    return norm4(bounds)


def check_event(frame: Frame, modes, time: Interval, location, bound: Interval):
    moved = frame.vector((time, *(x / SPEED for x in location)), ETA)
    time_b = moved[0]
    location_b = tuple(enclose(SPEED * x) for x in moved[1:])
    assert (time_b - time).abs().high <= frame.time_shift_bound().low
    corrected = [ZERO] * 4
    measured = [ZERO] * 4
    remainder = [point(0) for _ in range(4)]
    stepped = [0j] * 4
    for mode in modes:
        a, b = mode.chart_a, mode.chart_b
        phase_a, corrected_a = phases_for(a, DT, time, location)
        phase_b, corrected_b = phases_for(b, DT, time_b, location_b)
        direct_a = evolve_mode(a, mode.position_a, DT.midpoint(), time.midpoint(),
                               tuple(x.midpoint() for x in location))
        direct_b = evolve_mode(b, mode.position_b, DT.midpoint(), time_b.midpoint(),
                               tuple(x.midpoint() for x in location_b))
        direct_b = frame.direct_inverse_spin(direct_b)
        for j, (amplitude_a, amplitude_b) in enumerate(zip(mode.native_a, mode.native_b, strict=True)):
            corrected[j] += amplitude_a * corrected_a - amplitude_b * corrected_b
            measured[j] += amplitude_a * phase_a - amplitude_b * phase_b
            remainder[j] += (time.abs() * amplitude_a.norm() * a.remainder +
                             time_b.abs() * amplitude_b.norm() * b.remainder)
            stepped[j] += direct_a[j] - direct_b[j]

    point_bound = norm4([value.norm() + error for value, error in zip(corrected, remainder, strict=True)])
    observed = norm4([value.norm() for value in measured])
    assert observed.high <= min(point_bound.low, bound.low)
    assert all(abs(v.midpoint() - w) < 3e-9 for v, w in zip(measured, stepped, strict=True))
    return observed, point_bound


def fixed_boost_check() -> None:
    _, sine = hyperbolic(ETA)
    k = enclose(point(MASS) * sine / SPEED)
    wave_vector = (k, point(0), point(0))
    reference = point(MASS**2) + point(12) * k**2
    native = native_squared_frequency(wave_vector)
    floor = point(Fraction(119, 240)) * k**4
    assert floor.low > 0
    print(f"Fixed-boost semidiscrete squared-frequency deficit {float((reference-native).low):.10g}")
    for denominator in (400, 10000, 25000, 100000, 400000):
        dt = point(Fraction(1, denominator))
        chart = chart_mode(wave_vector, dt)
        discrepancy = reference - (chart.angle / dt)**2
        sufficient = point(Fraction(12, 121)) * dt**2 * native**2
        if denominator >= 25000:
            assert sufficient.high <= floor.low
            assert discrepancy.low >= floor.high
        print(f"Fixed boost dt=1/{denominator} deficit={discrepancy.midpoint():.10g} "
              f"theorem_condition={sufficient.high <= floor.low}")


def main() -> None:
    direction_z = point(Fraction(2, 3))
    axial = Frame("axis", (point(1), point(0), point(0)), ())
    face = Frame("face diagonal", (DIAGONAL, DIAGONAL, point(0)), (Rotation(0, DIAGONAL, DIAGONAL),))
    generic = Frame("three-axis direction",
                    (direction_z, point(Fraction(1, 3)), direction_z),
                    (Rotation(0, point(4).sqrt() / point(5).sqrt(), point(1) / point(5).sqrt()),
                     Rotation(1, point(5).sqrt() / point(3), direction_z)))
    unit = ComplexInterval(point(1), point(0))
    half = unit.scale(DIAGONAL)
    spin_cases = (("spin 0", (unit, ZERO)), ("spin 1", (ZERO, unit)),
                  ("mixed", (half, half.times_i())))
    sites = tuple(product(*zip(LOW, HIGH, strict=True))) + (CENTER,)
    for frame in (axial, face, generic):
        transformed_rest = frame.vector((point(1), point(0), point(0), point(0)), ETA)
        _, sine = hyperbolic(ETA)
        assert all((value - sine * direction).abs().high < TOLERANCE
                   for value, direction in zip(transformed_rest[1:], frame.direction, strict=True))
        for spin, polarization in spin_cases:
            modes = prepare_packet(frame, polarization)
            uniform = window_budget(modes, frame.time_shift_bound())
            maximum = Fraction(0)
            baseline = None
            for t, x in product((2, 3, 4), sites):
                measured, point_bound = check_event(frame, modes, point(t), tuple(map(point, x)), uniform)
                maximum = max(maximum, measured.high)
                if (t, x) == (3, CENTER):
                    baseline = measured, point_bound
            assert baseline is not None
            observed, point_bound = baseline
            assert point_bound.high < Fraction("0.0002")
            print(f"{frame.label:21s} {spin:6s} original={observed.midpoint():.10g} "
                  f"point_bound={float(point_bound.high):.10g} box_max={float(maximum):.10g} "
                  f"window_bound={float(uniform.high):.10g}")
    print("243 event comparisons and 9 uniform window bounds verified")
    fixed_boost_check()


if __name__ == "__main__":
    main()
