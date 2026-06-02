from pathlib import Path

from airfoil_study.geometry import load_airfoil
from airfoil_study.plotting import plot_airfoils


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    airfoil_paths = sorted((root / "data" / "airfoils").glob("*.dat"))
    airfoils = [load_airfoil(path) for path in airfoil_paths]
    plot_airfoils(airfoils, root / "figures" / "airfoil_geometry.png")


if __name__ == "__main__":
    main()
