# GitHub Communication Guide

Use GitHub as the main communication channel for this project while email is unavailable or delayed.

## When to Open an Issue

Open an issue when you need help with:

- installing Python, XFOIL, or XFLR5;
- running a command from the README;
- interpreting a plot;
- deciding whether a result is physically reasonable;
- choosing the next airfoil or parameter sweep;
- asking a research question.

Good issues include:

- a short title;
- the command or task you tried;
- what happened;
- what you expected to happen;
- screenshots, plots, or error messages when useful;
- your best guess about the cause.

## When to Open a Pull Request

Open a pull request when you have a focused contribution, such as:

- updated learning notes;
- a new airfoil coordinate file;
- a script improvement;
- a generated figure and interpretation;
- a report section draft.

Good pull requests include:

- a short summary;
- a list of files changed;
- commands used to test or generate results;
- questions for review.

## Suggested PR Size

Prefer small pull requests. A good PR should usually do one of these:

- add one document;
- add one script;
- add one plot and its interpretation;
- fix one setup or documentation issue.

Small PRs are easier to review and easier to improve.

## How to Ask a Good Research Question

Try this structure:

```text
Question:

What I tried:

What I expected:

What I observed:

Why I am unsure:
```

For example:

```text
Question:
Why does CL stop increasing near 14 degrees for this airfoil?

What I tried:
I ran XFOIL for NACA 4412 at Re = 100,000 from -4 to 16 degrees.

What I observed:
The CL curve increases almost linearly at first, then the output becomes noisy and some angles do not converge.

Why I am unsure:
I do not know whether this is physical stall behavior or an XFOIL convergence problem.
```

## Review Expectations

Dr. Hu may not respond immediately during travel. Keep working on the next small task when possible. If blocked, open an issue and include enough information to reproduce the problem later.
