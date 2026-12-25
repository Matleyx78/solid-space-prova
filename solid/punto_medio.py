"""Midpoint of two points given as sequences of coordinates."""

import math


def _media(x, y):
    """Mean of two numbers as a float, without intermediate overflow."""
    mean = (x + y) / 2
    if math.isinf(mean):
        # The sum overflowed. Halving first is exact for values this large, but
        # would lose the last bit of subnormal ones, so it is only a fallback.
        mean = x / 2 + y / 2
    return float(mean)


def punto_medio(a, b):
    """Midpoint of ``a`` and ``b``, a tuple of floats; ``ValueError`` if their lengths differ."""
    if len(a) != len(b):
        raise ValueError("points with different numbers of coordinates")
    return tuple(_media(x, y) for x, y in zip(a, b))
