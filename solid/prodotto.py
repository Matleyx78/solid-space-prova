"""Products of vectors given as sequences of numbers."""


def scalare(u, v):
    """Dot product of ``u`` and ``v``; ``ValueError`` if their lengths differ."""
    if len(u) != len(v):
        raise ValueError("vectors of different length")
    return sum(a * b for a, b in zip(u, v))
