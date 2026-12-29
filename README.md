# Independent Quantitative Researcher — Replication Package

Public replication materials for two SSRN working papers by **Zhu Feng**.

## Papers

1. **Factor Lifecycle Management for Small Alpha Libraries: Crowding Drift, Regime Dependence, and a Lightweight Maintenance Protocol**
   - DOI: `10.2139/ssrn.7782762`

2. **Survival Patterns in Crowdsourced Alpha Research: Evidence from 64 Submissions Across 12 Signal Families**
   - DOI: `10.2139/ssrn.7765758`

## Repository structure

```text
papers/
  Factor_Lifecycle_Paper_EN.pdf
  Quantpedia2027_Paper_Draft.pdf

replication_package/
  README.md
  ACCESS_POLICY.md
  DATA_REQUEST_TEMPLATE.md
  manifest.json
  request_only/
    README.md

research_process_demo/
  README.md
  run_demo.py
  test_demo.py
  outputs/
    alpha_panel.csv
    correlation_matrix.csv
    redundancy_report.md
    summary.json
```

## How to run the synthetic demo

```bash
python research_process_demo/run_demo.py
```

To run the tests:

```bash
python research_process_demo/test_demo.py
```

The demo uses synthetic data only. It does **not** contain client data, platform data, or trading advice.

## Access policy

- Code, synthetic data, tests, and generated outputs are public.
- Raw platform data are **not** included in this repository.
- Raw data are available from the author upon reasonable request, subject to platform terms and confidentiality restrictions.

See `replication_package/ACCESS_POLICY.md` for details.

## License

This repository is released under the MIT License. See `LICENSE`.
