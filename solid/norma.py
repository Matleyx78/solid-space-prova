"""Norm of a vector given as a sequence of numbers."""

import math


def norma(v):
    """Return the Euclidean norm of ``v`` as a float, raising ``ValueError`` if empty."""
    if len(v) == 0:
        raise ValueError("empty vector")
    return math.hypot(*v)
