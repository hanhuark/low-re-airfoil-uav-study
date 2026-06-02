from pathlib import Path

from airfoil_study.xfoil import XfoilSweep, run_xfoil_sweep


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    airfoil_path = root / "data" / "airfoils" / "naca4412.dat"
    output_path = root / "results" / "naca4412_re100k_polar.csv"

    sweep = XfoilSweep(
        airfoil_path=airfoil_path,
        reynolds_number=100_000,
        alpha_start=-4,
        alpha_end=16,
        alpha_step=1,
    )
    polar = run_xfoil_sweep(sweep)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    polar.to_csv(output_path, index=False)


if __name__ == "__main__":
    main()
