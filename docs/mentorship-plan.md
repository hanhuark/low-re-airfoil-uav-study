# Remote Mentorship Plan

## Goal

Co-develop a reproducible GitHub repository and manuscript-style research report on low-Reynolds-number airfoil tradeoffs for small UAVs.

## Expected Student Growth

- Learn basic low-speed aerodynamics and airfoil performance metrics.
- Practice Python, testing, plotting, and command-line research workflows.
- Use GitHub issues and pull requests for remote collaboration.
- Build habits for traceable computational research.
- Draft a technical paper with figures generated from the repository.

## Milestones

1. **Onboarding**
   - Install Python, VS Code, git, and XFOIL.
   - Run tests and generate the first airfoil geometry figure.
   - Read one short primer on Reynolds number, drag polars, and stall.

2. **Baseline Workflow**
   - Load and plot 2-3 airfoil coordinate files.
   - Run one XFOIL case at `Re = 100,000`.
   - Parse the polar output and identify non-converged points.

3. **Parameter Sweep**
   - Expand to 5-8 airfoils.
   - Sweep Reynolds number and angle of attack.
   - Store outputs with consistent filenames and metadata.

4. **Metrics and Figures**
   - Compute `CLmax`, stall angle, `CDmin`, and maximum `CL/CD`.
   - Produce drag polars and efficiency maps.
   - Compare airfoils by engineering mechanism rather than ranking alone.

5. **Validation**
   - Find benchmark or published polar data.
   - Compare at least one airfoil and Reynolds number.
   - Document solver limitations near stall and at low Reynolds number.

6. **Manuscript**
   - Draft introduction, methods, results, and conclusions.
   - Tie every major claim to a figure, equation, or source.
   - Tag a reproducible release for the paper figures.

## Meeting Rhythm

- One short weekly check-in.
- Student submits work through pull requests.
- Mentor reviews code, figures, and research interpretation.
- Issues are used for tasks, questions, and reading assignments.
