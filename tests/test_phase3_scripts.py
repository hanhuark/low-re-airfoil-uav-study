from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pandas as pd


POLAR_TEXT = """Calculated polar for: TEST

  alpha      CL        CD       CDp       CM     Top_Xtr Bot_Xtr
 ------- -------- --------- --------- -------- -------- --------
  -2.000  -0.1000   0.02000   0.01000  -0.0100   0.9000   0.8000
   0.000   0.1000   0.01500   0.00800  -0.0200   0.8000   0.7000
   4.000   0.5000   0.01800   0.00900  -0.0300   0.7000   0.6000
   8.000   0.9000   0.03000   0.02000  -0.0400   0.6000   0.5000
"""


def write_polar(tmp_path: Path) -> Path:
    polar_path = tmp_path / "TEST_Re100k_sweep.txt"
    polar_path.write_text(POLAR_TEXT, encoding="utf-8")
    return polar_path


def test_phase3_metric_table_writes_csv(tmp_path: Path) -> None:
    polar_path = write_polar(tmp_path)
    output_path = tmp_path / "metrics.csv"

    subprocess.run(
        [
            sys.executable,
            "scripts/phase3_metric_table.py",
            str(polar_path),
            "--output",
            str(output_path),
        ],
        check=True,
    )

    table = pd.read_csv(output_path)
    assert table.loc[0, "airfoil"] == "TEST"
    assert table.loc[0, "cl_max"] == 0.9
    assert table.loc[0, "alpha_at_cl_max_deg"] == 8.0


def test_phase3_poststall_plot_writes_image(tmp_path: Path) -> None:
    polar_path = write_polar(tmp_path)
    output_path = tmp_path / "plot.png"

    subprocess.run(
        [
            sys.executable,
            "scripts/phase3_poststall_behavior.py",
            str(polar_path),
            "--output",
            str(output_path),
        ],
        check=True,
    )

    assert output_path.exists()
    assert output_path.stat().st_size > 0
