# Synthetic Alpha Research Workflow Demo

## Purpose

This project demonstrates the part of your research asset that is easiest to sell first:

1. Reproducible research engineering.
2. Alpha library redundancy and correlation auditing.
3. Lightweight workflow automation for a small signal library.

It uses **synthetic data only**. It contains no client data, no platform data, and no trading advice.

## What it shows

- A deterministic synthetic alpha library with family structure.
- A full pairwise correlation matrix.
- Current maximum redundancy per signal.
- Within-family and cross-family correlation summaries.
- Effective breadth under the equal-volatility approximation.
- A list of signals above a 0.7 reference redundancy line.
- Automated outputs:
  - `outputs/alpha_panel.csv`
  - `outputs/correlation_matrix.csv`
  - `outputs/redundancy_report.md`
  - `outputs/summary.json`

## How to run

```bash
python run_demo.py
```

To run the tests:

```bash
python test_demo.py
```

## Design notes

- The data generator is seeded, so every run produces the same outputs.
- The correlation audit uses only the Python standard library.
- The effective-breadth calculation is shown in two ways:
  1. The equal-volatility, equal-correlation approximation used in the papers.
  2. The realized equal-weight portfolio variance, which does not rely on the equal-volatility assumption.
- The 0.7 threshold is a **reference line**, not a claim about any platform's internal admission rule.

## Boundary

This demo is a portfolio artifact. It demonstrates process discipline and reproducibility. It does not demonstrate out-of-sample performance, profitability, or any live trading capability.
