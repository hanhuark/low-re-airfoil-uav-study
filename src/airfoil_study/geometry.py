from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np


@dataclass(frozen=True)
class Airfoil:
    """Airfoil coordinate data normalized by chord."""

    name: str
    coordinates: np.ndarray

    @property
    def x(self) -> np.ndarray:
        return self.coordinates[:, 0]

    @property
    def y(self) -> np.ndarray:
        return self.coordinates[:, 1]

    def normalized(self) -> "Airfoil":
        x = self.x
        chord = x.max() - x.min()
        if chord <= 0:
            raise ValueError("Airfoil chord must be positive.")

        normalized_coordinates = self.coordinates.copy()
        normalized_coordinates[:, 0] = (x - x.min()) / chord
        normalized_coordinates[:, 1] = normalized_coordinates[:, 1] / chord
        return Airfoil(name=self.name, coordinates=normalized_coordinates)

    def thickness_to_chord_estimate(self) -> float:
        """Estimate maximum thickness ratio from upper/lower y spread at shared x bins."""
        rounded_x = np.round(self.x, decimals=3)
        max_thickness = 0.0
        for x_value in np.unique(rounded_x):
            y_values = self.y[rounded_x == x_value]
            if y_values.size >= 2:
                max_thickness = max(max_thickness, float(y_values.max() - y_values.min()))
        return max_thickness


def load_airfoil(path: str | Path) -> Airfoil:
    """Load a Selig-style airfoil coordinate file."""
    path = Path(path)
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines:
        raise ValueError(f"{path} is empty.")

    name = lines[0].strip() or path.stem
    points: list[tuple[float, float]] = []
    for line in lines[1:]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        parts = stripped.replace(",", " ").split()
        if len(parts) < 2:
            continue
        points.append((float(parts[0]), float(parts[1])))

    if len(points) < 3:
        raise ValueError(f"{path} does not contain enough coordinate points.")

    return Airfoil(name=name, coordinates=np.asarray(points, dtype=float)).normalized()
