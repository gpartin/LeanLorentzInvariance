"""Replay the Stage 4 massive packet and enclose the signed Stage 7 budget."""

from __future__ import annotations

from cmath import exp
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import asin, factorial, isqrt, sin, sqrt


@dataclass(frozen=True)
class Interval:
    low: Fraction
    high: Fraction

    def __add__(self, other: Interval) -> Interval:
        return Interval(self.low + other.low, self.high + other.high)

    def __sub__(self, other: Interval) -> Interval:
        return Interval(self.low - other.high, self.high - other.low)

    def __mul__(self, other: Interval) -> Interval:
        endpoints = [x * y for x, y in product((self.low, self.high), (other.low, other.high))]
        return Interval(min(endpoints), max(endpoints))

    def __truediv__(self, other: Interval) -> Interval:
        assert other.low > 0
        return self * Interval(1 / other.high, 1 / other.low)

    def __pow__(self, power: int) -> Interval:
        result = point(1)
        for _ in range(power):
            result = result * self
        return result

    def abs(self) -> Interval:
        return Interval(max(Fraction(0), self.low, -self.high), max(abs(self.low), abs(self.high)))

    def sqrt(self) -> Interval:
        assert self.low >= 0
        scale = 10**24
        low = isqrt((self.low * scale**2).__floor__())
        high = isqrt((self.high * scale**2).__floor__()) + 1
        return Interval(Fraction(low, scale), Fraction(high, scale))

    def midpoint(self) -> float:
        return float((self.low + self.high) / 2)


def point(value: int | str | Fraction) -> Interval:
    exact = Fraction(value)
    return Interval(exact, exact)


def hyperbolic_bounds(rapidity: Fraction) -> tuple[Interval, Interval]:
    """Enclose the positive cosh and sinh series using a geometric tail."""
    assert 0 <= rapidity < 1
    terms = [rapidity**degree / factorial(degree) for degree in range(11)]
    tail = rapidity**11 / factorial(11) / (1 - rapidity)
    cosine = sum(terms[::2], Fraction(0))
    sine = sum(terms[1::2], Fraction(0))
    return Interval(cosine, cosine + tail), Interval(sine, sine + tail)


def reference_sq(k: tuple[Interval, ...]) -> Interval:
    squared_norm = sum((component**2 for component in k), point(0))
    return point(361) + point(12) * squared_norm


def mode_error(dt: Interval, k: tuple[Interval, ...]) -> tuple[Interval, Interval]:
    s = sum((component**2 for component in k), point(0))
    c = reference_sq(k)
    spatial = s**2
    temporal = point(13600) * dt**2
    budget = Interval(max(spatial.low, temporal.low), max(spatial.high, temporal.high))
    shift = (dt**2 * c**2 / point(12) - spatial) / (point(2) * c.sqrt())
    error = (
        point(63) * dt**2 * budget + point(152000) * dt**4 + s**3 / point(15)
        + (budget / point(38))**2
    ) / point(38)
    return shift, error


def c19_transport(k: tuple[float, ...]) -> float:
    total = 0.0
    for axis in range(3):
        total += 16 * sin(k[axis] / 2)**2
    for i, j in combinations(range(3), 2):
        total += sum(4 * sin((a * k[i] + b * k[j]) / 2)**2
                     for a, b in product((-1, 1), repeat=2))
    return total


def native_packet(k, amplitudes, time, position, dt) -> complex:
    result = 0j
    for wave_vector, amplitude in zip(k, amplitudes, strict=True):
        mode = tuple(component.midpoint() for component in wave_vector)
        frequency = 2 * asin(dt * sqrt(361 + c19_transport(mode)) / 2) / dt
        phase = sum(component * x for component, x in zip(mode, position, strict=True))
        result += amplitude * exp(1j * (phase - time * frequency))
    return result


def main() -> None:
    k = [tuple(map(point, row)) for row in (
        ("0.03", "0.04", "0.06"), ("0.025", "-0.035", "0.045"), ("0.05", "0.02", "0.035"),
    )]
    dt = point("0.0025")
    t = point(3)
    x = tuple(map(point, (7, 2, 5)))
    cosine, sine = hyperbolic_bounds(Fraction("0.015"))
    speed = point(12).sqrt()
    time = cosine * t + sine * x[0] / speed
    position = (cosine * x[0] + sine * t * speed, *x[1:])
    boosted = [
        (cosine * mode[0] + sine * reference_sq(mode).sqrt() / speed, *mode[1:])
        for mode in k
    ]
    radius = Fraction("0.133")
    assert all(component.abs().high <= radius for mode in k + boosted
               for component in mode)
    assert 0 < dt.low <= dt.high <= Fraction(1, 40)
    assert 9 * radius**4 <= 13600 * dt.low**2
    amplitudes = (1.0, 0.4, -0.25)
    bound = point(0)
    for first, second, amplitude in zip(k, boosted, amplitudes, strict=True):
        shift_a, error_a = mode_error(dt, first)
        shift_b, error_b = mode_error(dt, second)
        pair_error = (t * shift_a - time * shift_b).abs() + t.abs() * error_a + time.abs() * error_b
        bound += point(str(abs(amplitude))) * pair_error
    assert bound.high < Fraction("0.000072")
    stage7 = point("1.65") * (t + time) * point(13600) * dt**2 / point(38)
    actual = abs(native_packet(k, amplitudes, t.midpoint(), (7, 2, 5), dt.midpoint()) -
                 native_packet(boosted, amplitudes, time.midpoint(),
                               tuple(p.midpoint() for p in position), dt.midpoint()))
    assert abs(actual - 0.00004410092457) < 1e-11
    print(f"Replayed absolute discrepancy: {actual:.12g}")
    print(f"Previous Stage 7 envelope: {stage7.midpoint():.12g}")
    print(f"Signed bound (upper endpoint, displayed): {float(bound.high):.12g}")
    print("Exact rational check: signed bound < 0.000072")


if __name__ == "__main__":
    main()
