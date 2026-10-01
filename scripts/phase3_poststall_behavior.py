from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt

from airfoil_study.xfoil import parse_xfoil_polar


def default_output_path(polar_path: Path) -> Path:
    return Path("figures") / f"{polar_path.stem}_cl_cd_vs_alpha.png"


def plot_cl_cd_vs_alpha(polar_path: Path, output_path: Path, title: str | None = None) -> None:
    polar = parse_xfoil_polar(polar_path)
    if polar.empty:
        raise ValueError(f"No polar rows could be parsed from {polar_path}.")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    title = title or f"{polar_path.stem}: CL and CD vs alpha"

    fig, ax1 = plt.subplots(figsize=(7, 4.5))
    ax1.plot(polar["alpha_deg"], polar["cl"], "b-o", markersize=3, label="CL")
    ax1.set_xlabel("Angle of attack, alpha (deg)")
    ax1.set_ylabel("Lift coefficient, CL", color="b")
    ax1.tick_params(axis="y", labelcolor="b")
    ax1.grid(True, alpha=0.3)

    ax2 = ax1.twinx()
    ax2.plot(polar["alpha_deg"], polar["cd"], "r-s", markersize=3, label="CD")
    ax2.set_ylabel("Drag coefficient, CD", color="r")
    ax2.tick_params(axis="y", labelcolor="r")

    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Plot CL and CD against angle of attack from one XFOIL polar file."
    )
    parser.add_argument("polar_file", type=Path, help="XFOIL polar text file.")
    parser.add_argument(
        "--output",
        type=Path,
        help="Output image path. Defaults to figures/<polar_stem>_cl_cd_vs_alpha.png.",
    )
    parser.add_argument("--title", help="Optional plot title.")
    args = parser.parse_args()

    output_path = args.output or default_output_path(args.polar_file)
    plot_cl_cd_vs_alpha(args.polar_file, output_path, args.title)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()
