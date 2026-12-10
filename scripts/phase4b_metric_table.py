from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from airfoil_study.metrics import summarize_polar
from airfoil_study.xfoil import parse_xfoil_polar


def airfoil_name_from_path(path: Path) -> str:
    return path.stem.split("_Re")[0]


def reynolds_from_path(path: Path) -> int:
    return int(path.stem.split("_Re")[1].split("k")[0]) * 1000


def build_metric_table(polar_paths: list[Path]) -> pd.DataFrame:
    rows: list[dict[str, float | str]] = []
    for polar_path in polar_paths:
        polar = parse_xfoil_polar(polar_path)
        summary = summarize_polar(polar)
        rows.append(
            {
                "airfoil": airfoil_name_from_path(polar_path),
                "Re": reynolds_from_path(polar_path),
                **summary,
            }
        )

    return pd.DataFrame(rows).sort_values(["Re", "airfoil"])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "polar_files",
        nargs="*",
        type=Path,
        default=sorted(Path("results/phase4").glob("*_Re*k_sweep.txt")),
    )
    parser.add_argument("--output-dir", type=Path, default=Path("figures/phase4/phase4b"))
    args = parser.parse_args()

    table = build_metric_table(args.polar_files)

    for reynolds, re_table in table.groupby("Re"):
        re_table = re_table.drop(columns="Re")
        print(f"\nRe = {int(reynolds):,}")
        print(re_table.to_string(index=False))
        re_table.to_csv(
            args.output_dir / f"metric_table_Re{int(reynolds) // 1000:03d}k.csv", index=False
        )


if __name__ == "__main__":
    main()