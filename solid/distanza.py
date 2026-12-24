"""Distance between two points given as sequences of coordinates."""

import math


def distanza(p, q):
    """Euclidean distance of ``p`` and ``q``, a float; ``ValueError`` if their lengths differ."""
    if len(p) != len(q):
        raise ValueError("points with different numbers of coordinates")
    return math.dist(p, q)
