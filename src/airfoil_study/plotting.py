from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

from airfoil_study.geometry import Airfoil


def plot_airfoils(airfoils: list[Airfoil], output_path: str | Path) -> None:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    for airfoil in airfoils:
        ax.plot(airfoil.x, airfoil.y, label=airfoil.name)

    ax.set_xlabel("x/c")
    ax.set_ylabel("y/c")
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="best")
    fig.tight_layout()
    fig.savefig(output_path, dpi=200)
    plt.close(fig)
