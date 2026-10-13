# Low-Reynolds-Number Airfoil Study for Small UAVs

Repository scope, evidence, and reuse boundaries are also available in the
[NED3 resource manifest](.ned3/resource-manifest-v0.1.json).

This repository supports a remote aerospace engineering research project on a focused question:

> How do common low-Reynolds-number airfoils trade off lift, drag, stall behavior, and aerodynamic efficiency for small UAV operating regimes?

The project is designed for reproducible research mentoring. It starts with 2D airfoil geometry, automated XFOIL sweeps, Python post-processing, validation against published or benchmark polar data, and manuscript-ready figures.

## Research Objectives

- Compare common low-Reynolds-number airfoils across Reynolds numbers relevant to small UAVs.
- Quantify tradeoffs in maximum lift, drag polar shape, stall angle, and maximum lift-to-drag ratio.
- Build a transparent Python workflow that can reproduce every figure from versioned input files.
- Document solver limits, convergence failures, and validation gaps honestly.
- Prepare an arXiv-style preprint or technical report by the end of the experience.

## Initial Scope

The first study will compare 5-8 airfoils across:

- Reynolds numbers: `50,000`, `100,000`, `200,000`, and `500,000`
- Angle of attack range: approximately `-4 deg` to `16 deg`
- Metrics: `CLmax`, stall angle, minimum `CD`, maximum `CL/CD`, and drag at selected lift coefficients

The baseline solver is XFOIL. Higher-fidelity CFD tools such as SU2 should be treated as optional follow-on validation for selected cases, not as the first milestone.

## Repository Structure

```text
.
  data/
    airfoils/       Airfoil coordinate files
    references/     Notes or external benchmark metadata
  docs/             Mentorship plan, project notes, and design decisions
  figures/          Generated publication figures
  notebooks/        Exploratory notebooks
  paper/            LaTeX manuscript skeleton
  results/          Generated solver and post-processing outputs
  scripts/          Command-line workflow scripts
  src/airfoil_study Core Python package
  tests/            Unit tests for geometry and data utilities
```

## Getting Started

Create a Python environment and install the package in editable mode:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Run the tests:

```powershell
pytest
```

Generate baseline geometry plots:

```powershell
python scripts/plot_airfoil_geometry.py
```
"bash-3.2$ cd low-re-airfoil-uav-study
bash-3.2$ source .venv/bin/activate
(.venv) bash-3.2$ python scripts/plot_airfoil_geometry.py
(.venv) bash-3.2$ open figures/airfoil_geometry.png
(.venv) bash-3.2$"

## XFOIL Setup

This repository does not vendor the XFOIL executable. Install XFOIL separately and make sure the command `xfoil` is available on your path, or pass the executable path to the runner.

The current package includes an XFOIL interface skeleton. Early milestones should validate the workflow on one airfoil before scaling to the full sweep matrix.

## Suggested Mentorship Plan

For the current student project timeline, see [docs/summer-2026-plan.md](docs/summer-2026-plan.md).
For GitHub-based questions and pull requests during remote collaboration, see [docs/github-communication-guide.md](docs/github-communication-guide.md).

1. Learn airfoil notation, Reynolds number, lift and drag coefficients, and stall behavior.
2. Use Python to load, normalize, and plot airfoil coordinate files.
3. Run one XFOIL baseline case and compare the polar to expected trends.
4. Automate sweeps over angle of attack and Reynolds number.
5. Extract metrics and produce publication-style figures.
6. Compare against literature or benchmark data.
7. Draft the manuscript around the validated figures.

## Research Guardrails

- XFOIL predictions near stall and at very low Reynolds number can be unreliable.
- Non-converged solver points must be tracked rather than silently dropped.
- Claims should distinguish computed predictions from validated physical evidence.
- Public releases should include enough environment, data, and command information to reproduce the figures.

## Citation

If this repository supports a manuscript or preprint, cite the tagged release used to generate the reported figures.
