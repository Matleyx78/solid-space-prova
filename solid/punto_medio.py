"""Midpoint of two points given as sequences of coordinates."""


def punto_medio(a, b):
    """Midpoint of ``a`` and ``b``, a tuple of floats; ``ValueError`` if their lengths differ."""
    if len(a) != len(b):
        raise ValueError("points with different numbers of coordinates")
    return tuple(float((x + y) / 2) for x, y in zip(a, b))
