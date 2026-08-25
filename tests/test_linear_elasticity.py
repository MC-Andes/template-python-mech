import pytest

from mech_project import axial_displacement


def test_axial_displacement() -> None:
    assert axial_displacement(
        force=1000.0, length=2.0, area=0.01, young=200e9
    ) == pytest.approx(1e-6)


@pytest.mark.parametrize("area, young", [(0.0, 1.0), (1.0, 0.0)])
def test_requires_positive_stiffness(area: float, young: float) -> None:
    with pytest.raises(ValueError):
        axial_displacement(force=1.0, length=1.0, area=area, young=young)


def test_rejects_negative_length() -> None:
    with pytest.raises(ValueError):
        axial_displacement(force=1.0, length=-1.0, area=1.0, young=1.0)
