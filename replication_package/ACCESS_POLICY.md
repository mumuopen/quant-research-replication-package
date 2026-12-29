# Replication Package Access Policy

## Confirmed model

**Public GitHub + raw data by request.**

## Public assets

The following are published openly:

- Synthetic alpha library generator
- Correlation audit code
- Redundancy analysis code
- Automated tests
- Synthetic outputs:
  - `alpha_panel.csv`
  - `correlation_matrix.csv`
  - `redundancy_report.md`
  - `summary.json`
- Documentation and package manifest

## Request-only assets

The following are **not** published in the public repository:

| Asset | Reason |
|---|---|
| 51 × 51 daily-PnL correlation matrix | Derived from platform data; subject to platform terms |
| 1,275-pair correlation table | Same as above |
| Family-yearly Sharpe panel | Derived from platform data |
| Unrounded redundancy readings | May reveal more precise platform internals |
| 75-row master submission panel | May contain identifiable platform metadata |

These items are available from the author upon reasonable request, subject to platform terms and confidentiality restrictions.

## Not published under any condition

- Account information
- API keys, tokens, or session data
- Proprietary alpha expressions
- Any material prohibited by the platform’s terms of service

## Request process

1. Use `DATA_REQUEST_TEMPLATE.md`.
2. State your name, affiliation, and intended research use.
3. Specify which request-only asset you need.
4. Confirm that you will not redistribute the data or use it for commercial deployment without separate written permission.
5. Send the request to the author’s public contact address.

## Response policy

Requests are reviewed individually. The author may decline a request if:
- the intended use conflicts with platform terms,
- the request cannot be satisfied without disclosing restricted material,
- or the requester cannot demonstrate a legitimate research purpose.

## Update policy

If platform terms change, this policy will be updated before any new data is released.
