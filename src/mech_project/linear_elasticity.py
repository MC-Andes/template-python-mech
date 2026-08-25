"""Small, testable reference model used by the project template."""


def axial_displacement(force: float, length: float, area: float, young: float) -> float:
    """Return the displacement of a uniform linear-elastic axial bar.

    Parameters are expressed in a consistent unit system. Area and Young's
    modulus must be strictly positive; length cannot be negative.
    """
    if area <= 0.0:
        raise ValueError("area must be positive")
    if young <= 0.0:
        raise ValueError("young must be positive")
    if length < 0.0:
        raise ValueError("length cannot be negative")
    return force * length / (area * young)
