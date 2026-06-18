# Summer 2026 Research Plan

This document gives the overall structure for the low-Reynolds-number airfoil study. The goal is to learn the aerodynamics, build a reproducible computational workflow, and finish the summer with a short report or paper that documents the methods, results, limitations, and lessons learned.

Dr. Hu will be on international travel from **June 21 to July 19, 2026** and will not be able to access UARK email during that period. Please use GitHub issues and pull requests for project communication during that time.

## Project Goal

Study how common low-Reynolds-number airfoils trade off lift, drag, stall behavior, and aerodynamic efficiency for small UAV operating regimes.

By the end of the summer, the project should include:

- a reproducible Python/XFOIL workflow;
- airfoil geometry and polar plots;
- comparison metrics such as `CLmax`, approximate stall angle, `CDmin`, and maximum `CL/CD`;
- notes on XFOIL limitations and convergence issues;
- a short technical report in `paper/` or `docs/`.

## Communication During Travel

Use GitHub as the project notebook and discussion space.

- Open an issue when you have a question, setup problem, modeling problem, or interpretation question.
- Open a pull request when you have completed a focused piece of work.
- Keep each pull request small enough to review.
- If something fails, include the command you ran, the error message, your operating system, and what you tried.
- If you are unsure whether your result is correct, include the plot or output and explain what seems confusing.

## Phase 1: Background and XFOIL Setup

**Target dates:** June 17 - June 30

### Goals

- Understand the basic aerodynamic quantities: Reynolds number, angle of attack, `CL`, `CD`, `CL/CD`, stall, camber, and thickness.
- Install or access XFOIL or XFLR5.
- Run one simple airfoil case.

### Tasks

- Review reliable beginner materials on lift, drag, airfoil geometry, and Reynolds number.
- Add short learning notes to `docs/`.
- Try running XFOIL for `NACA 0012` or `NACA 4412` at `Re = 100,000`.
- If setup fails, open a GitHub issue with the exact command and error.

### Deliverable

Open a pull request with updated notes and either:

- a first XFOIL output file or plot; or
- a clear setup issue documenting what failed.

## Phase 2: First Lift and Drag Curves

**Target dates:** July 1 - July 14

### Goals

- Generate the first useful aerodynamic plots.
- Learn how lift and drag change with angle of attack.

### Tasks

- Run one airfoil through an angle-of-attack sweep, such as `-4 deg` to `16 deg`.
- Plot `CL` vs angle of attack.
- Plot `CD` vs `CL`, also called a drag polar.
- Write a short interpretation of the plots.

### Questions to Answer

- Where does lift increase approximately linearly?
- Where does stall or solver difficulty appear?
- What does the drag polar show?
- Are any XFOIL points missing or suspicious?

### Deliverable

Open a pull request with one or two plots and a short written interpretation in `docs/`.

## Phase 3: Compare Multiple Airfoils

**Target dates:** July 15 - July 31

### Goals

- Move from one airfoil to a comparison study.
- Start answering the research question.

### Tasks

- Add several candidate low-Reynolds-number airfoils.
- Compare them at one Reynolds number first, such as `Re = 100,000`.
- Compute or estimate:
  - maximum lift coefficient, `CLmax`;
  - approximate stall angle;
  - minimum drag coefficient, `CDmin`;
  - maximum lift-to-drag ratio, `CL/CD`.
- Make comparison plots.

### Deliverable

Open a pull request with comparison figures and a short table of metrics.

## Phase 4: Reynolds-Number Sweep

**Target dates:** August 1 - August 10

### Goals

- Understand how airfoil behavior changes with operating condition.
- Learn why low-Reynolds-number aerodynamics is challenging.

### Tasks

- Repeat the comparison at several Reynolds numbers:
  - `50,000`;
  - `100,000`;
  - `200,000`;
  - `500,000`.
- Identify which airfoils perform better at lower vs higher Reynolds number.
- Note where XFOIL has convergence problems or questionable predictions.

### Deliverable

Open a pull request with Reynolds-number comparison plots and notes about solver limitations.

## Phase 5: Short Report or Paper

**Target dates:** August 11 - August 24

### Goals

- Turn the project into a short technical report.
- Document both the research results and the learning process.

### Suggested Report Structure

1. **Introduction:** Why low-Reynolds-number airfoils matter for small UAVs.
2. **Background:** `CL`, `CD`, Reynolds number, angle of attack, stall, and `CL/CD`.
3. **Methods:** Airfoils studied, XFOIL setup, angle-of-attack range, Reynolds numbers.
4. **Results:** Lift curves, drag polars, `CL/CD` comparison, and metric table.
5. **Discussion:** Tradeoffs between lift, drag, stall behavior, and efficiency.
6. **Limitations:** XFOIL assumptions, convergence issues, and need for validation.
7. **Conclusions:** What was learned and which airfoils looked promising.

### Deliverable

Open a pull request with a draft report in `paper/` or `docs/`.

## Pull Request Checklist

Each pull request should explain:

- what changed;
- what command, plot, or document was produced;
- what you learned;
- what you are unsure about.

For code or scripts, also include:

- the command used to run the script;
- where the output files are saved;
- whether `pytest` still passes.

## Research Guardrails

- XFOIL is a model, not a wind tunnel.
- XFOIL can be unreliable near stall and at very low Reynolds numbers.
- Missing or non-converged solver points should be documented, not hidden.
- A clean explanation of limitations is part of good research.
- It is okay to make mistakes. The main goal is steady, well-documented progress.
