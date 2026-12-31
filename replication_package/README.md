# Replication Package

## Status

**Public model confirmed:** public GitHub repository plus request-only raw platform data.

This package contains the public replication materials for the three SSRN working papers:

1. **Survival Patterns in Crowdsourced Alpha Research: Evidence from 64 Submissions Across 12 Signal Families**
   - DOI: `10.2139/ssrn.7765758`

2. **Factor Lifecycle Management for Small Alpha Libraries: Crowding Drift, Regime Dependence, and a Lightweight Maintenance Protocol**
   - DOI: `10.2139/ssrn.7782762`

3. **When Take-Profit Changes the Question: Payoff-Aware Evaluation in a Forward-scored Memecoin Competition**
   - DOI: `10.2139/ssrn.7838880`

## What is public

- Synthetic-data workflow demo
- Correlation and redundancy audit code
- Automated tests
- Generated outputs:
  - `alpha_panel.csv`
  - `correlation_matrix.csv`
  - `redundancy_report.md`
  - `summary.json`

## What is request-only

- 51 × 51 daily-PnL correlation matrix
- 1,275-pair correlation table
- Family-yearly Sharpe panel
- Unrounded redundancy readings
- 75-row master submission panel

These items are **not** included in the public repository. See `ACCESS_POLICY.md` and `DATA_REQUEST_TEMPLATE.md`.

## Repository layout

```text
replication_package/
  README.md
  ACCESS_POLICY.md
  DATA_REQUEST_TEMPLATE.md
  manifest.json
  request_only/
    README.md
```

The public synthetic demo is located in:

```text
../research_process_demo
```

This repository already places `research_process_demo/` at the repository root, so the relative links work after upload.

## How to run the public demo

```bash
python research_process_demo/run_demo.py
```

To run the tests:

```bash
python research_process_demo/test_demo.py
```

## How to request raw data

Use `DATA_REQUEST_TEMPLATE.md` and follow the process in `ACCESS_POLICY.md`.
