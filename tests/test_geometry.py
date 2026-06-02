from pathlib import Path

from airfoil_study.geometry import load_airfoil


def test_load_airfoil_normalizes_chord() -> None:
    airfoil = load_airfoil(Path("data/airfoils/naca0012.dat"))

    assert airfoil.x.min() == 0
    assert airfoil.x.max() == 1
    assert airfoil.coordinates.shape[1] == 2


def test_thickness_estimate_is_positive() -> None:
    airfoil = load_airfoil(Path("data/airfoils/naca0012.dat"))

    assert airfoil.thickness_to_chord_estimate() > 0.1
