from __future__ import annotations

import pandas as pd


def summarize_polar(polar: pd.DataFrame) -> dict[str, float]:
    """Compute compact airfoil performance metrics from a polar table."""
    required = {"alpha_deg", "cl", "cd"}
    missing = required - set(polar.columns)
    if missing:
        raise ValueError(f"Polar is missing required columns: {sorted(missing)}")

    valid = polar.dropna(subset=["alpha_deg", "cl", "cd"]).copy()
    valid = valid[valid["cd"] > 0]
    if valid.empty:
        raise ValueError("Polar has no valid positive-drag rows.")

    valid["cl_cd"] = valid["cl"] / valid["cd"]
    clmax_row = valid.loc[valid["cl"].idxmax()]
    efficiency_row = valid.loc[valid["cl_cd"].idxmax()]
    drag_row = valid.loc[valid["cd"].idxmin()]

    return {
        "cl_max": float(clmax_row["cl"]),
        "alpha_at_cl_max_deg": float(clmax_row["alpha_deg"]),
        "cd_min": float(drag_row["cd"]),
        "alpha_at_cd_min_deg": float(drag_row["alpha_deg"]),
        "cl_cd_max": float(efficiency_row["cl_cd"]),
        "alpha_at_cl_cd_max_deg": float(efficiency_row["alpha_deg"]),
    }
