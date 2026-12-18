"""Deterministic comparator of ES_52 section 12.2; no sampling or Q input. HL3."""

import math


class ReferenciaPeriodica:
    """Configured periodic reference. Uniformity is NOT inferred from its clock."""

    def __init__(self, omega=2 * math.pi, eta=0.0):
        if any(type(v) not in (int, float) or not math.isfinite(v) for v in (omega, eta)):
            raise ValueError('omega y eta deben ser finitos')
        if omega <= 0:
            raise ValueError('omega debe ser positivo')
        self.omega, self.eta = omega, eta

    def valor(self, t0):
        if type(t0) not in (int, float) or not math.isfinite(t0) or t0 < 0:
            raise ValueError('t0 debe ser finito y no negativo')
        # Remainder first avoids multiplying a large clock value by omega.
        period = 2 * math.pi / self.omega
        return ((t0 % period) / period + (self.eta / (2 * math.pi)) % 1) % 1


def comparar_senales(s0, s1, referencia):
    """Internal circuit operation, not an observer reading before t0."""
    if any(not (math.isfinite(v.real) and math.isfinite(v.imag)) for v in (s0, s1)):
        raise ValueError('Las senales deben ser finitas')
    if type(referencia) not in (int, float) or not math.isfinite(referencia) or not 0 <= referencia < 1:
        raise ValueError('La referencia debe pertenecer a [0,1)')
    scale = max(abs(s0.real), abs(s0.imag), abs(s1.real), abs(s1.imag))
    if scale == 0:
        raise ValueError('Las dos senales son nulas; no se inventa un resultado')
    j0, j1 = abs(s0 / scale) ** 2, abs(s1 / scale) ** 2
    w = j0 / (j0 + j1)
    return (0 if referencia < w else 1), w
