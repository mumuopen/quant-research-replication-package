# Quantitative Research Replication Package

[![CI](https://github.com/mumuopen/quant-research-replication-package/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/mumuopen/quant-research-replication-package/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-informational.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0006--6805--2781-A6CE39.svg?logo=orcid)](https://orcid.org/0009-0006-6805-2781)

**Live portfolio:** <https://quant.moonstack.org/>

Public replication materials for three SSRN working papers by **Zhu Feng**.

## Papers

1. **Factor Lifecycle Management for Small Alpha Libraries: Crowding Drift, Regime Dependence, and a Lightweight Maintenance Protocol**
   - DOI: [`10.2139/ssrn.7782762`](https://doi.org/10.2139/ssrn.7782762)

2. **Survival Patterns in Crowdsourced Alpha Research: Evidence from 64 Submissions Across 12 Signal Families**
   - DOI: [`10.2139/ssrn.7765758`](https://doi.org/10.2139/ssrn.7765758)

3. **When Take-Profit Changes the Question: Payoff-Aware Evaluation in a Forward-scored Memecoin Competition**
   - DOI: [`10.2139/ssrn.7838880`](https://doi.org/10.2139/ssrn.7838880)

## What this repository is

- A public replication package for the methodological and process parts of the papers.
- A reproducible synthetic-data demonstration of:
  - signal-library generation,
  - correlation and redundancy auditing,
  - effective-breadth calculation,
  - lightweight workflow automation.
- A research-operations artifact intended to support collaboration and review.

## What this repository is not

- Not a trading system.
- Not a claim of out-of-sample profitability.
- Not a source of client data, platform data, or proprietary alpha expressions.
- Not a substitute for reading the papers.

## Quickstart

```bash
# Run the synthetic demo
python research_process_demo/run_demo.py

# Run the tests
python research_process_demo/test_demo.py
```

The demo uses synthetic data only. Every run is deterministic and produces the same outputs.

## Repository structure

| Path | Purpose |
|---|---|
| `index.html` | English portfolio page |
| `papers/` | PDFs of the SSRN working papers |
| `replication_package/` | Access policy, manifest, and request-only data notes |
| `research_process_demo/` | Synthetic alpha library demo, tests, and outputs |
| `.github/workflows/ci.yml` | Continuous integration workflow |
| `CITATION.cff` | Citation metadata for the repository |
| `CONTRIBUTING.md` | How to contribute |
| `SECURITY.md` | Security policy |
| `LICENSE` | MIT License |
| `.gitignore` | Git ignore rules |

## Access policy

- Code, synthetic data, tests, and generated outputs are public.
- Raw platform data are **not** included in this repository.
- Raw data are available from the author upon reasonable request, subject to platform terms and confidentiality restrictions.

See [`replication_package/ACCESS_POLICY.md`](replication_package/ACCESS_POLICY.md).

## Citation

This repository provides a `CITATION.cff` file. GitHub can generate citation metadata directly from it.

## License

This repository is released under the MIT License. See [`LICENSE`](LICENSE).

## Author

**Zhu Feng**  
ORCID: [`0009-0006-6805-2781`](https://orcid.org/0009-0006-6805-2781)
