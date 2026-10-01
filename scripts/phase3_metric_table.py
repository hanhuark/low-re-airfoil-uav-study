from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from airfoil_study.metrics import summarize_polar
from airfoil_study.xfoil import parse_xfoil_polar


def airfoil_name_from_path(path: Path) -> str:
    name = path.stem
    for suffix in ("_Re100k_sweep", "_sweep", "_polar"):
        if name.endswith(suffix):
            return name[: -len(suffix)]
    return name


def build_metric_table(polar_paths: list[Path]) -> pd.DataFrame:
    rows: list[dict[str, float | str]] = []
    for polar_path in polar_paths:
        polar = parse_xfoil_polar(polar_path)
        summary = summarize_polar(polar)
        rows.append({"airfoil": airfoil_name_from_path(polar_path), **summary})

    return pd.DataFrame(rows).sort_values("airfoil").reset_index(drop=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compute Phase 3 airfoil metrics from XFOIL polar files."
    )
    parser.add_argument("polar_files", nargs="+", type=Path, help="XFOIL polar text files.")
    parser.add_argument(
        "--output",
        type=Path,
        help="Optional CSV output path for the metric table.",
    )
    args = parser.parse_args()

    table = build_metric_table(args.polar_files)
    print(table.to_string(index=False, float_format=lambda value: f"{value:.5g}"))

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        table.to_csv(args.output, index=False)


if __name__ == "__main__":
    main()
