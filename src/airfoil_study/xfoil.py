from __future__ import annotations

import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

import pandas as pd


@dataclass(frozen=True)
class XfoilSweep:
    airfoil_path: Path
    reynolds_number: float
    alpha_start: float
    alpha_end: float
    alpha_step: float
    n_crit: float = 9.0
    iterations: int = 100


def build_xfoil_commands(sweep: XfoilSweep, polar_path: Path) -> str:
    return "\n".join(
        [
            f"LOAD {sweep.airfoil_path}",
            "PANE",
            "OPER",
            f"VISC {sweep.reynolds_number:.0f}",
            f"ITER {sweep.iterations}",
            "VPAR",
            f"N {sweep.n_crit}",
            "",
            "PACC",
            str(polar_path),
            "",
            f"ASEQ {sweep.alpha_start} {sweep.alpha_end} {sweep.alpha_step}",
            "PACC",
            "",
            "QUIT",
            "",
        ]
    )


def run_xfoil_sweep(sweep: XfoilSweep, executable: str = "xfoil") -> pd.DataFrame:
    """Run XFOIL and return the parsed polar table."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_path = Path(tmp_dir)
        polar_path = tmp_path / "polar.dat"
        commands = build_xfoil_commands(sweep, polar_path)
        subprocess.run(
            [executable],
            input=commands,
            text=True,
            cwd=tmp_path,
            check=True,
            capture_output=True,
        )
        return parse_xfoil_polar(polar_path)


def parse_xfoil_polar(path: str | Path) -> pd.DataFrame:
    """Parse an XFOIL polar file into a normalized dataframe."""
    rows: list[list[float]] = []
    for line in Path(path).read_text(encoding="utf-8", errors="ignore").splitlines():
        parts = line.split()
        if len(parts) < 7:
            continue
        try:
            rows.append([float(value) for value in parts[:7]])
        except ValueError:
            continue

    columns = ["alpha_deg", "cl", "cd", "cdp", "cm", "top_xtr", "bottom_xtr"]
    return pd.DataFrame(rows, columns=columns)
